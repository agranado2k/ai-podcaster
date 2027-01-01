"""Smoke test: each context of ADR-0001 is a package of its own."""
import importlib

import pytest

CONTEXTS = ["editorial", "gates", "audio", "publishing", "review_record", "shell"]


@pytest.mark.parametrize("context", CONTEXTS)
def test_context_package_imports(context: str) -> None:
    module = importlib.import_module(f"podcaster.{context}")
    assert module.__doc__, f"podcaster.{context} says what it is"
