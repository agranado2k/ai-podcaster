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


def test_the_tone_voice_is_chosen_by_name(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "tone")

    assert voice_from_environment().name == "tone"


def test_an_unknown_voice_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "robot")

    with pytest.raises(VoiceError, match="robot"):
        voice_from_environment()


def test_the_gemini_voice_needs_its_key_and_never_names_the_key_when_it_is_missing(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("PODCASTER_VOICE", "gemini")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY_FILE", str(tmp_path / "absent.key"))

    with pytest.raises(VoiceError, match="GEMINI_API_KEY"):
        voice_from_environment()


class _FakeGemini:
    """Records the one request the adapter makes and answers with a Gemini-shaped reply."""

    def __init__(self, pcm: bytes) -> None:
        self.pcm = pcm
        self.requests: list[tuple[str, dict[str, str], dict[str, Any]]] = []

    def __call__(self, url: str, headers: dict[str, str], body: bytes) -> bytes:
        self.requests.append((url, headers, json.loads(body)))
        return json.dumps({"candidates": [{"content": {"parts": [{"inlineData": {
            "mimeType": "audio/L16;codec=pcm;rate=24000",
            "data": base64.b64encode(self.pcm).decode(),
        }}]}}]}).encode()


def test_the_gemini_voice_asks_for_charon_on_gemini_3_8_flash_tts_and_answers_with_wav() -> None:
    pcm = struct.pack("<4h", 0, 1000, -1000, 0)
    fake = _FakeGemini(pcm)

    wav = GeminiVoice(api_key="not-a-real-key", transport=fake).speak("Hello.")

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
        wav[:4], wav[8:12], struct.unpack("<I", wav[24:28])[0], wav[-len(pcm):],
    ) == (True, False, "not-a-real-key", "Charon", ["AUDIO"], True, b"RIFF", b"WAVE", 24000, pcm)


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

    def fake_urlopen(request: urllib.request.Request, timeout: float) -> io.BytesIO:
        sent.append((request, timeout))
        return io.BytesIO(b"the reply")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)

    reply = voice._https_post(  # pyright: ignore[reportPrivateUsage]
        "https://example.invalid/tts", {"content-type": "application/json"}, b"{}"
    )

    request, timeout = sent[0]
    assert (
        reply, request.get_method(), request.full_url, request.data,
        request.get_header("Content-type"), timeout,
    ) == (b"the reply", "POST", "https://example.invalid/tts", b"{}", "application/json", 300)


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

    def speak(self, text: str) -> bytes:
        return b"RIFF the voice's own audio"


def test_finish_voices_masters_tags_then_signs_with_the_voices_audio_as_parent_through_its_seams(
    tmp_path: Path,
) -> None:
    from podcaster.audio import SigningCredentials
    from podcaster.audio.stage import finish

    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": [{"text": NOTICE, "source": ISSUE_URL}]})
    fake = _FakeFinishing()
    credentials = SigningCredentials(certificate=tmp_path / "c.pem", private_key=tmp_path / "k.pem")

    record = finish(
        folder, _FakeVoice(), credentials, mastering=fake, tagging=fake, signing=fake
    )

    assert (
        fake.calls,
        (folder / "episode.mp3").read_bytes(),
        json.loads((folder / "audio.json").read_text()),
    ) == (
        [
            ("master", b"RIFF the voice's own audio"),
            ("tag", "Episode 2026-12-31"),
            ("measure", b"mastered+tagged"),
            ("sign", b"RIFF the voice's own audio"),
        ],
        b"mastered+tagged+signed",
        record.model_dump(mode="json"),
    )


def test_finish_writes_the_episode_when_the_temporary_directory_is_on_another_filesystem(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import errno
    import tempfile

    from podcaster.audio import SigningCredentials
    from podcaster.audio.stage import finish

    folder = tmp_path / "2026-12-31"
    _write_script(folder, {"sentences": [{"text": NOTICE, "source": ISSUE_URL}]})
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(elsewhere))
    plain_replace = Path.replace

    def replace_within_one_filesystem(self: Path, target: Any) -> Path:
        if self.is_relative_to(elsewhere) != Path(target).is_relative_to(elsewhere):
            raise OSError(errno.EXDEV, "Invalid cross-device link")
        return plain_replace(self, target)

    monkeypatch.setattr(Path, "replace", replace_within_one_filesystem)
    fake = _FakeFinishing()
    credentials = SigningCredentials(certificate=tmp_path / "c.pem", private_key=tmp_path / "k.pem")

    finish(folder, _FakeVoice(), credentials, mastering=fake, tagging=fake, signing=fake)

    assert (folder / "episode.mp3").read_bytes() == b"mastered+tagged+signed"
