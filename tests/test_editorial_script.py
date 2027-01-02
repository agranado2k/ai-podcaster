"""Unit tests on the script model: the writer's reply validated and framed (PRD-01 R4-R6)."""
import json
from datetime import date

import pytest

from podcaster.editorial.script import (
    SPOKEN_AI_NOTICE,
    Script,
    ScriptRefused,
    intro,
    read_script,
    script_from_reply,
)

DAY = date(2027, 1, 4)
ISSUE = "https://tldr.tech/ai/2027-01-04"
ORIGINAL = "https://lab.example.com/blog/launch"


def _reply(*sentences: dict[str, str]) -> str:
    return json.dumps({"sentences": list(sentences)})


def _script(reply: str) -> Script:
    return script_from_reply(reply, day=DAY, issue_url=ISSUE, source_url=ORIGINAL)


# episode/R5: the script opens with the spoken AI notice, then an intro naming the day covered.
def test_the_notice_comes_first_and_the_intro_second() -> None:
    script = _script(_reply({"text": "A lab launched a model.", "source": ORIGINAL}))

    assert [s.text for s in script.sentences[:2]] == [SPOKEN_AI_NOTICE, intro(DAY)]
    assert "4 January 2027" in script.sentences[1].text


# episode/R5: the script records the day it covers.
def test_the_script_records_the_day_it_covers() -> None:
    script = _script(_reply({"text": "A lab launched a model.", "source": ORIGINAL}))

    assert script.day == DAY


# episode/R5: the notice is fixed text; the writer cannot word it or move it.
def test_a_reply_that_writes_its_own_opening_still_opens_with_the_notice() -> None:
    script = _script(_reply({"text": "Welcome to the show.", "source": ORIGINAL}))

    assert script.sentences[0].text == SPOKEN_AI_NOTICE
    assert script.sentences[2].text == "Welcome to the show."


# episode/R4: every sentence of the script names a source URL.
def test_every_sentence_carries_a_source() -> None:
    script = _script(
        _reply(
            {"text": "A lab launched a model.", "source": ORIGINAL},
            {"text": "It is open weights.", "source": ORIGINAL},
        )
    )

    assert [s.source for s in script.sentences] == [ISSUE, ISSUE, ORIGINAL, ORIGINAL]


# episode/R4: a story sentence rests on the original the writer was given, and on no other URL.
def test_a_sentence_citing_another_url_is_refused() -> None:
    reply = _reply({"text": "A lab launched a model.", "source": "https://elsewhere.example/x"})

    with pytest.raises(ScriptRefused, match="sentence 1 names the source"):
        _script(reply)


# episode/R6: a reply outside the script's shape is refused, with its reason.
@pytest.mark.parametrize(
    ("reply", "reason"),
    [
        ("Sorry, I cannot.", "not JSON"),
        (json.dumps({"sentences": [{"text": "No source."}]}), "source is missing"),
        (json.dumps({"sentences": []}), "no sentence"),
        (json.dumps({"sentences": [{"text": " ", "source": ORIGINAL}]}), "sentence 1 is empty"),
        (json.dumps({"lines": []}), "sentences is missing"),
        (
            json.dumps({"sentences": [{"text": "x", "source": ORIGINAL, "tone": "calm"}]}),
            r"sentences\.0\.tone",
        ),
    ],
)
def test_a_reply_outside_the_shape_is_refused_with_its_reason(reply: str, reason: str) -> None:
    with pytest.raises(ScriptRefused, match=reason):
        _script(reply)


# ADR-0001: every episode-folder file carries its model's version.
def test_the_script_carries_its_version() -> None:
    script = _script(_reply({"text": "A lab launched a model.", "source": ORIGINAL}))

    assert script.version == 1
    assert json.loads(script.model_dump_json())["version"] == 1


# The day is a date in the model and the same ISO string on disk, and reads back unchanged.
def test_the_script_round_trips_through_its_file() -> None:
    script = _script(_reply({"text": "A lab launched a model.", "source": ORIGINAL}))
    text = script.model_dump_json()

    assert json.loads(text)["day"] == "2027-01-04"
    assert read_script(text) == script
