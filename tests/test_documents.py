"""Checks on the published strategy document. Run in CI on every change."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = (ROOT / "STRATEGY.md").read_text(encoding="utf-8")


def test_version_line_is_present() -> None:
    assert re.search(r"Version \d+\.\d+ &middot; [A-Z][a-z]+ \d{4}", DOC)


def test_relative_links_resolve() -> None:
    """Every link to a file in this repo, including versions/, must point at a file that exists."""
    for target in re.findall(r"\]\((\./[^)#]+)\)", DOC + (ROOT / "README.md").read_text(encoding="utf-8")):
        assert (ROOT / target).exists(), target


def test_earlier_versions_are_preserved() -> None:
    assert list((ROOT / "versions").glob("STRATEGY-v*.md"))


def test_no_draft_markers_left() -> None:
    """Board-review assumption markers such as [A1] must not reach the published text."""
    assert not re.search(r"\[A\d+\]", DOC)


def test_no_dashes_used_as_pauses() -> None:
    """House style: no em or en dashes, and no spaced hyphen standing in for one."""
    assert "—" not in DOC and "–" not in DOC
    prose = [line for line in DOC.splitlines() if not line.lstrip().startswith(("|", "-", "*"))]
    assert not any(" - " in line or " -- " in line for line in prose)


def test_changes_are_listed_for_the_current_version() -> None:
    version = re.search(r"Version (\d+\.\d+)", DOC).group(1)
    assert f"## Changes in Version {version}" in DOC
