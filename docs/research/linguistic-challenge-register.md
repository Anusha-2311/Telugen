# TELUGEN Telugu retrieval challenge register

**Status:** Active RAG engineering requirements  
**Scope:** V1 Telugu-script digital-library search and grounded Q&A

The original linguistic research remains relevant, but the engineering objective has changed from training a new language model to retrieving and grounding answers from authorized Telugu books.

| ID | Challenge | RAG mitigation | Validation evidence | Status |
|---|---|---|---|---|
| RAG-01 | Unicode code-point and orthographic complexity | Reuse conservative NFC normalization and Unicode audit; preserve raw text and join controls | Unicode fixtures and extraction audit | In progress |
| RAG-02 | Guninthalu, virama and conjuncts | Do not rewrite orthographic sequences; preserve paragraph text and test tokenizer round-trips | Telugu orthographic test set | Open |
| RAG-03 | Morphological suffix variation | Avoid aggressive stemming; benchmark dense retrieval and lexical search on inflection variants | Gold inflection queries and retrieval metrics | Open |
| RAG-04 | Compounds and word boundaries | Preserve source spacing; test lexical tokenizer behaviour and compound lookup | Compound/title search queries | Open |
| RAG-05 | Formal and colloquial registers | Include a variety of authorized books and label register only when evidenced | Register-specific query evaluation | Open |
| RAG-06 | Regional vocabulary and dialect | Preserve source wording; test retrieval on regional terms and alternate titles | Reviewed regional query set | Open |
| RAG-07 | Loanwords and English spans | Preserve mixed-script source text; measure script-aware retrieval errors | Loanword and name query set | Open |
| RAG-08 | Token fragmentation | Benchmark embedding model tokenization and chunk sizes | Fertility/length diagnostics and retrieval metrics | Open |
| RAG-09 | Long-form document structure | Parse chapters, paragraphs, poems, stanzas and page anchors before chunking | Chunk-to-source traceability audit | Open |
| RAG-10 | Scanned pages and OCR noise | Detect scans; OCR only through a reviewed pipeline; preserve source page images where permitted | OCR confidence and manual sample review | Open |
| RAG-11 | Dense search misses exact names/quotes | Combine semantic and lexical retrieval with measured fusion | Dense-only vs BM25 vs hybrid comparison | Open |
| RAG-12 | False or unsupported answers | Ground prompts in evidence, validate citation IDs, add abstention behaviour | Faithfulness, citation precision and abstention evaluation | Open |
| RAG-13 | Rights uncertainty | Edition-level rights gate and provenance manifest | No unapproved item enters shared index | Open |
| RAG-14 | Collection leakage | Enforce collection filters and separate private/shared indexes | Authorization integration tests | Open |

## V1 boundary

V1 handles Telugu-script book content and Telugu-script queries. Romanized and Telugu-English code-mixed query support are future milestones. We are not building a custom LLM or tokenizer in this project phase.

A challenge is marked validated only after its listed evidence is committed or linked to a reproducible experiment report.
