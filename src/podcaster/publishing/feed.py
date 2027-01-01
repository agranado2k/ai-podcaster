"""The feed: `feed.xml`, rebuilt at publish from every published episode (PRD-01 R13, R15-R18).

`render_feed` is the pure core; `build_feed` is the edge that reads the episode folders.
Each item is rendered from its own episode alone, so adding an episode never changes the
bytes of an earlier item (R17).
"""
from collections.abc import Iterable
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

from pydantic import AwareDatetime, BaseModel, ConfigDict

SHOW_TITLE = "ai-podcaster"
SHOW_LINK = "https://podcast.agranado.com/"
SHOW_DESCRIPTION = "A daily AI news podcast, written and voiced by AI, reviewed by a human editor."
AI_DISCLOSURE = (
    "This episode was written and voiced by AI from public sources, "
    "and reviewed by a human editor."
)
ITUNES = "http://www.itunes.com/dtds/podcast-1.0.dtd"
PUBLISHED_FILE = "published.json"


class PublishedRecord(BaseModel):
    """`published.json`: what the publish job records in an episode folder when it is merged."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: int
    merged_at: AwareDatetime


class PublishedEpisode(BaseModel):
    """A published episode: the day it covers and the merge time of its review pull request."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    day: str
    merged_at: datetime


def render_item(episode: PublishedEpisode) -> str:
    return (
        "<item>"
        f"<title>Episode {escape(episode.day)}</title>"
        f'<guid isPermaLink="false">{escape(episode.day)}</guid>'
        f"<pubDate>{format_datetime(episode.merged_at)}</pubDate>"
        f"<description>{escape(AI_DISCLOSURE)}</description>"
        "</item>"
    )


def render_feed(episodes: Iterable[PublishedEpisode]) -> bytes:
    """RSS 2.0 with the iTunes namespace, blocked from directories, newest episode first."""
    items = "".join(
        render_item(e) for e in sorted(episodes, key=lambda e: e.merged_at, reverse=True)
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<rss version="2.0" xmlns:itunes="{ITUNES}">'
        "<channel>"
        f"<title>{escape(SHOW_TITLE)}</title>"
        f"<link>{escape(SHOW_LINK)}</link>"
        f"<description>{escape(SHOW_DESCRIPTION)}</description>"
        "<language>en</language>"
        "<itunes:block>yes</itunes:block>"
        f"{items}"
        "</channel>"
        "</rss>\n"
    ).encode("utf-8")


def read_published(episodes: Path) -> list[PublishedEpisode]:
    """Every episode folder under `episodes` whose `published.json` records a merge time."""
    published: list[PublishedEpisode] = []
    for folder in sorted(p for p in episodes.iterdir() if p.is_dir()):
        record_file = folder / PUBLISHED_FILE
        if not record_file.is_file():
            continue
        record = PublishedRecord.model_validate_json(record_file.read_text())
        published.append(PublishedEpisode(day=folder.name, merged_at=record.merged_at))
    return published


def build_feed(episodes: Path) -> bytes:
    """The bytes of `feed.xml`, as a function of the published episode folders under `episodes`."""
    return render_feed(read_published(episodes))
