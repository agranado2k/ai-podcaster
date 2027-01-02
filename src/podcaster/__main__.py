"""The `podcaster` command: one subcommand group per context of ADR-0001."""
import argparse

from podcaster.audio import cli as audio_cli

CONTEXTS = {
    "editorial": "intake, story selection and the script",
    "gates": "fact-check, audio check and law-check",
    "audio": "voice, mastering, watermark, tags and signature",
    "publishing": "the feed and the show notes",
    "review-record": "labels, the weekly summary and the clean run",
    "shell": "the workflow shell, the one context that talks to GitHub",
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="podcaster", description=__doc__)
    sub = parser.add_subparsers(dest="context", metavar="<context>")
    contexts = {name: sub.add_parser(name, help=summary) for name, summary in CONTEXTS.items()}
    audio_cli.register(contexts["audio"])
    args = parser.parse_args(argv)
    if args.context is None:
        parser.print_help()
    if run := getattr(args, "run", None):
        return run(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
