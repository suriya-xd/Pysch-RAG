# Learning Progress

## 2026-10-09 — Requirements
- Learner stated: users are students and curious adults; answers in layman's language so anyone can understand the papers.
- Learner stated: answer quality doesn't need to be production quality; the goal is practising production-level RAG engineering for AI Engineer job applications.
- Update (same day): learner now wants a "really good quality" complete RAG pipeline that would get them hired, which revises the earlier "quality doesn't matter" statement.
- Learner's proposed pipeline (proposed, not confirmed): PDF → Markdown parse → chunk by paper section → exclude abstracts from chunk store; use abstract to tag papers by studied population (ADHD, bipolar, etc.) → embed chunks → vector DB → query embed → cosine top-k → LLM generates answer from retrieved context.
- Explained: retrieval (embedding model + vector search) is separate from generation (LLM); the LLM doesn't do the retrieving.
- Challenged (awaiting reasoning): excluding abstracts vs broad layman questions; how population tags are extracted and used at query time; oversized/undersized sections and the references section.
- Learner reasoning: abstract is not chunked; it's used to add metadata tags to every chunk of the paper; an LLM function reads the abstract and generates tags; retrieval uses both vector similarity and tags.
- Learner reasoning: chunking is two-level: by section first, then split long sections at ~500 words; wants to link related chunks (split parts, and tiny sections to their paper) and asked about the concepts.
- Explained: chunk overlap, neighbour links (prev/next ids), parent-child (small-to-big) retrieval, contextual chunk headers.
- Challenged (awaiting reasoning): abstract text is still missing from retrieval for broad questions; free-form LLM tags won't match consistently (controlled vocabulary?); how query-time tags are derived; References section unanswered.

## 2026-10-10 — Retrieval design discussion
- Learner reasoning: abstract excluded because it compresses the paper; flow = tag-filter papers → embedding search over body chunks. Wanted to debate this.
- Explained: trade-offs of including vs excluding abstract; option of abstract as its own chunk type; hierarchical (paper-then-chunk) retrieval; deciding empirically via evals.
- Learner decisions (proposed, not confirmed): canonical tag dictionary for consistency; tag filter skipped when query maps to no tags, described as a "soft filter"; neighbour links (prev/next) for chunk linking.
- Challenged (awaiting reasoning): meaning of "soft" (exclude vs boost); what maps queries to tags; LLM tag not in dictionary; link between tags and neighbour-link choice unclear; References section still unanswered.
- Learner decisions: abstract stored as a chunk with chunk_type=abstract; out-of-dictionary LLM tags flagged for review; query→tag mapping via LLM call; neighbour links chosen because the metadata schema already exists, so prev/next fields add no new architecture; References section skipped.
- CONFIRMED (2026-10-10): ingestion design incl. three proposed additions accepted by learner (citation metadata, stable chunk IDs, flagged tags withheld until approved). No code authorized yet.
- Next: choose ingestion tools (parser, embedding model, vector DB). Still open for retrieval design: hard vs soft (boost) tag filter.
- Learner reasoning on tools: parser must detect 2-column vs 1-column layouts and map headings/formatting; unsure how to verify parse beyond manual checks. Embedding: chose Google AI Studio free-tier hosted embedding model (proposed). Vector DB: didn't know how to evaluate (taught).
- Explained: parser verification via small golden set + automated checks (regression tests); parser options incl. GROBID for scholarly papers; embedding task types, dimension, re-embedding lock-in; vector DB needs: metadata filtering (pre vs post filter), list-field tags, fetch-by-ID for neighbours, upsert with own IDs; DB options.
- Learner picks (no reasoning given yet): GROBID parser, Qdrant vector DB. Asked for reasoning; flagged that GROBID outputs TEI XML, which conflicts with confirmed step 1 (PDF -> Markdown).
- Learner decisions: chunk directly from GROBID TEI structure (replaces PDF->Markdown step); build parser regression suite first. Reasons for GROBID/Qdrant not yet articulated (asked twice).
- Learner decisions: regression tests run on saved TEI fixtures (no live GROBID); learner will hand-correct dumped headings to create golden files. Reasoning not given.
- IMPLEMENTED (2026-10-10): step 1 authorized and built with all 4 proposed additions (golden fields, verified flag, slugs, pymupdf removed). GROBID pinned to 0.9.1-crf (arm64-native). Verified: package imports, parse_tei correct on a hand-written TEI sample, suite collects (0 cases, no fixtures yet). NOT run: GROBID/make_fixtures (Docker daemon was down).
- 2026-10-11: make_fixtures ran (with PYTHONPATH=src workaround): 5 TEI fixtures + 5 draft golden files written; pytest = 25 skipped (all unverified). Drafts: year null on 4/5; one title includes 'Running Head:' prefix; one paper has a null heading.
- Next for learner: hand-correct and set verified=true on 5 golden files, run tests. Learner chose to move project out of iCloud Desktop (e.g. ~/code/Pysch-RAG) and recreate .venv; learner performs the move.
- Env quirk: iCloud-synced Desktop marks .venv .pth files hidden; Python 3.14 skips them, so `import psych_rag` fails in scripts (confirmed 2026-10-11, flag re-applied within seconds). pytest has pythonpath=src; scripts need PYTHONPATH=src until fixed.
- Open: behaviour for uncovered questions / distress-like questions not yet decided; evaluation approach not yet designed.
- 2026-10-11: Project moved to ~/code/Pysch-RAG; .venv recreated. Verified: .pth files no longer hidden, `uv run python -c "import psych_rag"` works without PYTHONPATH, so the iCloud workaround is no longer needed. Removed two empty Desktop leftovers (0-byte file `Pysch-RAG`, empty dir `Pysch-RAG 2`).
