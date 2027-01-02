"""Unit tests on intake's pure parts: the allowlist, the feed and the issue page (PRD-01 R1-R3)."""
import logging
from datetime import date
from pathlib import Path

import pytest

from podcaster.editorial.intake import (
    TLDR_AI_FEED,
    NoStory,
    article_text,
    issue_stories,
    issue_url,
    on_allowlist,
    read_allowlist,
    take_story,
)

FIXTURES = Path(__file__).parent / "fixtures" / "editorial"


def _fixture(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


# episode/R1: the allowlist is the operator's file of sites; comments and blanks are not sites.
def test_the_allowlist_reads_one_site_per_line() -> None:
    sites = read_allowlist("# a comment\n\nLab.Example.com  # the lab\nnews.example.org\n")

    assert sites == {"lab.example.com", "news.example.org"}


# episode/R1: a site and its subdomains are on the allowlist.
def test_a_site_and_its_subdomain_are_on_the_allowlist() -> None:
    sites = frozenset({"example.com"})

    assert on_allowlist("https://blog.example.com/post", sites)
    assert on_allowlist("https://example.com/post", sites)


# episode/R1: a look-alike host is not on the allowlist.
def test_a_look_alike_host_is_not_on_the_allowlist() -> None:
    sites = frozenset({"example.com"})

    assert not on_allowlist("https://notexample.com/post", sites)
    assert not on_allowlist("https://example.com.evil.net/post", sites)


# episode/R1: the day's issue is found in TLDR AI's feed by its publication date.
def test_the_issue_is_found_by_its_publication_date() -> None:
    feed = _fixture("tldr-ai-rss.xml")

    assert issue_url(feed, date(2026, 12, 31)) == "https://tldr.tech/ai/2026-12-31"


# episode/R2: a day the feed does not list has no issue.
def test_a_day_the_feed_does_not_list_has_no_issue_url() -> None:
    assert issue_url(_fixture("tldr-ai-rss.xml"), date(2027, 1, 1)) is None


# episode/R1: the issue's stories are TLDR's own tagged links, in order, tracking removed.
def test_the_issue_lists_its_stories_in_order_without_sponsors() -> None:
    stories = issue_stories(_fixture("tldr-ai-2026-12-31.html"))

    assert [s.url for s in stories] == [
        "https://x.com/somelab/status/1234567890",
        "https://news.example.org/2026/12/31/open-weights-model",
        "https://lab.example.com/blog/agents-benchmark",
    ]
    assert stories[1].headline == "An open-weights model arrives (4 minute read)"


# episode/R1: only tracking parameters are removed from a story's URL.
def test_a_story_url_keeps_its_parameters_that_are_not_tracking() -> None:
    page = '<a href="https://a.example/x?id=7&utm_source=tldrai&utm_medium=email">A story</a>'

    assert [s.url for s in issue_stories(page)] == ["https://a.example/x?id=7"]


# episode/R3: the original's text is its article's paragraphs, never the page's navigation.
def test_the_original_text_is_the_article_body() -> None:
    text = article_text(_fixture("original-open-weights-model.html"))

    assert text.startswith("A research group released the weights")
    assert "forty thousand hours" in text


# episode/R3: a paragraph outside the `<article>` is left out when the page has one.
def test_paragraphs_outside_the_article_are_left_out() -> None:
    page = "<body><p>Subscribe now.</p><article><p>The story.</p></article><p>Footer.</p></body>"

    assert article_text(page) == "The story."


# episode/R3: an original with no `<article>` still gives its paragraphs.
def test_an_original_with_no_article_gives_the_page_paragraphs() -> None:
    page = "<html><body><p>First  paragraph.</p><div><p>Second one.</p></div></body></html>"

    assert article_text(page) == "First paragraph.\n\nSecond one."


class _Pages:
    def __init__(self, pages: dict[str, str]) -> None:
        self.pages = pages
        self.read: list[str] = []

    def fetch(self, url: str) -> str:
        self.read.append(url)
        if url not in self.pages:
            raise OSError(f"no page at {url}")
        return self.pages[url]


# episode/R2: a day with no issue stops intake, naming the day, before any issue page is read.
def test_a_day_with_no_issue_is_no_story() -> None:
    pages = _Pages({TLDR_AI_FEED: _fixture("tldr-ai-rss.xml")})

    with pytest.raises(NoStory, match="no issue for 2027-01-01"):
        take_story(date(2027, 1, 1), pages, frozenset({"example.org"}))
    assert pages.read == [TLDR_AI_FEED]


# episode/R2: an original with no readable text is skipped like an unreadable one.
def test_an_original_with_no_text_is_skipped(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO)
    issue = '<a href="https://a.example.org/x?utm_source=tldrai">A story</a>'
    pages = _Pages(
        {
            TLDR_AI_FEED: _fixture("tldr-ai-rss.xml"),
            "https://tldr.tech/ai/2026-12-31": issue,
            "https://a.example.org/x": "<html><body></body></html>",
        }
    )

    with pytest.raises(NoStory, match="no usable original"):
        take_story(date(2026, 12, 31), pages, frozenset({"example.org"}))
    assert "https://a.example.org/x: the original holds no readable text" in caplog.text
