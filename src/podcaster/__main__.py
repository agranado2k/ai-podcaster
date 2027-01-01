"""The `podcaster` command: one subcommand group per context of ADR-0001."""
import argparse
from pathlib import Path

CONTEXTS = {
    "editorial": "intake, story selection and the script",
    "gates": "fact-check, audio check and law-check",
    "audio": "voice, mastering, watermark, tags and signature",
    "publishing": "the feed and the show notes",
    "review-record": "labels, the weekly summary and the clean run",
    "shell": "the workflow shell, the one context that talks to GitHub",
}


def write_feed(args: argparse.Namespace) -> None:
    from podcaster.publishing import build_feed

    args.out.write_bytes(build_feed(args.episodes))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="podcaster", description=__doc__)
    sub = parser.add_subparsers(dest="context", metavar="<context>")
    parsers = {name: sub.add_parser(name, help=summary) for name, summary in CONTEXTS.items()}
    publishing = parsers["publishing"].add_subparsers(dest="stage", metavar="<stage>")
    feed = publishing.add_parser("feed", help="write feed.xml from the episode folders")
    feed.add_argument("episodes", type=Path, help="the directory of episode folders")
    feed.add_argument("--out", type=Path, required=True, help="where to write feed.xml")
    feed.set_defaults(run=write_feed)
    args = parser.parse_args(argv)
    run = getattr(args, "run", None)
    if run is not None:
        run(args)
    elif args.context is None:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
