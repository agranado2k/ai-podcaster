"""The writer port's prompt and its Anthropic adapter, against a fake client (PRD-01 R6)."""
from types import SimpleNamespace
from typing import Any

import pytest

from podcaster.editorial.writer import INSTRUCTIONS, AnthropicWriter, WriterFailed, prompt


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
    def __init__(self, stop_reason: str, content: list[SimpleNamespace]) -> None:
        self._stop_reason = stop_reason
        self._content = content
        self.sent: dict[str, Any] = {}

    def create(self, **request: Any) -> SimpleNamespace:
        self.sent = request
        return SimpleNamespace(stop_reason=self._stop_reason, content=self._content)


def _text(text: str) -> SimpleNamespace:
    return SimpleNamespace(type="text", text=text)


def _fake_client(
    stop_reason: str, content: list[SimpleNamespace] | None = None
) -> SimpleNamespace:
    messages = _FakeMessages(stop_reason, content or [_text('{"sentences": []}')])
    return SimpleNamespace(beta=SimpleNamespace(messages=messages))


def _write(writer: AnthropicWriter) -> str:
    return writer.write(headline="H", source_url="https://a.example/", original_text="T")


def test_a_finished_reply_is_returned_as_its_text() -> None:
    writer = AnthropicWriter(client=_fake_client("end_turn"))

    assert _write(writer) == '{"sentences": []}'


def test_a_reply_that_did_not_finish_is_a_writer_failure() -> None:
    writer = AnthropicWriter(client=_fake_client("max_tokens"))

    with pytest.raises(WriterFailed, match="max_tokens"):
        _write(writer)


# episode/R3: the writer is sent the instructions as its system prompt and the story's prompt.
def test_the_writer_sends_the_instructions_and_the_story_prompt() -> None:
    client = _fake_client("end_turn")
    _write(AnthropicWriter(client=client))

    sent = client.beta.messages.sent
    assert sent["system"] == INSTRUCTIONS
    assert sent["messages"] == [
        {
            "role": "user",
            "content": prompt(headline="H", source_url="https://a.example/", original_text="T"),
        }
    ]


def test_only_the_text_blocks_of_a_reply_are_returned_joined() -> None:
    thinking = SimpleNamespace(type="thinking", thinking="pondering")
    client = _fake_client("end_turn", [thinking, _text("a"), _text("b")])

    assert _write(AnthropicWriter(client=client)) == "ab"
