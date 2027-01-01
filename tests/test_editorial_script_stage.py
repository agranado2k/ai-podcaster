"""Acceptance tests for T-03: Editorial's stage, from one TLDR AI story to a validated script.

The stage is called through its public seam,
``podcaster.editorial.script_stage(day=, episode_folder=, fetcher=, writer=, allowlist=)``,
which returns the stage's exit status (0 when it wrote ``script.json``, non-zero when it stopped)
and logs its reasons. The outside world sits behind two ports, both faked here: the fetcher
(``fetch(url) -> str``, raising ``OSError`` for a page that cannot be read) and the writer
(``write(...) -> str``, the writer's raw reply). TLDR's feed, its issue pages and the originals
are hand-written fixtures under ``tests/fixtures/editorial/``. No test touches the network or a key.
"""
import json
import logging
from datetime import date
from email.message import Message
from pathlib import Path
from typing import Any
from urllib.error import HTTPError

import pytest

FIXTURES = Path(__file__).parent / "fixtures" / "editorial"

SPOKEN_AI_NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)

DAY = date(2026, 12, 31)
DAY_WITH_NO_USABLE_ORIGINAL = date(2026, 12, 30)
DAY_WITH_NO_ISSUE = date(2027, 1, 1)

STORY_URL = "https://news.example.org/2026/12/31/open-weights-model"
LATER_STORY_URL = "https://lab.example.com/blog/agents-benchmark"
OFF_ALLOWLIST_URL = "https://x.com/somelab/status/1234567890"
PAYWALLED_URL = "https://press.example.org/2026/12/30/chip-deal"
OFF_ALLOWLIST_THREAD_URL = "https://threadreaderapp.com/thread/999888777"

ORIGINAL_FACT = "The model was trained on forty thousand hours of recorded seminar audio."
LATER_STORY_FACT = "The benchmark asks each agent to book a train across three countries."
OFF_ALLOWLIST_FACT = "The teaser shows a spinning cube and the word soon."
TLDR_SUMMARY = "The release is said to rival frontier systems at a fraction of the cost."

PAGES = {
    "https://tldr.tech/api/rss/ai": "tldr-ai-rss.xml",
    "https://tldr.tech/ai/2026-12-31": "tldr-ai-2026-12-31.html",
    "https://tldr.tech/ai/2026-12-30": "tldr-ai-2026-12-30.html",
    STORY_URL: "original-open-weights-model.html",
    LATER_STORY_URL: "original-agents-benchmark.html",
    OFF_ALLOWLIST_URL: "original-lab-teaser.html",
    OFF_ALLOWLIST_THREAD_URL: "original-training-thread.html",
}

STORY_SENTENCES = [
    "A research group has released the weights of a new language model.",
    "It was trained on forty thousand hours of recorded seminar audio.",
    "Its authors say it runs on a single workstation with two graphics cards.",
]


def _reply(sentences: list[dict[str, str]]) -> str:
    return json.dumps({"sentences": sentences})


VALID_REPLY = _reply([{"text": text, "source": STORY_URL} for text in STORY_SENTENCES])


class RecordedFetcher:
    """Serves the recorded pages by URL, ignoring the query string; a paywalled page fails."""

    def fetch(self, url: str) -> str:
        bare = url.split("?", 1)[0].split("#", 1)[0].rstrip("/")
        if bare == PAYWALLED_URL:
            raise HTTPError(url, 402, "Payment Required", Message(), None)
        name = PAGES.get(bare)
        if name is None:
            raise HTTPError(url, 404, "Not Found", Message(), None)
        return (FIXTURES / name).read_text(encoding="utf-8")


class FakeWriter:
    """Returns a fixed reply and records everything it was handed."""

    def __init__(self, reply: str = VALID_REPLY) -> None:
        self.reply = reply
        self.calls: list[str] = []

    def write(self, *args: Any, **kwargs: Any) -> str:
        self.calls.append(" ".join(f"{value!s} {value!r}" for value in [*args, *kwargs.values()]))
        return self.reply

    def handed(self) -> str:
        return "\n".join(self.calls)


def _allowlist(tmp_path: Path) -> Path:
    path = tmp_path / "allowlist.txt"
    path.write_text((FIXTURES / "allowlist.txt").read_text(encoding="utf-8"), encoding="utf-8")
    return path


def _run(tmp_path: Path, day: date, writer: FakeWriter) -> tuple[int, Path]:
    from podcaster.editorial import script_stage  # the seam under test

    folder = tmp_path / "episode"
    folder.mkdir()
    status = script_stage(
        day=day,
        episode_folder=folder,
        fetcher=RecordedFetcher(),
        writer=writer,
        allowlist=_allowlist(tmp_path),
    )
    return status, folder


def _script_sentences(folder: Path) -> list[dict[str, Any]]:
    script = json.loads((folder / "script.json").read_text(encoding="utf-8"))
    return script["sentences"]


def _names_day(text: str, day: date) -> bool:
    forms = {
        f"{day.day} {day:%B %Y}",
        f"{day:%B} {day.day}, {day.year}",
        f"{day:%B} {day.day}st, {day.year}",
        day.isoformat(),
    }
    return any(form in text for form in forms)


# --- R1: the day's issue, its first story whose original's site is on the allowlist ----------


def test_intake_takes_the_first_story_whose_original_is_on_the_allowlist(tmp_path: Path) -> None:
    writer = FakeWriter()
    status, folder = _run(tmp_path, DAY, writer)

    assert status == 0
    assert (folder / "script.json").is_file()
    handed = writer.handed()
    assert ORIGINAL_FACT in handed
    assert OFF_ALLOWLIST_FACT not in handed
    assert LATER_STORY_FACT not in handed


# --- R2: no issue, or no usable original, stops with each story skipped and its reason -------


def test_a_day_with_no_issue_stops_without_a_script(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    writer = FakeWriter()
    status, folder = _run(tmp_path, DAY_WITH_NO_ISSUE, writer)

    assert status != 0
    assert not (folder / "script.json").exists()
    assert writer.calls == []
    assert _names_day(caplog.text, DAY_WITH_NO_ISSUE)


def test_an_issue_with_no_usable_original_stops_and_logs_each_story_skipped(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    writer = FakeWriter()
    status, folder = _run(tmp_path, DAY_WITH_NO_USABLE_ORIGINAL, writer)

    assert status != 0
    assert not (folder / "script.json").exists()
    assert writer.calls == []
    assert OFF_ALLOWLIST_THREAD_URL in caplog.text
    assert PAYWALLED_URL in caplog.text


# --- R3: the writer is given the original's text, never TLDR's summary -------------------------


def test_the_writer_is_given_the_original_text_and_never_the_tldr_summary(tmp_path: Path) -> None:
    writer = FakeWriter()
    _run(tmp_path, DAY, writer)

    handed = writer.handed()
    assert ORIGINAL_FACT in handed
    assert TLDR_SUMMARY not in handed


# --- R4: every sentence of the story names the URL of the original it rests on ----------------


def test_every_story_sentence_in_the_script_names_its_source(tmp_path: Path) -> None:
    status, folder = _run(tmp_path, DAY, FakeWriter())

    assert status == 0
    story = _script_sentences(folder)[2:]
    assert [(s["text"], s["source"]) for s in story] == [(t, STORY_URL) for t in STORY_SENTENCES]


# --- R5: the script opens with the spoken AI notice, then an intro naming the day ------------


def test_the_script_opens_with_the_spoken_ai_notice(tmp_path: Path) -> None:
    _, folder = _run(tmp_path, DAY, FakeWriter())

    assert _script_sentences(folder)[0]["text"] == SPOKEN_AI_NOTICE


def test_the_intro_after_the_notice_names_the_day_covered(tmp_path: Path) -> None:
    _, folder = _run(tmp_path, DAY, FakeWriter())

    intro = _script_sentences(folder)[1]["text"]
    assert _names_day(intro, DAY), intro


# --- R6: a reply outside the script's shape stops the run before voicing, with its reason ----


def test_a_reply_with_a_sentence_missing_its_source_stops_without_a_script(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    reply = _reply(
        [
            {"text": STORY_SENTENCES[0], "source": STORY_URL},
            {"text": STORY_SENTENCES[1]},
        ]
    )
    status, folder = _run(tmp_path, DAY, FakeWriter(reply))

    assert status != 0
    assert not (folder / "script.json").exists()
    assert "source" in caplog.text


def test_a_reply_that_is_not_a_script_stops_without_a_script(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    status, folder = _run(tmp_path, DAY, FakeWriter("Sorry, I cannot write that script today."))

    assert status != 0
    assert not (folder / "script.json").exists()
    assert any(record.levelno >= logging.WARNING for record in caplog.records)
