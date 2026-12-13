"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import flakeline


def test_version_is_set() -> None:
    assert flakeline.__version__
