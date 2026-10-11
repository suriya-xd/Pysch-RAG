"""Run every PDF in Docs/ through GROBID, save TEI fixtures, and draft golden files.

Usage (GROBID must be running: `docker compose up -d grobid`):
    uv run python scripts/make_fixtures.py

Fixtures are always regenerated. Golden files are only written if missing, so
hand-verified golden files are never overwritten.
"""

import json
from pathlib import Path

from psych_rag.ingest.grobid import pdf_to_tei
from psych_rag.ingest.tei import parse_tei, slugify

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "Docs"
FIXTURES = ROOT / "tests" / "fixtures" / "tei"
GOLDEN = ROOT / "tests" / "golden"


def main() -> None:
    FIXTURES.mkdir(parents=True, exist_ok=True)
    GOLDEN.mkdir(parents=True, exist_ok=True)

    for pdf in sorted(DOCS.glob("*.pdf")):
        slug = slugify(pdf.name)
        tei = pdf_to_tei(pdf)
        (FIXTURES / f"{slug}.tei.xml").write_text(tei, encoding="utf-8")

        golden_path = GOLDEN / f"{slug}.json"
        if golden_path.exists():
            print(f"fixture updated, golden kept: {slug}")
            continue

        paper = parse_tei(tei)
        draft = {
            "verified": False,
            "source_pdf": pdf.name,
            "title": paper.title,
            "year": paper.year,
            "first_author": paper.authors[0] if paper.authors else None,
            "has_abstract": bool(paper.abstract),
            "headings": [s.heading for s in paper.sections],
        }
        golden_path.write_text(json.dumps(draft, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"fixture + DRAFT golden written: {slug}")


if __name__ == "__main__":
    main()
