"""Audio's reading of `script.json`, the file Editorial writes (ADR-0001's published language)."""
from datetime import date
from pathlib import Path

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator


class ScriptSentence(BaseModel):
    """One sentence to voice, and the source it rests on — the notice and the intro carry one too."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    text: str
    source: str | None = None


class _ScriptFile(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    day: date | None = None
    sentences: tuple[ScriptSentence, ...]

    @field_validator("sentences")
    @classmethod
    def _not_empty(cls, sentences: tuple[ScriptSentence, ...]) -> tuple[ScriptSentence, ...]:
        if not sentences:
            raise ValueError("the script has no sentences to voice")
        return sentences


class Script(BaseModel):
    """The script as Audio needs it: the day covered and the sentences, in order."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    day: date
    sentences: tuple[ScriptSentence, ...]

    def spoken_text(self) -> str:
        return " ".join(sentence.text for sentence in self.sentences)


def read_script(folder: Path) -> Script:
    """Read `script.json` from the episode folder. The day covered is the script's own `day`,
    else the folder's name, which is that day in ISO form."""
    try:
        parsed = _ScriptFile.model_validate_json((folder / "script.json").read_bytes())
    except ValidationError as error:
        raise ValueError(f"{folder / 'script.json'} is not a script: {error}") from error
    if parsed.day is not None:
        return Script(day=parsed.day, sentences=parsed.sentences)
    try:
        day = date.fromisoformat(folder.name)
    except ValueError as error:
        raise ValueError(
            f"{folder / 'script.json'} names no day, and the folder name {folder.name!r} is not one"
        ) from error
    return Script(day=day, sentences=parsed.sentences)
