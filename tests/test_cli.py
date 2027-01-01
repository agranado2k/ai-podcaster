"""The `podcaster` command is the one entry point every stage is run through (ADR-0001)."""
import subprocess
import sys


def test_podcaster_help_lists_the_six_contexts() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "podcaster", "--help"], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    for context in ("editorial", "gates", "audio", "publishing", "review-record", "shell"):
        assert context in result.stdout
