"""Flakeline

A CLI that parses JUnit, pytest and Playwright XML across repeated CI runs, ranks flaky
tests by failure correlation and emits a quarantine list. For CI owners currently
relying on commercial CI analytics or manual spreadsheet tracking.
"""

__version__ = "0.1.0"
