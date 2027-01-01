"""The script: the episode's words, one source per sentence, opening with the spoken AI notice.

Pure: the writer's reply goes in as text, a `Script` or a `ScriptRefused` comes out.
"""
from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError

SPOKEN_AI_NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)


class Sentence(BaseModel):
    """One sentence of the script and the URL of the source it rests on."""

    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    text: str
    source: str


class Script(BaseModel):
    """`script.json`: the day covered and its sentences, the notice first and the intro second."""

    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    version: Literal[1]
    day: date
    sentences: tuple[Sentence, ...]


class _Reply(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    sentences: tuple[Sentence, ...]


class ScriptRefused(ValueError):
    """The writer's reply is not a script in the expected shape; the reason says why."""


def intro(day: date) -> str:
    """The one-line intro naming the day the episode covers."""
    return f"Here is the AI news for {day:%A}, {day.day} {day:%B %Y}."


def script_from_reply(reply: str, *, day: date, issue_url: str, source_url: str) -> Script:
    """Validate the writer's reply and frame it: the notice, the intro, then the story.

    The notice and the intro rest on the TLDR AI issue the story was taken from; every story
    sentence must name `source_url`, the original the writer was given.
    """
    try:
        story = _Reply.model_validate_json(reply).sentences
    except ValidationError as error:
        raise ScriptRefused(f"the reply is not a script: {_first_problem(error)}") from error
    if not story:
        raise ScriptRefused("the reply holds no sentence")
    for number, sentence in enumerate(story, start=1):
        if not sentence.text.strip():
            raise ScriptRefused(f"sentence {number} is empty")
        if sentence.source != source_url:
            raise ScriptRefused(
                f"sentence {number} names the source {sentence.source!r}, not the original"
            )
    frame = (
        Sentence(text=SPOKEN_AI_NOTICE, source=issue_url),
        Sentence(text=intro(day), source=issue_url),
    )
    return Script(version=1, day=day, sentences=frame + story)


def read_script(text: str) -> Script:
    """A `script.json` read back through its model; a file outside the shape is refused."""
    try:
        return Script.model_validate_json(text)
    except ValidationError as error:
        raise ScriptRefused(f"the file is not a script: {_first_problem(error)}") from error


def _first_problem(error: ValidationError) -> str:
    problem = error.errors()[0]
    if problem["type"] == "json_invalid":
        return "it is not JSON"
    where = ".".join(str(part) for part in problem["loc"]) or "the reply"
    if problem["type"] == "missing":
        return f"{where} is missing"
    return f"{where}: {problem['msg']}"
