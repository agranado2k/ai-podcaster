"""Publishing's feed rebuild, beyond the approved acceptance tests (T-02).

The living spec's requirements are held by the approved tests in tests/test_feed_acceptance.py,
one per id: episode/R15 (the merge time as the date), episode/R16 (the AI disclosure),
episode/R17 (earlier items byte for byte), episode/R18 (RSS 2.0, iTunes, itunes:block, the stage).
"""
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from podcaster.publishing import build_feed
from podcaster.publishing.feed import PublishedEpisode


def publish(episodes: Path, day: str, merged_at: str) -> None:
    folder = episodes / day
    folder.mkdir(parents=True)
    (folder / "published.json").write_text(json.dumps({"version": 1, "merged_at": merged_at}))


def item_guids(feed: bytes) -> list[str]:
    return [g.decode() for g in re.findall(rb"<guid[^>]*>([^<]*)</guid>", feed)]


def test_an_episode_folder_without_a_merge_time_is_not_in_the_feed(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")
    (tmp_path / "2027-01-05").mkdir()

    assert item_guids(build_feed(tmp_path)) == ["2027-01-04"]


def test_items_run_newest_first(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-05", "2027-01-05T19:05:00Z")
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")

    assert item_guids(build_feed(tmp_path)) == ["2027-01-05", "2027-01-04"]


def test_the_feed_is_the_same_bytes_every_time_it_is_built(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00Z")

    assert build_feed(tmp_path) == build_feed(tmp_path)


def test_a_misspelt_field_in_published_json_fails_loudly(tmp_path: Path) -> None:
    folder = tmp_path / "2027-01-04"
    folder.mkdir()
    (folder / "published.json").write_text(
        json.dumps({"version": 1, "merged_at": "2027-01-04T18:30:00Z", "mergedat": "x"})
    )

    with pytest.raises(ValidationError):
        build_feed(tmp_path)


def test_a_merge_time_without_a_zone_is_refused(tmp_path: Path) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-04T18:30:00")

    with pytest.raises(ValidationError):
        build_feed(tmp_path)


def test_items_follow_the_merge_time_when_it_disagrees_with_the_folder_order(
    tmp_path: Path,
) -> None:
    publish(tmp_path, "2027-01-04", "2027-01-06T09:00:00Z")
    publish(tmp_path, "2027-01-05", "2027-01-05T19:05:00Z")

    assert item_guids(build_feed(tmp_path)) == ["2027-01-04", "2027-01-05"]


def test_a_published_episode_refuses_a_merge_time_without_a_zone() -> None:
    with pytest.raises(ValidationError):
        PublishedEpisode(day="2027-01-04", merged_at=datetime(2027, 1, 4, 18, 30))


def test_a_folder_name_with_xml_characters_is_escaped_in_the_item(tmp_path: Path) -> None:
    publish(tmp_path, "a&b<c", "2027-01-04T18:30:00Z")

    item = ET.fromstring(build_feed(tmp_path)).find("channel/item")

    assert item is not None
    assert item.findtext("guid") == "a&b<c"
    assert item.findtext("title") == "Episode a&b<c"


def test_a_missing_episodes_directory_fails_loudly(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        build_feed(tmp_path / "missing")
