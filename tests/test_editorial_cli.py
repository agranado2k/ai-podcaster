"""`podcaster editorial script`: the script stage as a command (PRD-01 R1, R4)."""
import json
from pathlib import Path

import pytest

from podcaster.__main__ import main
from podcaster.editorial.cli import print_script


def test_the_editorial_group_offers_the_script_stage(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_:
        main(["editorial", "--help"])

    assert exit_.value.code == 0
    assert "script" in capsys.readouterr().out


def test_without_a_key_the_stage_stops_before_reading_anything(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    class _NoFetch:
        def fetch(self, url: str) -> str:
            pytest.fail(f"fetched {url} before the key check")

    monkeypatch.setattr("podcaster.editorial.fetcher.HttpFetcher", _NoFetch)

    status = main(["editorial", "script", "--date", "2027-01-04", "--folder", str(tmp_path)])

    assert status == 2
    assert "ANTHROPIC_API_KEY" in capsys.readouterr().err
    assert not (tmp_path / "script.json").exists()


# episode/R4: the demo prints each sentence with the source it rests on.
def test_the_script_is_printed_with_each_sentence_and_its_source(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "script.json"
    sentences = [{"text": "One.", "source": "https://a.example/1"}]
    path.write_text(json.dumps({"day": "2027-01-04", "sentences": sentences}), encoding="utf-8")

    print_script(path)

    assert capsys.readouterr().out == "One.\n    https://a.example/1\n"
