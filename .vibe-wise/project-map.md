# Project Map

## Purpose
A RAG pipeline that refers to psychology research papers and answers users' psychology questions in layman's language.

## Requirements
- Answers grounded in psychology research papers
- Answers written in plain, layman's language
- Target users: students and curious adults
- Answer quality need not be production-grade; project is a skills/portfolio vehicle for production RAG engineering (learner-stated, 2026-10-09). What "production level" covers is still being clarified.

## Components
- main.py — hello-world placeholder
- pyproject.toml — uv project, Python >=3.14, src layout (hatchling), deps httpx + lxml, dev pytest
- docker-compose.yml — GROBID 0.9.1-crf on :8070
- src/psych_rag/ingest/grobid.py — pdf_to_tei() client
- src/psych_rag/ingest/tei.py — parse_tei() -> ParsedPaper(title, authors, year, abstract, sections); slugify() for paper ids
- scripts/make_fixtures.py — PDFs -> tests/fixtures/tei/*.tei.xml + draft tests/golden/*.json (never overwrites golden)
- tests/test_parser_regression.py — golden vs fixture checks; skips unverified golden files
- Docs/ — 5 psychology/neuroscience paper PDFs (likely sample corpus)
- python_rag_tech_stack.md — a stack document (Gemini, PyMuPDF, Qdrant, LlamaIndex, FastAPI, Streamlit/Chainlit, Docker, Cloud Run). Status: proposed, not confirmed as the learner's choice.

## Main Flow
Ingestion (confirmed design, not implemented):
1. PDF in Docs/ -> GROBID -> TEI XML; chunk directly from TEI section structure (decided 2026-10-10, replaces PDF->Markdown)
2. Drop References section
3. Chunk by section; split sections > ~500 words into ~500-word pieces (no overlap)
4. Abstract stored as its own chunk (chunk_type=abstract); others chunk_type=body
5. LLM extracts population tags from abstract -> normalised to canonical tag dictionary; unknown tags go to a review list and are withheld from chunks until approved
6. Paper tags attached to every chunk
7. Chunk metadata: stable ID (paper+section+position), prev_id/next_id, paper_id, title, authors, year, source file, section, chunk_type, tags
8. Embed chunks -> vector DB

Retrieval (proposed, partially decided): LLM maps query -> canonical tags; tag filter skipped if no tags; hard vs soft filter undecided; embedding similarity search; neighbour links available for context expansion; LLM generates plain-language answer.

## Data and Trust Boundaries
Unknown.

## Build and Deployment
uv project (uv.lock, .python-version present). Verified: `uv run pytest`. Fixtures: `docker compose up -d grobid` then `uv run python scripts/make_fixtures.py` (not yet run).

## Unknowns
Stack: parser = GROBID, vector DB = Qdrant, embeddings = Google AI Studio free-tier model (chosen, not yet implemented); LLM undecided., hard vs soft tag filter, interfaces, evaluation, deployment.
