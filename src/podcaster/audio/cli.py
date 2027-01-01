"""Audio's stages on the `podcaster` command: `podcaster audio finish <folder>`."""
import argparse
import sys
from pathlib import Path

from podcaster.audio.finishing import SigningCredentials, SigningError
from podcaster.audio.stage import finish
from podcaster.audio.voice import VoiceError, voice_from_environment


def register(parser: argparse.ArgumentParser) -> None:
    stages = parser.add_subparsers(dest="stage", metavar="<stage>")
    stage = stages.add_parser(
        "finish",
        help="voice, master, tag and sign the folder's script into episode.mp3 and audio.json",
        description=(
            "Reads script.json; writes episode.mp3 and audio.json. The voice is PODCASTER_VOICE "
            "(gemini or tone); the signing certificate and key are PODCASTER_SIGNING_CERT and "
            "PODCASTER_SIGNING_KEY; c2patool is C2PATOOL or on PATH."
        ),
    )
    stage.add_argument("folder", type=Path, help="the episode folder")
    stage.set_defaults(run=_finish)


def _finish(args: argparse.Namespace) -> int:
    try:
        record = finish(args.folder, voice_from_environment(), SigningCredentials.from_environment())
    except (OSError, ValueError, VoiceError, SigningError) as error:
        print(f"podcaster audio finish: {error}", file=sys.stderr)
        return 1
    print(
        f"{args.folder / record.episode}: {record.duration_seconds:.1f} s, "
        f"{record.integrated_lufs} LUFS, true peak {record.true_peak_dbtp} dBTP, signed"
    )
    return 0
