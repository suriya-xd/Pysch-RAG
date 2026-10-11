"""Parser regression suite: saved GROBID TEI fixtures vs hand-verified golden files.

A golden file is skipped until its "verified" flag is set to true, so freshly
dumped drafts can't make the suite pass trivially.
"""

import json
import re
from pathlib import Path

import pytest

from psych_rag.ingest.tei import parse_tei

HERE = Path(__file__).parent
GOLDEN_FILES = sorted((HERE / "golden").glob("*.json"))

REFERENCE_HEADING = re.compile(r"^\s*(references|bibliography|works cited)\s*$", re.I)


@pytest.fixture(params=GOLDEN_FILES, ids=lambda p: p.stem)
def case(request):
    golden = json.loads(request.param.read_text(encoding="utf-8"))
    if not golden.get("verified"):
        pytest.skip("golden file not yet hand-verified")
    tei = (HERE / "fixtures" / "tei" / f"{request.param.stem}.tei.xml").read_bytes()
    return golden, parse_tei(tei)


def test_headings_in_order(case):
    golden, paper = case
    assert [s.heading for s in paper.sections] == golden["headings"]


def test_citation_metadata(case):
    golden, paper = case
    assert paper.title == golden["title"]
    assert paper.year == golden["year"]
    assert (paper.authors[0] if paper.authors else None) == golden["first_author"]


def test_abstract_presence(case):
    golden, paper = case
    assert bool(paper.abstract) == golden["has_abstract"]


def test_no_empty_sections(case):
    _, paper = case
    empty = [s.heading for s in paper.sections if not s.text.strip()]
    assert not empty, f"empty sections: {empty}"


def test_no_references_in_body(case):
    _, paper = case
    leaked = [s.heading for s in paper.sections if s.heading and REFERENCE_HEADING.match(s.heading)]
    assert not leaked
