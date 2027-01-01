"""The live contract check for the Gemini voice (PRD-01 R7), run on demand by the operator:

    uv run python ops/gemini-voice-contract.py

One short request to Gemini 3.8 Flash TTS, voice Charon, through the same adapter the stage uses,
with the key from GEMINI_API_KEY or ~/.config/ai-podcaster/gemini.key. It checks that the reply
decodes to WAV audio of a plausible length and writes it to a temporary file to listen to. It
prints no key. No test and no CI job runs it: it spends the operator's quota.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from podcaster.audio.voice import GeminiVoice, VoiceError

SENTENCE = "This is the ai-podcaster voice check, read by Charon."


def main() -> int:
    try:
        voice = GeminiVoice.from_environment()
        wav = voice.speak(SENTENCE)
    except VoiceError as error:
        print(f"FAIL  {error}", file=sys.stderr)
        return 1
    out = Path(tempfile.mkdtemp(prefix="gemini-voice-")) / "check.wav"
    out.write_bytes(wav)
    duration = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
        capture_output=True, text=True, check=True,
    ).stdout.strip())
    if wav[:4] != b"RIFF" or not 1.0 <= duration <= 30.0:
        print(f"FAIL  reply is not the expected WAV: {duration:.1f} s at {out}", file=sys.stderr)
        return 1
    print(f"OK    {voice.name}: {duration:.1f} s of WAV at {out} — listen to it")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
