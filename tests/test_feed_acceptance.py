"""T-02 acceptance: Publishing rebuilds the feed from every published episode folder (PRD-01 R15-R18).

The seam is `podcaster.publishing.build_feed(episodes)`: the directory holding one episode folder
per day covered in, the bytes of `feed.xml` out. A folder is published once the publish job has
recorded its merge time in the folder's `published.json`.
"""
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path

ITUNES = "http://www.itunes.com/dtds/podcast-1.0.dtd"
DISCLOSURE = (
    "This episode was written and voiced by AI from public sources, "
    "and reviewed by a human editor."
)


def publish(episodes: Path, day: str, merged_at: str) -> None:
    """Lay down one published episode folder, as the publish job leaves it."""
    folder = episodes / day
    folder.mkdir(parents=True)
    (folder / "published.json").write_text(json.dumps({"version": 1, "merged_at": merged_at}))


def feed_bytes(episodes: Path) -> bytes:
    from podcaster.publishing import build_feed

    feed = build_feed(episodes)
    return feed if isinstance(feed, bytes) else feed.encode("utf-8")


def items_of(feed: bytes) -> list[bytes]:
    return re.findall(rb"<item\b.*?</item>", feed, flags=re.DOTALL)


def test_r15_item_publication_date_is_the_merge_time(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")

    channel = ET.fromstring(feed_bytes(tmp_path)).find("channel")
    assert channel is not None
    (item,) = channel.findall("item")
    pub_date = item.findtext("pubDate")
    assert pub_date is not None
    assert parsedate_to_datetime(pub_date) == datetime(2027, 1, 4, 18, 30, tzinfo=UTC)


def test_r16_item_description_carries_the_ai_disclosure_and_human_review(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")

    channel = ET.fromstring(feed_bytes(tmp_path)).find("channel")
    assert channel is not None
    (item,) = channel.findall("item")
    description = item.findtext("description") or ""
    assert DISCLOSURE in description
    assert "reviewed by a human editor" in description


def test_r17_adding_an_episode_keeps_every_earlier_item_byte_for_byte(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")
    publish(tmp_path, "2027-01-05", "2027-01-05T19:05:00Z")
    before = items_of(feed_bytes(tmp_path))
    assert len(before) == 2

    publish(tmp_path, "2027-01-06", "2027-01-06T17:45:00Z")
    after_feed = feed_bytes(tmp_path)

    assert len(items_of(after_feed)) == 3
    for item in before:
        assert item in after_feed


def test_r18_feed_is_rss_2_with_the_itunes_namespace_and_blocked(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")
    publish(tmp_path, "2027-01-05", "2027-01-05T19:05:00Z")

    rss = ET.fromstring(feed_bytes(tmp_path))
    assert rss.tag == "rss"
    assert rss.get("version") == "2.0"
    (channel,) = rss.findall("channel")
    for required in ("title", "link", "description"):
        assert (channel.findtext(required) or "").strip(), f"channel has a {required}"
    items = channel.findall("item")
    assert len(items) == 2
    for item in items:
        assert item.findtext("title") or item.findtext("description")
    block = channel.find("{" + ITUNES + "}block")
    assert block is not None, "itunes:block in the iTunes namespace"
    assert (block.text or "").strip().lower() == "yes"


def test_r18_the_feed_stage_writes_the_rebuilt_feed(tmp_path: Path) -> None:
    from podcaster.publishing import build_feed

    episodes = tmp_path / "episodes"
    publish(episodes, "2027-01-04", "2027-01-04T18:30:00Z")
    publish(episodes, "2027-01-05", "2027-01-05T19:05:00Z")
    out = tmp_path / "site" / "feed.xml"
    out.parent.mkdir()

    result = subprocess.run(
        [sys.executable, "-m", "podcaster", "publishing", "feed", str(episodes), "--out", str(out)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    expected = build_feed(episodes)
    assert out.read_bytes() == (expected if isinstance(expected, bytes) else expected.encode("utf-8"))
    rss = ET.fromstring(out.read_bytes())
    assert rss.tag == "rss"
    assert rss.get("version") == "2.0"
