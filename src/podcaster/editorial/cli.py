"""`podcaster editorial …`: the Editorial stages as commands."""
import argparse
import logging
import sys
from datetime import date
from pathlib import Path

DEFAULT_ALLOWLIST = Path("config/allowlist.txt")


def register(editorial: argparse.ArgumentParser) -> None:
    """Add Editorial's stage commands under `podcaster editorial`."""
    stages = editorial.add_subparsers(dest="stage", metavar="<stage>")
    script = stages.add_parser("script", help="one TLDR AI story to script.json")
    script.add_argument("--date", required=True, type=date.fromisoformat, help="the day covered")
    script.add_argument("--folder", required=True, type=Path, help="the episode folder")
    script.add_argument("--allowlist", type=Path, default=DEFAULT_ALLOWLIST)
    script.set_defaults(run=_run_script)


def _run_script(args: argparse.Namespace) -> int:
    from podcaster.editorial import script_stage
    from podcaster.editorial.fetcher import HttpFetcher
    from podcaster.editorial.writer import AnthropicWriter

    try:
        writer = AnthropicWriter()
    except RuntimeError as error:
        sys.stderr.write(f"podcaster editorial script: {error}\n")
        return 2
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    folder: Path = args.folder
    folder.mkdir(parents=True, exist_ok=True)
    status = script_stage(
        day=args.date,
        episode_folder=folder,
        fetcher=HttpFetcher(),
        writer=writer,
        allowlist=args.allowlist,
    )
    if status == 0:
        print_script(folder / "script.json")
    return status


def print_script(path: Path) -> None:
    """Print each sentence of a script with its source beneath it."""
    from podcaster.editorial.script import read_script

    for sentence in read_script(path.read_text(encoding="utf-8")).sentences:
        sys.stdout.write(f"{sentence.text}\n    {sentence.source}\n")
