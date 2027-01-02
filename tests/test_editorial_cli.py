"""`podcaster editorial script`: the script stage as a command (PRD-01 R1, R4)."""
import json
from pathlib import Path

import pytest

from podcaster.__main__ import main
from podcaster.editorial.cli import print_script
from podcaster.editorial.script import ScriptRefused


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
    script = {"version": 1, "day": "2027-01-04", "sentences": sentences}
    path.write_text(json.dumps(script), encoding="utf-8")

    print_script(path)

    assert capsys.readouterr().out == "One.\n    https://a.example/1\n"


# The printed file is read through the script's model, so a file outside its shape is refused.
def test_a_file_outside_the_script_shape_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "script.json"
    sentences = [{"text": "One.", "source": "https://a.example/1"}]
    path.write_text(json.dumps({"day": "2027-01-04", "sentences": sentences}), encoding="utf-8")

    with pytest.raises(ScriptRefused, match="version"):
        print_script(path)


def _stub_stage(monkeypatch: pytest.MonkeyPatch, status: int) -> None:
    def stage(*, episode_folder: Path, **_: object) -> int:
        if status == 0:
            sentences = [{"text": "One.", "source": "https://a.example/1"}]
            script = {"version": 1, "day": "2027-01-04", "sentences": sentences}
            (episode_folder / "script.json").write_text(json.dumps(script), encoding="utf-8")
        return status

    monkeypatch.setattr("podcaster.editorial.script_stage", stage)
    monkeypatch.setattr("podcaster.editorial.writer.AnthropicWriter", lambda: object())
    monkeypatch.setattr("podcaster.editorial.fetcher.HttpFetcher", lambda: object())


# episode/R4: a run that wrote the script prints it, each sentence over its source.
def test_a_run_that_wrote_the_script_prints_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _stub_stage(monkeypatch, 0)
    folder = tmp_path / "episode"

    status = main(["editorial", "script", "--date", "2027-01-04", "--folder", str(folder)])

    assert status == 0
    assert capsys.readouterr().out == "One.\n    https://a.example/1\n"


def test_a_run_that_stopped_prints_nothing_and_returns_its_status(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _stub_stage(monkeypatch, 1)

    status = main(["editorial", "script", "--date", "2027-01-04", "--folder", str(tmp_path)])

    assert status == 1
    assert capsys.readouterr().out == ""
