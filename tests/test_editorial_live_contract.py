"""The live contract check against TLDR AI and the writer — manual, run on demand.

Skipped unless `PODCASTER_LIVE=1` is set, so the suite never calls the network or a model:

    PODCASTER_LIVE=1 ANTHROPIC_API_KEY=… uv run pytest -q tests/test_editorial_live_contract.py

It checks the shapes the stage relies on, not any day's news: TLDR AI's feed still parses and
lists issues, an issue page still tags its stories, and the writer still replies in the
script's shape for a recorded original. It makes one writer request.
"""
import os
from pathlib import Path

import pytest

from podcaster.editorial.intake import TLDR_AI_FEED, issue_stories, issue_url

pytestmark = pytest.mark.skipif(
    os.environ.get("PODCASTER_LIVE") != "1", reason="live contract check: set PODCASTER_LIVE=1"
)

FIXTURES = Path(__file__).parent / "fixtures" / "editorial"
RECORDED_URL = "https://news.example.org/2026/12/31/open-weights-model"
RECORDED_ISSUE = "https://tldr.tech/ai/2026-12-31"


# episode/R1: TLDR AI's feed and its latest issue page still have the shape intake reads.
def test_tldr_ai_still_has_the_shape_intake_reads() -> None:
    import xml.etree.ElementTree as ElementTree
    from email.utils import parsedate_to_datetime

    from podcaster.editorial.fetcher import HttpFetcher

    fetcher = HttpFetcher()
    feed = fetcher.fetch(TLDR_AI_FEED)
    first = next(ElementTree.fromstring(feed).iter("item"), None)
    assert first is not None, "the feed lists no issue"
    day = parsedate_to_datetime(first.findtext("pubDate") or "").date()
    latest = issue_url(feed, day)
    assert latest, f"intake finds no issue in the feed for {day.isoformat()}"
    assert issue_stories(fetcher.fetch(latest)), f"{latest} tags no story"


# episode/R6: the writer still replies with a script in the expected shape, for a recorded
# original, so the check does not rest on whichever story the day's issue leads with.
def test_the_writer_still_replies_in_the_script_shape() -> None:
    from datetime import date

    from podcaster.editorial.intake import article_text
    from podcaster.editorial.script import script_from_reply
    from podcaster.editorial.writer import AnthropicWriter

    original = (FIXTURES / "original-open-weights-model.html").read_text(encoding="utf-8")
    reply = AnthropicWriter().write(
        headline="An open-weights model arrives",
        source_url=RECORDED_URL,
        original_text=article_text(original),
    )
    script = script_from_reply(
        reply, day=date(2026, 12, 31), issue_url=RECORDED_ISSUE, source_url=RECORDED_URL
    )
    assert len(script.sentences) > 2
