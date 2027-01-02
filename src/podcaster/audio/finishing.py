"""Finishing the episode's audio: mastering (R8), ID3 tags (R9) and the C2PA signature (R10).

Each step is an adapter over a real tool — ffmpeg for the first two, c2patool for the third —
and the order is fixed by what each tool keeps: ffmpeg drops an MP3's C2PA frame on any rewrite
(D-01 spike P2), so the signature is always the last thing done to the file.
"""
import json
import os
import shutil
import subprocess
import tempfile
from datetime import date
from pathlib import Path
from typing import Protocol

from pydantic import BaseModel, ConfigDict

AI_NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)

TARGET_LUFS = -16.0
# The limiter holds sample peaks at −3.5 dBFS at 192 kHz — close to the true peak — so the MP3
# encoder's own overshoot cannot carry the true peak past R8's −2 dBTP ceiling.
_LIMIT = 10 ** (-3.5 / 20)
_LOUDNESS_TOLERANCE = 0.3
_RENDERS = 5


def _ffmpeg(*args: str) -> str:
    """Run ffmpeg, returning its stderr — where its analysis filters print."""
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", *args], capture_output=True, text=True, check=True
    ).stderr


def _last_json_object(text: str) -> dict[str, str]:
    return json.loads(text[text.rindex("{") : text.rindex("}") + 1])


def _render_args(source: Path, gain_db: float, out: Path) -> list[str]:
    chain = (
        f"aresample=192000,volume={gain_db:.2f}dB,"
        f"alimiter=limit={_LIMIT:.4f}:level=false:attack=1:release=50,aresample=44100"
    )
    return [
        "-v", "error", "-y", "-f", "wav", "-i", str(source), "-af", chain,
        "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k", str(out),
    ]


def _render(source: Path, gain_db: float, out: Path) -> None:
    _ffmpeg(*_render_args(source, gain_db, out))


def master(voiced: bytes, out: Path) -> None:
    """Master the voice's audio into an MP3 at `out` (R8): a gain to −16 LUFS integrated and a
    true-peak limiter, the gain corrected from the encoded MP3's own measurement until it lands
    within 0.3 LU — loudnorm's dynamic mode undershoots on speech (−17.4 LUFS on the P12 clip)."""
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "voiced.wav"
        source.write_bytes(voiced)
        gain = TARGET_LUFS - measure(source, input_format="wav").integrated_lufs
        for _ in range(_RENDERS):
            _render(source, gain, out)
            miss = TARGET_LUFS - measure(out).integrated_lufs
            if abs(miss) <= _LOUDNESS_TOLERANCE:
                return
            gain += miss


class Loudness(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    integrated_lufs: float
    true_peak_dbtp: float


def _measure_args(audio: Path, *, input_format: str | None = None) -> list[str]:
    forced = ["-f", input_format] if input_format else []
    return [*forced, "-i", str(audio), "-af", "loudnorm=print_format=json", "-f", "null", "-"]


def measure(audio: Path, *, input_format: str | None = None) -> Loudness:
    """Measure an audio file's integrated loudness and true peak, as R8 states them.
    `input_format` names the demuxer, where ffmpeg should not guess it from the content."""
    measured = _last_json_object(_ffmpeg(*_measure_args(audio, input_format=input_format)))
    return Loudness(
        integrated_lufs=float(measured["input_i"]), true_peak_dbtp=float(measured["input_tp"])
    )


class EpisodeTags(BaseModel):
    """What the episode's ID3 tags say (R9): its title, the day covered and the show's name.
    The AI-disclosure comment is fixed text, the spoken notice, and not the caller's to word."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    title: str
    day: date
    show: str


def _tag_args(mp3: Path, tags: EpisodeTags, tagged: Path) -> list[str]:
    return [
        "-v", "error", "-y", "-i", str(mp3), "-map", "0:a", "-c", "copy",
        "-map_metadata", "-1", "-id3v2_version", "4",
        "-metadata", f"title={tags.title}",
        "-metadata", f"date={tags.day.isoformat()}",
        "-metadata", f"album={tags.show}",
        "-metadata", f"artist={tags.show}",
        "-metadata", f"comment={AI_NOTICE}",
        str(tagged),
    ]


def tag(mp3: Path, tags: EpisodeTags) -> None:
    """Write the episode's ID3 tags into `mp3`, in place, the audio itself copied untouched."""
    tagged = mp3.with_name(f".{mp3.name}.tagged.mp3")
    try:
        _ffmpeg(*_tag_args(mp3, tags, tagged))
        tagged.replace(mp3)
    finally:
        tagged.unlink(missing_ok=True)


class SigningCredentials(BaseModel):
    """The project's signing certificate (PEM, the leaf first, then any intermediates) and its
    EC P-256 private key (PEM, PKCS#8). Issued by the project's own CA, whose key stays offline."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    certificate: Path
    private_key: Path

    @classmethod
    def from_environment(cls) -> "SigningCredentials":
        """Read the paths from `PODCASTER_SIGNING_CERT` and `PODCASTER_SIGNING_KEY`."""
        missing = [n for n in ("PODCASTER_SIGNING_CERT", "PODCASTER_SIGNING_KEY") if not os.environ.get(n)]
        if missing:
            raise SigningError(f"set {' and '.join(missing)} to sign the episode")
        return cls(
            certificate=Path(os.environ["PODCASTER_SIGNING_CERT"]),
            private_key=Path(os.environ["PODCASTER_SIGNING_KEY"]),
        )


class SigningError(RuntimeError):
    """The episode could not be signed; the message says why, and never holds key material."""


def c2patool() -> str:
    """The pinned c2patool: the `C2PATOOL` environment variable, else `c2patool` on `PATH`."""
    found = os.environ.get("C2PATOOL") or shutil.which("c2patool")
    if not found:
        raise SigningError("c2patool not found: set C2PATOOL to its path or put it on PATH")
    return found


def sign(mp3: Path, credentials: SigningCredentials, *, parent: Path | None = None) -> None:
    """Sign `mp3` in place with a C2PA manifest under the project's certificate (R10).

    `parent` is the voice's own audio, as the voice delivered it: it becomes the manifest's
    `parentOf` ingredient, so a manifest the voice signed is kept inside ours."""
    manifest = {
        "alg": "es256",
        "sign_cert": str(credentials.certificate),
        "private_key": str(credentials.private_key),
        "claim_generator_info": [{"name": "ai-podcaster", "version": "0.0.0"}],
        "assertions": [
            {
                "label": "c2pa.actions",
                "data": {
                    "actions": [
                        {
                            "action": "c2pa.created",
                            "description": AI_NOTICE,
                            "digitalSourceType": (
                                "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
                            ),
                        }
                    ]
                },
            }
        ],
    }
    with tempfile.TemporaryDirectory() as work:
        manifest_file = Path(work) / "manifest.json"
        manifest_file.write_text(json.dumps(manifest))
        signed = Path(work) / mp3.name
        command = [c2patool(), str(mp3), "-m", str(manifest_file), "-o", str(signed), "-f"]
        if parent is not None:
            command += ["--parent", str(parent)]
        run = subprocess.run(command, capture_output=True, text=True, check=False)
        if run.returncode != 0:
            raise SigningError(f"c2patool exited {run.returncode}: {run.stderr.strip()[-500:]}")
        shutil.move(signed, mp3)


def duration(audio: Path) -> float:
    """An audio file's duration in seconds, as ffprobe reads it."""
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(audio)],
        capture_output=True, text=True, check=True,
    ).stdout.strip())


class Mastering(Protocol):
    """Audio's mastering port (R8): the gain and limiter, and the measurements the record keeps."""

    def master(self, voiced: bytes, out: Path) -> None: ...

    def measure(self, audio: Path) -> Loudness: ...

    def duration(self, audio: Path) -> float: ...


class Tagging(Protocol):
    """Audio's tagging port (R9)."""

    def tag(self, mp3: Path, tags: EpisodeTags) -> None: ...


class Signing(Protocol):
    """Audio's signing port (R10)."""

    def sign(
        self, mp3: Path, credentials: SigningCredentials, *, parent: Path | None = None
    ) -> None: ...


class FfmpegMastering:
    """The mastering port over ffmpeg and ffprobe."""

    def master(self, voiced: bytes, out: Path) -> None:
        master(voiced, out)

    def measure(self, audio: Path) -> Loudness:
        return measure(audio)

    def duration(self, audio: Path) -> float:
        return duration(audio)


class FfmpegTagging:
    """The tagging port over ffmpeg."""

    def tag(self, mp3: Path, tags: EpisodeTags) -> None:
        tag(mp3, tags)


class C2paSigning:
    """The signing port over the pinned c2patool."""

    def sign(
        self, mp3: Path, credentials: SigningCredentials, *, parent: Path | None = None
    ) -> None:
        sign(mp3, credentials, parent=parent)
