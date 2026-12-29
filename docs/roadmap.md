# TELUGEN RAG roadmap

**Product:** Telugu digital-library assistant  
**Planning horizon:** 90-day MVP baseline  
**Status:** Proposed; schedule is conditional on book rights, data quality, and compute availability.

## Release objective

Deliver a locally runnable and reproducible Telugu-library RAG application that can ingest a small rights-cleared collection of books, search their contents, answer questions grounded in retrieved passages, and return verifiable citations to the relevant book and page/chapter.

The target is not a general-purpose Telugu assistant and not a newly pretrained LLM.

## Milestones

| Milestone | Indicative window | Deliverables | Exit gate |
|---|---:|---|---|
| M0 — Product and architecture | Days 1–7 | RAG architecture, ADR, data/right contracts, model shortlist | Scope and boundaries approved |
| M1 — Rights-cleared seed library | Days 8–18 | Source catalogue, 10–20 eligible works/editions, rights evidence, initial QA set | Every ingested work has an approved rights status |
| M2 — Ingestion foundation | Days 19–30 | Text/PDF/EPUB extraction adapters, raw checksums, Unicode audit/normalization, ingestion reports | Source text and page/section anchors preserved |
| M3 — Catalogue and chunking | Days 31–40 | PostgreSQL schema, structure-aware chunker, page-aware chunk records | Sampled chunks retain book/chapter/page traceability |
| M4 — Embeddings and dense retrieval | Days 41–50 | Candidate embedding benchmark, Qdrant collection, dense search baseline | Reproducible retrieval metrics on held-out queries |
| M5 — Hybrid retrieval and reranking | Days 51–61 | BM25/lexical index, RRF fusion, optional cross-encoder reranking | Hybrid results compared with dense-only and lexical-only |
| M6 — Grounded generation and citations | Days 62–70 | Local LLM adapter, evidence-based prompt, abstention, citation validator | Answers cite retrieved chunks; unsupported questions are refused |
| M7 — API and frontend | Days 71–82 | FastAPI endpoints, Next.js library/search/chat UI, book filters | End-to-end user journey works locally |
| M8 — Evaluation and release hardening | Days 83–90 | Evaluation report, Docker Compose, logs, error handling, README/demo | V1 acceptance checklist passed |

These windows are planning estimates, not promises. If the seed corpus or evaluation quality is inadequate, extend the milestone rather than lowering the evidence or rights standards.

## Initial dataset target

- Start with approximately 10–20 Telugu books or editions whose reuse rights are documented.
- Build a manually reviewed evaluation set of approximately 100–200 queries.
- Include answerable questions, unanswerable questions, title/author lookup, chapter/page lookup, and questions requiring evidence from more than one passage.
- Record relevant chunk IDs and citation anchors for each evaluation query.
- Keep evaluation questions and labels separate from the indexed book text when possible to reduce leakage.

Corpus size must be measured in books, editions, pages, extracted characters, chunks, and embedding tokens separately.

## V1 acceptance criteria

1. Only eligible, rights-reviewed books enter the shared library.
2. Each ingested chunk links to a work, edition, source, and page/section anchor where available.
3. Users can find books by metadata and search within book content.
4. Telugu-script queries retrieve relevant passages using a documented baseline.
5. Hybrid retrieval is evaluated against dense-only and lexical-only baselines.
6. Answers use retrieved evidence and expose citations that resolve to stored chunks.
7. The system abstains when the collection does not contain sufficient evidence.
8. Retrieval metrics and human answer assessments are reproducible.
9. The full stack starts from documented local setup instructions.
10. Logs, errors, and ingestion failures are observable without leaking private book content.

## Future releases

### V1.1 — Retrieval and library quality
Improve aliases, author/title search, collection filters, OCR review, book metadata, relevance feedback, and retrieval tuning based on evaluation.

### V2 — Romanized Telugu queries
Add Romanized Telugu query evaluation and normalization. Benchmark Indic embedding candidates that explicitly report native/romanized support; do not destructively transliterate source book text.

### V3 — Telugu-English code-mixed queries
Evaluate mixed-script query handling, transliterated names, English loanwords, and cross-script retrieval.

### V4 — Private user libraries
Add authenticated users, isolated private collections, per-user access control, retention/deletion, and private ingestion. Do not mix private uploads into the public/shared index.

### V5 — Optional voice interface
Add ASR/TTS only after text retrieval and citations are reliable. Keep audio processing as a separate capability with its own consent, storage, and evaluation requirements.

## What is deliberately deferred

- Custom LLM pretraining.
- Fine-tuning the generator before a baseline evaluation proves it is needed.
- Fine-tuning the embedding model before a relevant Telugu-library query set exists.
- Multi-agent workflows and autonomous agents.
- OCR at scale before a text-based ingestion path works.
- Public redistribution of book text without explicit rights clearance.
