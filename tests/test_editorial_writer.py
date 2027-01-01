"""The writer port's prompt and its Anthropic adapter, against a fake client (PRD-01 R6)."""
from types import SimpleNamespace
from typing import Any

import pytest

from podcaster.editorial.writer import AnthropicWriter, WriterFailed, prompt


def test_the_prompt_holds_the_headline_the_source_url_and_the_original() -> None:
    text = prompt(
        headline="A lab ships a model",
        source_url="https://a.example/story",
        original_text="The model has nine billion parameters.",
    )

    assert "A lab ships a model" in text
    assert "https://a.example/story" in text
    assert "<original>\nThe model has nine billion parameters.\n</original>" in text


class _FakeMessages:
    def __init__(self, stop_reason: str) -> None:
        self._stop_reason = stop_reason

    def create(self, **_: Any) -> SimpleNamespace:
        return SimpleNamespace(
            stop_reason=self._stop_reason,
            content=[SimpleNamespace(type="text", text='{"sentences": []}')],
        )


def _fake_client(stop_reason: str) -> SimpleNamespace:
    return SimpleNamespace(beta=SimpleNamespace(messages=_FakeMessages(stop_reason)))


def _write(writer: AnthropicWriter) -> str:
    return writer.write(headline="H", source_url="https://a.example/", original_text="T")


def test_a_finished_reply_is_returned_as_its_text() -> None:
    writer = AnthropicWriter(client=_fake_client("end_turn"))

    assert _write(writer) == '{"sentences": []}'


def test_a_reply_that_did_not_finish_is_a_writer_failure() -> None:
    writer = AnthropicWriter(client=_fake_client("max_tokens"))

    with pytest.raises(WriterFailed, match="max_tokens"):
        _write(writer)
