"""Editorial: intake, story selection and the script (ADR-0001)."""
import logging
from datetime import date
from pathlib import Path

from podcaster.editorial.intake import Fetcher, NoStory, read_allowlist, take_story
from podcaster.editorial.script import ScriptRefused, script_from_reply
from podcaster.editorial.writer import Writer, WriterFailed

__all__ = ["script_stage"]

log = logging.getLogger("podcaster.editorial")


def script_stage(
    *, day: date, episode_folder: Path, fetcher: Fetcher, writer: Writer, allowlist: Path
) -> int:
    """The script stage: the day's story to `script.json` in the episode folder.

    Returns 0 when it wrote the script, 1 when it stopped; each reason is logged.
    """
    try:
        story = take_story(day, fetcher, read_allowlist(allowlist.read_text(encoding="utf-8")))
        reply = writer.write(
            headline=story.headline, source_url=story.url, original_text=story.original_text
        )
        script = script_from_reply(reply, day=day, issue_url=story.issue_url, source_url=story.url)
    except (NoStory, WriterFailed, ScriptRefused) as reason:
        log.warning("stopped without a script: %s", reason)
        return 1
    (episode_folder / "script.json").write_text(
        script.model_dump_json(indent=2) + "\n", encoding="utf-8"
    )
    log.info("wrote %s", episode_folder / "script.json")
    return 0
