"""Checks on the template documents. These PASS on a fresh copy.

Concept: a placeholder is text in [SQUARE BRACKETS AND CAPITALS] that
you replace once the capstone brief is known. These tests answer two
questions, like a control-totals check at the end of an AS400 batch job:

1. Is every template file still there?
2. Is each file you have NOT yet marked as finished still showing at
   least one placeholder? (A file with no placeholders left but not
   marked finished is a sign of a half-done edit or a forgotten tick.)

When you finish a file, move its path into FINISHED below. From then on
the test checks the opposite: a finished file must contain NO
placeholders, so a half-filled template is caught either way.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

TEMPLATE_FILES = [
    "docs/00_brief.md",
    "docs/01_architecture.md",
    "docs/02_evaluation_plan.md",
    "docs/03_risk_register.md",
    "docs/04_cost_model.md",
    "docs/05_responsible_ai.md",
    "docs/06_demo_script.md",
    "docs/07_report_outline.md",
    "docs/evidence_log.md",
    "docs/adr/template.md",
    "docs/adr/0001-record-architecture-decisions.md",
]

# Add a path here once you have filled that file in completely.
FINISHED: set[str] = set()

# Capital letter first, then capitals, digits, spaces and simple
# punctuation, in square brackets. "(?!\()" skips Markdown links such as
# [ADR](docs/adr/), and lowercase text such as "- [ ]" or "[x]" never matches.
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z0-9 _/,.'&-]*\](?!\()")


def placeholders_in(path: str) -> list[str]:
    return PLACEHOLDER.findall((ROOT / path).read_text(encoding="utf-8"))


def test_finished_only_lists_known_files():
    assert FINISHED <= set(TEMPLATE_FILES), FINISHED - set(TEMPLATE_FILES)


@pytest.mark.parametrize("path", TEMPLATE_FILES)
def test_template_file_exists(path):
    assert (ROOT / path).is_file(), f"missing template file: {path}"


@pytest.mark.parametrize("path", sorted(set(TEMPLATE_FILES) - FINISHED))
def test_unfinished_file_still_has_a_placeholder(path):
    assert placeholders_in(path), (
        f"{path} has no [PLACEHOLDERS] left. If you have finished it, "
        "add it to FINISHED in tests/test_template_files.py."
    )


@pytest.mark.parametrize("path", sorted(FINISHED))
def test_finished_file_has_no_placeholder(path):
    found = placeholders_in(path)
    assert not found, f"{path} is marked finished but still has {found}"


def test_placeholder_pattern_examples():
    # A small self-check of the pattern itself.
    assert PLACEHOLDER.findall("Problem: [PROBLEM STATEMENT]") == ["[PROBLEM STATEMENT]"]
    assert PLACEHOLDER.findall("- [ ] task and [x] done") == []
    assert PLACEHOLDER.findall("see [ADR](docs/adr/)") == []
