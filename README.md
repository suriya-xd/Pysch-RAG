# Pysch-RAG

**A retrieval-augmented question-answering system over psychology research papers, explaining what the research actually says in plain language.**

> **Status: early, ingestion stage.** The PDF → structured-paper parser and its regression harness are built. Chunking, embeddings, retrieval and generation come next, following the design below.

Students and curious adults ask questions like *"What does research say about memory and ADHD?"*. Pysch-RAG retrieves the relevant sections from real papers and answers in layman's terms, citing the papers it used.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![GROBID](https://img.shields.io/badge/GROBID-TEI_XML-555)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)

## Pipeline

```
PDF ─► GROBID (TEI XML) ─► parse_tei ─► sections ─► chunks ─► embed ─► Qdrant
                                          │                              │
                             abstract → population tags (controlled vocabulary)
                                                                         ▼
           question ─► query → tags (LLM) ─► tag filter + vector search ─► neighbour expansion ─► LLM answer with citations
```

| Stage | Choice | Status |
|---|---|---|
| Parsing | **GROBID** (built for scholarly PDFs: two-column layouts, headings, front matter) → TEI XML | ✅ built |
| Parser quality | Regression suite: saved TEI fixtures vs hand-verified golden files | ✅ harness built, goldens being verified |
| Chunking | Section-first, long sections split at about 500 words. Stable chunk IDs, prev/next neighbour links, abstract stored as its own chunk type | designed |
| Metadata | An LLM reads each abstract and tags the studied population from a **canonical tag dictionary**. Tags outside the dictionary are held for review | designed |
| Vector store | Qdrant, with metadata filtering and fetch-by-ID for neighbours | designed |
| Generation | Gemini, answering only from retrieved context, with citations | designed |

References are excluded by construction: GROBID puts the bibliography in `<back>`, and only `<body>` is read.

## Project layout

```
src/psych_rag/ingest/
  grobid.py              thin client for the GROBID service
  tei.py                 TEI XML → ParsedPaper(title, authors, year, abstract, sections)
scripts/make_fixtures.py run Docs/*.pdf through GROBID, save TEI fixtures, draft golden files
tests/
  fixtures/tei/          saved GROBID output (tests never need a live GROBID)
  golden/                hand-verified expected parses ("verified": true to activate)
  test_parser_regression.py
```

## Run it

Needs Python 3.14+, [uv](https://docs.astral.sh/uv/) and Docker.

```sh
docker compose up -d grobid               # GROBID on :8070
uv sync
uv run python scripts/make_fixtures.py    # put PDFs in Docs/ first
uv run pytest
```

Golden files are skipped until they are marked `"verified": true`, so freshly dumped drafts can't make the suite pass on their own.
