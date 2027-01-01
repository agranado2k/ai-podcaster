"""`podcaster audio finish`: from the folder's `script.json` to its signed `episode.mp3` and
`audio.json` — voice, master, tag, sign, in that order (PRD-01 R7-R10)."""
import subprocess
import tempfile
from datetime import date
from pathlib import Path

from pydantic import BaseModel, ConfigDict

from podcaster.audio.finishing import (
    EpisodeTags,
    SigningCredentials,
    master,
    measure,
    sign,
    tag,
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


def _duration(audio: Path) -> float:
    return float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(audio)],
        capture_output=True, text=True, check=True,
    ).stdout.strip())


def finish(folder: Path, voice: Voice, credentials: SigningCredentials) -> AudioRecord:
    """Voice the folder's script, master it, tag it and sign it into `episode.mp3`, then write
    `audio.json`. The voice's own audio is the signature's parent ingredient, so a manifest the
    voice signed is kept; it is not left in the folder."""
    script = read_script(folder)
    tags = EpisodeTags(title=f"Episode {script.day.isoformat()}", day=script.day, show=SHOW)
    episode = folder / EPISODE_FILE
    with tempfile.TemporaryDirectory() as work:
        voiced = Path(work) / "voice.wav"
        voiced.write_bytes(voice.speak(script.spoken_text()))
        staged = Path(work) / EPISODE_FILE
        master(voiced.read_bytes(), staged)
        tag(staged, tags)
        loudness = measure(staged)
        sign(staged, credentials, parent=voiced)
        record = AudioRecord(
            episode=EPISODE_FILE,
            day=script.day,
            title=tags.title,
            show=tags.show,
            voice=voice.name,
            duration_seconds=round(_duration(staged), 3),
            integrated_lufs=loudness.integrated_lufs,
            true_peak_dbtp=loudness.true_peak_dbtp,
            signed=True,
        )
        staged.replace(episode)
    (folder / AUDIO_RECORD_FILE).write_text(record.model_dump_json(indent=2) + "\n")
    return record
