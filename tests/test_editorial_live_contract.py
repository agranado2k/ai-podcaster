"""The live contract check against TLDR AI and the writer — manual, run on demand.

Skipped unless `PODCASTER_LIVE=1` is set, so the suite never calls the network or a model:

    PODCASTER_LIVE=1 ANTHROPIC_API_KEY=… uv run pytest -q tests/test_editorial_live_contract.py

It checks the shapes the stage relies on, not any day's news: TLDR AI's feed still parses and
lists issues, an issue page still tags its stories, and the writer still replies in the
script's shape. It makes one writer request.
"""
import os
from pathlib import Path

import pytest

from podcaster.editorial.intake import (
    TLDR_AI_FEED,
    issue_stories,
    read_allowlist,
    take_story,
)

pytestmark = pytest.mark.skipif(
    os.environ.get("PODCASTER_LIVE") != "1", reason="live contract check: set PODCASTER_LIVE=1"
)

ALLOWLIST = Path(__file__).parent.parent / "config" / "allowlist.txt"


# episode/R1: TLDR AI's feed and its latest issue page still have the shape intake reads.
def test_tldr_ai_still_has_the_shape_intake_reads() -> None:
    import xml.etree.ElementTree as ElementTree

    from podcaster.editorial.fetcher import HttpFetcher

    fetcher = HttpFetcher()
    items = list(ElementTree.fromstring(fetcher.fetch(TLDR_AI_FEED)).iter("item"))
    assert items, "the feed lists no issue"
    latest = (items[0].findtext("link") or "").strip()
    assert issue_stories(fetcher.fetch(latest)), f"{latest} tags no story"


# episode/R6: the writer still replies with a script in the expected shape.
def test_the_writer_still_replies_in_the_script_shape() -> None:
    from email.utils import parsedate_to_datetime
    import xml.etree.ElementTree as ElementTree

    from podcaster.editorial.fetcher import HttpFetcher
    from podcaster.editorial.script import script_from_reply
    from podcaster.editorial.writer import AnthropicWriter

    fetcher = HttpFetcher()
    item = next(ElementTree.fromstring(fetcher.fetch(TLDR_AI_FEED)).iter("item"))
    day = parsedate_to_datetime(item.findtext("pubDate") or "").date()
    story = take_story(day, fetcher, read_allowlist(ALLOWLIST.read_text(encoding="utf-8")))
    reply = AnthropicWriter().write(
        headline=story.headline, source_url=story.url, original_text=story.original_text
    )
    script = script_from_reply(reply, day=day, issue_url=story.issue_url, source_url=story.url)
    assert len(script.sentences) > 2
