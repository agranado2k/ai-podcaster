"""Intake, for the tracer bullet: the day's TLDR AI issue, and its first story that may be used.

The parsing and the choices are pure functions over page text; `take_story` is the one function
that reads pages, and it reads them only through the `Fetcher` port.
"""
import logging
import xml.etree.ElementTree as ElementTree
from dataclasses import dataclass
from datetime import date
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from typing import Protocol
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TLDR_AI_FEED = "https://tldr.tech/api/rss/ai"
_TLDR_STORY_TAG = ("utm_source", "tldrai")

log = logging.getLogger("podcaster.editorial")


class Fetcher(Protocol):
    """Reads one page by URL; raises `OSError` for a page that cannot be read."""

    def fetch(self, url: str) -> str: ...


@dataclass(frozen=True)
class IssueStory:
    """A story as TLDR lists it: its headline and the URL of its original."""

    headline: str
    url: str


@dataclass(frozen=True)
class Story:
    """The story intake took: where TLDR listed it, and its original's URL and text."""

    issue_url: str
    headline: str
    url: str
    original_text: str


class NoStory(Exception):
    """Intake found nothing it may use for the day; the reason says why."""


def read_allowlist(text: str) -> frozenset[str]:
    """The allowlist's sites, one per line; blank lines and `#` comments are ignored."""
    sites = (line.split("#", 1)[0].strip().lower() for line in text.splitlines())
    return frozenset(site for site in sites if site)


def on_allowlist(url: str, allowlist: frozenset[str]) -> bool:
    """Whether the URL's site is on the allowlist, or is a subdomain of a site that is."""
    host = (urlsplit(url).hostname or "").lower()
    return any(host == site or host.endswith("." + site) for site in allowlist)


def issue_url(feed_xml: str, day: date) -> str | None:
    """The link of the feed's issue published on `day`, or None when the feed has none."""
    for item in ElementTree.fromstring(feed_xml).iter("item"):
        published = item.findtext("pubDate")
        link = (item.findtext("link") or "").strip()
        if published and link and parsedate_to_datetime(published).date() == day:
            return link
    return None


def issue_stories(issue_html: str) -> list[IssueStory]:
    """The issue's stories in order: the links TLDR tags as its own, tracking removed."""
    parser = _LinkParser()
    parser.feed(issue_html)
    stories: list[IssueStory] = []
    for href, text in parser.links:
        if _TLDR_STORY_TAG in parse_qsl(urlsplit(href).query):
            stories.append(IssueStory(headline=" ".join(text.split()), url=_untracked(href)))
    return stories


def article_text(page_html: str) -> str:
    """The readable text of an original: its `<article>` paragraphs, else the page's."""
    parser = _ParagraphParser()
    parser.feed(page_html)
    paragraphs = parser.in_article or parser.anywhere
    return "\n\n".join(paragraphs)


def take_story(day: date, fetcher: Fetcher, allowlist: frozenset[str]) -> Story:
    """The first story of the day's issue whose original is allowlisted and readable.

    Logs each story skipped with its reason; raises `NoStory` when none is left.
    """
    url = issue_url(fetcher.fetch(TLDR_AI_FEED), day)
    if url is None:
        raise NoStory(f"TLDR AI has no issue for {day.isoformat()}")
    stories = issue_stories(fetcher.fetch(url))
    for story in stories:
        if not on_allowlist(story.url, allowlist):
            log.info("skipped %s: its site is not on the allowlist", story.url)
            continue
        try:
            text = article_text(fetcher.fetch(story.url))
        except OSError as error:
            log.info("skipped %s: the original cannot be read (%s)", story.url, error)
            continue
        if not text:
            log.info("skipped %s: the original holds no readable text", story.url)
            continue
        return Story(issue_url=url, headline=story.headline, url=story.url, original_text=text)
    raise NoStory(
        f"the TLDR AI issue for {day.isoformat()} has no usable original "
        f"({len(stories)} stories skipped)"
    )


def _untracked(url: str) -> str:
    parts = urlsplit(url)
    query = [(key, value) for key, value in parse_qsl(parts.query) if not key.startswith("utm_")]
    return urlunsplit(parts._replace(query=urlencode(query)))


class _LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._href is not None:
            self.links.append((self._href, "".join(self._text)))
            self._href = None


class _ParagraphParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_article: list[str] = []
        self.anywhere: list[str] = []
        self._articles = 0
        self._paragraph: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "article":
            self._articles += 1
        elif tag == "p":
            self._paragraph = []

    def handle_data(self, data: str) -> None:
        if self._paragraph is not None:
            self._paragraph.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "article":
            self._articles = max(0, self._articles - 1)
        elif tag == "p" and self._paragraph is not None:
            text = " ".join("".join(self._paragraph).split())
            if text:
                self.anywhere.append(text)
                if self._articles:
                    self.in_article.append(text)
            self._paragraph = None
