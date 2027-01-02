"""Audio's stage through its seams: reading `script.json`, choosing the voice, the Gemini
adapter's request and reply, and `audio.json` (PRD-01 R7-R10).

No test calls Gemini: the adapter is handed a fake transport. The live contract check is
`ops/gemini-voice-contract.py`, run by hand.
"""
import base64
import json
import struct
from datetime import date
from pathlib import Path
from typing import Any

import pytest

from podcaster.audio.script import read_script
from podcaster.audio.voice import GeminiVoice, VoiceError, voice_from_environment

NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)
ISSUE_URL = "https://tldr.tech/ai/2026-12-31"
STORY_URL = "https://news.example.org/2026/12/31/open-weights-model"


def _write_script(folder: Path, script: dict[str, Any]) -> None:
    folder.mkdir(exist_ok=True)
    (folder / "script.json").write_text(json.dumps(script))


def test_the_reader_takes_editorials_script_with_its_day_and_a_source_on_every_sentence(
    tmp_path: Path,
) -> None:
    folder = tmp_path / "2026-12-31"
    _write_script(folder, {
        "day": "2026-12-31",
        "sentences": [
            {"text": NOTICE, "source": ISSUE_URL},
            {"text": "Welcome to the show for the thirty-first of December 2026.", "source": ISSUE_URL},
            {"text": "An open-weights model arrived today.", "source": STORY_URL},
        ],
    })

    script = read_script(folder)

    assert (script.day, [(s.text, s.source) for s in script.sentences]) == (
        date(2026, 12, 31),
        [
            (NOTICE, ISSUE_URL),
            ("Welcome to the show for the thirty-first of December 2026.", ISSUE_URL),
            ("An open-weights model arrived today.", STORY_URL),
        ],
    )


def test_the_day_covered_comes_from_the_folder_name_when_the_script_does_not_name_it(
    tmp_path: Path,
) -> None:
    folder = tmp_path / "2026-12-30"
    _write_script(folder, {"sentences": [{"text": NOTICE, "source": ISSUE_URL}]})

    assert read_script(folder).day == date(2026, 12, 30)


def test_a_script_with_a_misspelt_field_is_refused(tmp_path: Path) -> None:
    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": [{"text": NOTICE, "sorce": ISSUE_URL}]})

    with pytest.raises(ValueError, match="sorce"):
        read_script(folder)


def test_a_script_with_no_sentences_is_refused(tmp_path: Path) -> None:
    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": []})

    with pytest.raises(ValueError, match="no sentences"):
        read_script(folder)


def test_a_script_without_a_day_in_a_folder_not_named_for_one_is_refused(tmp_path: Path) -> None:
    folder = tmp_path / "latest"
    _write_script(folder, {"sentences": [{"text": NOTICE, "source": ISSUE_URL}]})

    with pytest.raises(ValueError, match="names no day"):
        read_script(folder)


def test_the_tone_voice_is_chosen_by_name(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "tone")

    assert voice_from_environment().name == "tone"


def test_an_unknown_voice_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "robot")

    with pytest.raises(VoiceError, match="robot"):
        voice_from_environment()


def test_the_gemini_voice_without_a_key_is_refused_naming_where_to_put_one(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "gemini")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY_FILE", str(tmp_path / "absent.key"))

    with pytest.raises(VoiceError, match="GEMINI_API_KEY"):
        voice_from_environment()


def test_the_gemini_voice_is_the_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PODCASTER_VOICE", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "not-a-real-key")

    assert voice_from_environment().name == "gemini-3.8-flash-tts/Charon"


def test_the_gemini_key_comes_from_gemini_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from podcaster.audio import voice

    monkeypatch.setenv("GEMINI_API_KEY", "not-a-real-key")

    assert voice._gemini_key() == "not-a-real-key"  # pyright: ignore[reportPrivateUsage]


def test_the_gemini_key_comes_from_the_file_gemini_api_key_file_names(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    from podcaster.audio import voice

    key_file = tmp_path / "gemini.key"
    key_file.write_text("not-a-real-key-from-a-file\n")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY_FILE", str(key_file))

    assert voice._gemini_key() == "not-a-real-key-from-a-file"  # pyright: ignore[reportPrivateUsage]


def test_a_failed_gemini_request_is_refused_without_the_key_in_the_message() -> None:
    def unreachable(url: str, headers: dict[str, str], body: bytes) -> bytes:
        raise OSError("connection refused")

    with pytest.raises(VoiceError, match="request failed") as refused:
        GeminiVoice(api_key="not-a-real-key", transport=unreachable).speak("Hello.")

    assert "not-a-real-key" not in str(refused.value)


class _FakeGemini:
    """Records the one request the adapter makes and answers with a Gemini-shaped reply."""

    def __init__(self, pcm: bytes, mime: str = "audio/L16;codec=pcm;rate=16000") -> None:
        self.pcm = pcm
        self.mime = mime
        self.requests: list[tuple[str, dict[str, str], dict[str, Any]]] = []

    def __call__(self, url: str, headers: dict[str, str], body: bytes) -> bytes:
        self.requests.append((url, headers, json.loads(body)))
        return json.dumps({"candidates": [{"content": {"parts": [{"inlineData": {
            "mimeType": self.mime,
            "data": base64.b64encode(self.pcm).decode(),
        }}]}}]}).encode()


def test_the_gemini_voice_asks_for_charon_on_gemini_3_8_flash_tts_with_the_key_in_a_header() -> None:
    fake = _FakeGemini(b"")

    GeminiVoice(api_key="not-a-real-key", transport=fake).speak("Hello.")

    url, headers, body = fake.requests[0]
    voice_name = body["generationConfig"]["speechConfig"]["voiceConfig"]["prebuiltVoiceConfig"][
        "voiceName"
    ]
    assert (
        url.endswith("/models/gemini-3.8-flash-tts:generateContent"),
        "not-a-real-key" in url,
        headers.get("x-goog-api-key"),
        voice_name,
        body["generationConfig"]["responseModalities"],
        "Hello." in body["contents"][0]["parts"][0]["text"],
    ) == (True, False, "not-a-real-key", "Charon", ["AUDIO"], True)


def test_the_gemini_voices_pcm_is_answered_as_wav_at_the_rate_the_reply_names() -> None:
    pcm = struct.pack("<4h", 0, 1000, -1000, 0)

    wav = GeminiVoice(api_key="not-a-real-key", transport=_FakeGemini(pcm)).speak("Hello.")

    assert (wav[:4], wav[8:12], struct.unpack("<I", wav[24:28])[0], wav[-len(pcm):]) == (
        b"RIFF", b"WAVE", 16000, pcm,
    )


def test_a_gemini_reply_that_is_already_wav_is_answered_unchanged() -> None:
    wav = b"RIFF\x00\x00\x00\x00WAVE the voice's own file"

    answered = GeminiVoice(
        api_key="not-a-real-key", transport=_FakeGemini(wav, mime="audio/wav")
    ).speak("Hello.")

    assert answered == wav


def test_a_gemini_reply_with_undecodable_audio_is_refused() -> None:
    def garbled(url: str, headers: dict[str, str], body: bytes) -> bytes:
        return json.dumps({"candidates": [{"content": {"parts": [{"inlineData": {
            "mimeType": "audio/wav", "data": "not base64!",
        }}]}}]}).encode()

    with pytest.raises(VoiceError, match="undecodable"):
        GeminiVoice(api_key="not-a-real-key", transport=garbled).speak("Hello.")


def test_a_gemini_reply_without_audio_is_refused() -> None:
    def no_audio(url: str, headers: dict[str, str], body: bytes) -> bytes:
        return json.dumps({"candidates": [{"finishReason": "SAFETY"}]}).encode()

    with pytest.raises(VoiceError, match="no audio"):
        GeminiVoice(api_key="not-a-real-key", transport=no_audio).speak("Hello.")


def test_the_default_transport_posts_the_body_with_its_headers_and_answers_the_reply(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import io
    import urllib.request

    from podcaster.audio import voice

    sent: list[tuple[urllib.request.Request, float]] = []

    class FakeOpener:
        def open(self, request: urllib.request.Request, timeout: float) -> io.BytesIO:
            sent.append((request, timeout))
            return io.BytesIO(b"the reply")

    monkeypatch.setattr(voice, "_OPENER", FakeOpener())

    reply = voice._https_post(  # pyright: ignore[reportPrivateUsage]
        "https://example.invalid/tts", {"content-type": "application/json"}, b"{}"
    )

    request, timeout = sent[0]
    assert (
        reply, request.get_method(), request.full_url, request.data,
        request.get_header("Content-type"), timeout,
    ) == (b"the reply", "POST", "https://example.invalid/tts", b"{}", "application/json", 300)


def test_the_default_transport_refuses_a_redirect_so_the_key_header_is_never_resent() -> None:
    import http.client
    import io
    import urllib.error
    import urllib.request

    from podcaster.audio import voice

    handlers: list[Any] = getattr(voice._OPENER, "handlers")  # pyright: ignore[reportPrivateUsage]
    redirecting = [h for h in handlers if isinstance(h, urllib.request.HTTPRedirectHandler)]
    request = urllib.request.Request(
        "https://example.invalid/tts", data=b"{}", headers={"x-goog-api-key": "not-a-real-key"},
        method="POST",
    )

    with pytest.raises(urllib.error.HTTPError, match="refused a redirect") as refused:
        redirecting[0].redirect_request(
            request, io.BytesIO(), 302, "Found", http.client.HTTPMessage(), "http://elsewhere.invalid/"
        )

    assert (len(redirecting), isinstance(refused.value, OSError)) == (1, True)


# A quiet voice with sharp bursts — speech's shape: far below −16 LUFS, yet peaking near full
# scale. Loudnorm's dynamic mode undershot this at −18.3 LUFS; R8 still holds here.
PEAKY = (
    "aevalsrc=0.15*sin(2*PI*180*t)*(0.5+0.5*sin(2*PI*2.7*t))"
    "+0.95*sin(2*PI*900*t)*gt(mod(t\\,1.3)\\,1.25):s=24000:d=12"
)


def test_a_quiet_voice_with_sharp_peaks_is_still_mastered_to_minus_16_lufs_under_minus_2_dbtp(
    tmp_path: Path,
) -> None:
    import subprocess

    from podcaster.audio import master, measure

    voiced = subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", PEAKY,
         "-ac", "1", "-c:a", "pcm_s16le", "-f", "wav", "-"],
        capture_output=True, check=True,
    ).stdout
    mastered = tmp_path / "mastered.mp3"

    master(voiced, mastered)

    loudness = measure(mastered)
    assert -16.5 <= loudness.integrated_lufs <= -15.5 and loudness.true_peak_dbtp <= -2.0, loudness


class _FakeFinishing:
    """Mastering, tagging and signing in one fake: it records each call and writes stand-in bytes."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, Any]] = []

    def master(self, voiced: bytes, out: Path) -> None:
        self.calls.append(("master", voiced))
        out.write_bytes(b"mastered")

    def measure(self, audio: Path) -> Any:
        from podcaster.audio import Loudness

        self.calls.append(("measure", audio.read_bytes()))
        return Loudness(integrated_lufs=-16.1, true_peak_dbtp=-2.4)

    def duration(self, audio: Path) -> float:
        return 8.0

    def tag(self, mp3: Path, tags: Any) -> None:
        self.calls.append(("tag", tags.title))
        mp3.write_bytes(mp3.read_bytes() + b"+tagged")

    def sign(self, mp3: Path, credentials: Any, *, parent: Path | None = None) -> None:
        self.calls.append(("sign", parent.read_bytes() if parent else None))
        mp3.write_bytes(mp3.read_bytes() + b"+signed")


class _FakeVoice:
    name = "fake"

    def __init__(self) -> None:
        self.heard: list[str] = []

    def speak(self, text: str) -> bytes:
        self.heard.append(text)
        return b"RIFF the voice's own audio"


def _finish_through_fakes(
    tmp_path: Path,
    sentences: list[dict[str, str]] | None = None,
    fake: _FakeFinishing | None = None,
) -> tuple[Path, _FakeFinishing, _FakeVoice, Any]:
    """Run `finish` on a folder `2026-12-31` holding `sentences` (the notice alone by default),
    through a fake voice and fake finishing; answer the folder, the fakes and the record."""
    from podcaster.audio import SigningCredentials
    from podcaster.audio.stage import finish

    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": sentences or [{"text": NOTICE, "source": ISSUE_URL}]})
    fake = fake or _FakeFinishing()
    voice = _FakeVoice()
    credentials = SigningCredentials(certificate=tmp_path / "c.pem", private_key=tmp_path / "k.pem")
    record = finish(folder, voice, credentials, mastering=fake, tagging=fake, signing=fake)
    return folder, fake, voice, record


def test_finish_voices_masters_tags_then_signs_with_the_voices_audio_as_parent_through_its_seams(
    tmp_path: Path,
) -> None:
    folder, fake, _, _ = _finish_through_fakes(tmp_path)

    assert (fake.calls, (folder / "episode.mp3").read_bytes()) == (
        [
            ("master", b"RIFF the voice's own audio"),
            ("tag", "Episode 2026-12-31"),
            ("measure", b"mastered+tagged"),
            ("sign", b"RIFF the voice's own audio"),
        ],
        b"mastered+tagged+signed",
    )


def test_finish_writes_audio_json_with_the_episode_the_day_the_voice_and_the_measurements(
    tmp_path: Path,
) -> None:
    folder, _, _, record = _finish_through_fakes(tmp_path)

    assert (json.loads((folder / "audio.json").read_text()), record.model_dump(mode="json")) == (
        expected := {
            "episode": "episode.mp3",
            "day": "2026-12-31",
            "title": "Episode 2026-12-31",
            "show": "ai-podcaster",
            "voice": "fake",
            "duration_seconds": 8.0,
            "integrated_lufs": -16.1,
            "true_peak_dbtp": -2.4,
            "signed": True,
        },
        expected,
    )


def test_finish_writes_the_episode_when_the_temporary_directory_is_on_another_filesystem(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import errno
    import tempfile

    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(elsewhere))
    plain_replace = Path.replace

    def replace_within_one_filesystem(self: Path, target: Any) -> Path:
        if self.is_relative_to(elsewhere) != Path(target).is_relative_to(elsewhere):
            raise OSError(errno.EXDEV, "Invalid cross-device link")
        return plain_replace(self, target)

    monkeypatch.setattr(Path, "replace", replace_within_one_filesystem)

    folder, _, _, _ = _finish_through_fakes(tmp_path)

    assert (folder / "episode.mp3").read_bytes() == b"mastered+tagged+signed"


def test_signing_needs_both_the_certificate_and_the_key_from_the_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from podcaster.audio import SigningCredentials, SigningError

    monkeypatch.setenv("PODCASTER_SIGNING_CERT", "/nowhere/cert.pem")
    monkeypatch.delenv("PODCASTER_SIGNING_KEY", raising=False)

    with pytest.raises(SigningError, match="PODCASTER_SIGNING_KEY"):
        SigningCredentials.from_environment()


def test_signing_without_c2patool_is_refused(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    from podcaster.audio.finishing import SigningError, c2patool

    monkeypatch.delenv("C2PATOOL", raising=False)
    monkeypatch.setenv("PATH", str(tmp_path))

    with pytest.raises(SigningError, match="c2patool not found"):
        c2patool()


def test_a_c2patool_that_fails_is_refused_with_its_exit_code_and_message(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    from podcaster.audio import SigningCredentials, SigningError, sign

    failing = tmp_path / "c2patool"
    failing.write_text("#!/bin/sh\necho 'no signing today' >&2\nexit 3\n")
    failing.chmod(0o755)
    monkeypatch.setenv("C2PATOOL", str(failing))
    mp3 = tmp_path / "episode.mp3"
    mp3.write_bytes(b"mastered")
    credentials = SigningCredentials(certificate=tmp_path / "c.pem", private_key=tmp_path / "k.pem")

    with pytest.raises(SigningError, match="exited 3: no signing today"):
        sign(mp3, credentials)


def test_the_finish_command_exits_1_naming_what_is_missing_when_it_cannot_sign(
    tmp_path: Path,
) -> None:
    import os
    import subprocess
    import sys

    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": [{"text": NOTICE, "source": ISSUE_URL}]})
    env = {k: v for k, v in os.environ.items() if not k.startswith("PODCASTER_SIGNING_")}
    env["PODCASTER_VOICE"] = "tone"

    run = subprocess.run(
        [sys.executable, "-m", "podcaster", "audio", "finish", str(folder)],
        capture_output=True, text=True, env=env, check=False,
    )

    assert (run.returncode, "PODCASTER_SIGNING_CERT" in run.stderr, run.stdout) == (1, True, "")


def test_the_tag_arguments_write_id3v2_4_title_date_show_and_the_ai_notice_over_a_copied_stream(
) -> None:
    from podcaster.audio import AI_NOTICE, EpisodeTags
    from podcaster.audio import finishing

    args = finishing._tag_args(  # pyright: ignore[reportPrivateUsage]
        Path("in.mp3"),
        EpisodeTags(title="Episode 2026-12-31", day=date(2026, 12, 31), show="ai-podcaster"),
        Path("out.mp3"),
    )

    assert args == [
        "-v", "error", "-y", "-i", "in.mp3", "-map", "0:a", "-c", "copy",
        "-map_metadata", "-1", "-id3v2_version", "4",
        "-metadata", "title=Episode 2026-12-31",
        "-metadata", "date=2026-12-31",
        "-metadata", "album=ai-podcaster",
        "-metadata", "artist=ai-podcaster",
        "-metadata", f"comment={AI_NOTICE}",
        "out.mp3",
    ]


def test_finish_hands_the_voice_the_scripts_sentences_in_order_as_one_text(tmp_path: Path) -> None:
    _, _, voice, _ = _finish_through_fakes(tmp_path, [
        {"text": NOTICE, "source": ISSUE_URL},
        {"text": "An open-weights model arrived today.", "source": STORY_URL},
    ])

    assert voice.heard == [f"{NOTICE} An open-weights model arrived today."]


def test_a_gemini_reply_labelled_wav_that_is_not_wav_is_wrapped_as_pcm_not_passed_on() -> None:
    not_wav = b"#EXTM3U\n#EXT-X-MEDIA-SEQUENCE:0\n"

    answered = GeminiVoice(
        api_key="not-a-real-key", transport=_FakeGemini(not_wav, mime="audio/wav")
    ).speak("Hello.")

    assert (answered[:4], answered[8:12], answered[-len(not_wav):]) == (b"RIFF", b"WAVE", not_wav)


def test_the_voices_audio_is_read_as_wav_by_name_never_by_ffmpegs_guess() -> None:
    from podcaster.audio import finishing

    render = finishing._render_args(  # pyright: ignore[reportPrivateUsage]
        Path("voiced.wav"), -3.0, Path("out.mp3")
    )
    measure = finishing._measure_args(  # pyright: ignore[reportPrivateUsage]
        Path("voiced.wav"), input_format="wav"
    )

    assert (render[render.index("-i") - 2 : render.index("-i")],
            measure[measure.index("-i") - 2 : measure.index("-i")]) == (["-f", "wav"], ["-f", "wav"])


class _FailingSigning(_FakeFinishing):
    def sign(self, mp3: Path, credentials: Any, *, parent: Path | None = None) -> None:
        from podcaster.audio import SigningError

        raise SigningError("c2patool exited 1: no signing today")


def test_a_signing_failure_in_finish_leaves_the_folder_as_it_was(tmp_path: Path) -> None:
    from podcaster.audio import SigningError

    with pytest.raises(SigningError):
        _finish_through_fakes(tmp_path, fake=_FailingSigning())

    assert sorted(p.name for p in (tmp_path / "2026-12-31").iterdir()) == ["script.json"]


def test_duration_reads_an_mp3s_length_in_seconds(tmp_path: Path) -> None:
    import subprocess

    from podcaster.audio.finishing import duration

    mp3 = tmp_path / "tone.mp3"
    subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=220:duration=8",
         "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k", str(mp3)],
        check=True,
    )

    assert abs(duration(mp3) - 8.0) <= 0.1


def test_a_gemini_reply_naming_no_rate_is_answered_as_wav_at_24000() -> None:
    pcm = struct.pack("<4h", 0, 1000, -1000, 0)

    wav = GeminiVoice(
        api_key="not-a-real-key", transport=_FakeGemini(pcm, mime="audio/L16;codec=pcm")
    ).speak("Hello.")

    assert struct.unpack("<I", wav[24:28])[0] == 24000


@pytest.mark.parametrize("rate", ["0", "-8000", "4294967296", "fast"])
def test_a_gemini_reply_naming_an_impossible_rate_is_refused(rate: str) -> None:
    fake = _FakeGemini(b"\x00\x00", mime=f"audio/L16;codec=pcm;rate={rate}")

    with pytest.raises(VoiceError, match="rate"):
        GeminiVoice(api_key="not-a-real-key", transport=fake).speak("Hello.")
