"""`podcaster audio finish`: from the folder's `script.json` to its signed `episode.mp3` and
`audio.json` — voice, master, tag, sign, in that order (PRD-01 R7-R10)."""
import tempfile
from datetime import date
from pathlib import Path

from pydantic import BaseModel, ConfigDict

from podcaster.audio.finishing import (
    C2paSigning,
    EpisodeTags,
    FfmpegMastering,
    FfmpegTagging,
    Mastering,
    SigningCredentials,
    Signing,
    Tagging,
)
from podcaster.audio.script import read_script
from podcaster.audio.voice import Voice

SHOW = "ai-podcaster"
EPISODE_FILE = "episode.mp3"
AUDIO_RECORD_FILE = "audio.json"


class AudioRecord(BaseModel):
    """`audio.json`: what Audio made, for the gates and Publishing to read."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    episode: str
    day: date
    title: str
    show: str
    voice: str
    duration_seconds: float
    integrated_lufs: float
    true_peak_dbtp: float
    signed: bool


_MASTERING = FfmpegMastering()
_TAGGING = FfmpegTagging()
_SIGNING = C2paSigning()


def finish(
    folder: Path,
    voice: Voice,
    credentials: SigningCredentials,
    *,
    mastering: Mastering = _MASTERING,
    tagging: Tagging = _TAGGING,
    signing: Signing = _SIGNING,
) -> AudioRecord:
    """Voice the folder's script, master it, tag it and sign it into `episode.mp3`, then write
    `audio.json`. The voice's own audio is the signature's parent ingredient, so a manifest the
    voice signed is kept; it is not left in the folder. The work is staged in a hidden directory
    inside the folder, so the finished episode is renamed into place on the same filesystem."""
    script = read_script(folder)
    tags = EpisodeTags(title=f"Episode {script.day.isoformat()}", day=script.day, show=SHOW)
    episode = folder / EPISODE_FILE
    with tempfile.TemporaryDirectory(dir=folder, prefix=".audio-") as work:
        voiced = Path(work) / "voice.wav"
        spoken = voice.speak(script.spoken_text())
        voiced.write_bytes(spoken)
        staged = Path(work) / EPISODE_FILE
        mastering.master(spoken, staged)
        tagging.tag(staged, tags)
        loudness = mastering.measure(staged)
        signing.sign(staged, credentials, parent=voiced)
        record = AudioRecord(
            episode=EPISODE_FILE,
            day=script.day,
            title=tags.title,
            show=tags.show,
            voice=voice.name,
            duration_seconds=round(mastering.duration(staged), 3),
            integrated_lufs=loudness.integrated_lufs,
            true_peak_dbtp=loudness.true_peak_dbtp,
            signed=True,
        )
        staged.replace(episode)
    (folder / AUDIO_RECORD_FILE).write_text(record.model_dump_json(indent=2) + "\n")
    return record
