"""The script stage's logged stops, each with its reason (PRD-01 R6), against fakes."""
import logging
from datetime import date
from pathlib import Path

import pytest

from podcaster.editorial import script_stage
from podcaster.editorial.writer import WriterFailed

FIXTURES = Path(__file__).parent / "fixtures" / "editorial"
DAY = date(2026, 12, 31)
PAGES = {
    "https://tldr.tech/api/rss/ai": "tldr-ai-rss.xml",
    "https://tldr.tech/ai/2026-12-31": "tldr-ai-2026-12-31.html",
    "https://news.example.org/2026/12/31/open-weights-model": "original-open-weights-model.html",
}


class _Recorded:
    def fetch(self, url: str) -> str:
        if url not in PAGES:
            raise OSError(f"no recorded page at {url}")
        return (FIXTURES / PAGES[url]).read_text(encoding="utf-8")


class _Replying:
    def __init__(self, reply: str) -> None:
        self._reply = reply

    def write(self, *, headline: str, source_url: str, original_text: str) -> str:
        return self._reply


class _Failing:
    def write(self, *, headline: str, source_url: str, original_text: str) -> str:
        raise WriterFailed("the writer stopped with 'max_tokens'")


def _stage(tmp_path: Path, writer: _Replying | _Failing) -> int:
    return script_stage(
        day=DAY,
        episode_folder=tmp_path,
        fetcher=_Recorded(),
        writer=writer,
        allowlist=FIXTURES / "allowlist.txt",
    )


def _warnings(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]


def test_a_writer_failure_stops_the_stage_with_its_reason(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    status = _stage(tmp_path, _Failing())

    assert status == 1
    assert not (tmp_path / "script.json").exists()
    assert any("max_tokens" in message for message in _warnings(caplog))


def test_a_refused_reply_stops_the_stage_with_its_reason(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    status = _stage(tmp_path, _Replying("not json"))

    assert status == 1
    assert not (tmp_path / "script.json").exists()
    assert any("it is not JSON" in message for message in _warnings(caplog))
