# TELUGEN RAG — Evaluation plan

**Scope:** Telugu digital-library search and grounded question answering  
**Status:** V1 evaluation protocol

## 1. Evaluation dataset

Start with approximately 100–200 manually reviewed queries over 10–20 rights-cleared books/editions. This is a target for an initial useful benchmark, not a fixed dataset-size claim.

Each query record should contain query ID and exact query text; query language/script label; selected collection and optional work/author filters; answerability label (answerable, partially_answerable, unanswerable); one or more gold chunk IDs or source page/section anchors; reference answer points; expected citation anchors; and annotation/adjudication provenance.

Include factual lookup within one passage, questions requiring two passages, book/author/title/edition discovery, chapter/page-location questions, suffix/inflection variants, rare names/alternate titles/quotations, questions absent from the selected library, and ambiguous questions that should trigger clarification or abstention.

Keep evaluation questions and reference labels separate from source documents. Do not use held-out questions to tune chunking or model selection.

## 2. Retrieval metrics

Report dense-only, lexical-only, hybrid, and hybrid-plus-reranker separately.

- **Recall@K:** whether a relevant chunk appears in the top K.
- **MRR@K:** rank of the first relevant chunk.
- **nDCG@K:** ranking quality when relevance has graded labels.
- **HitRate@K:** proportion of queries with at least one relevant result in top K.
- **Metadata accuracy:** correctness of book, author, and edition filters.

Report by query category and script, not only as one aggregate Telugu score.

## 3. Answer and citation metrics

Human review is the release gate for answer quality. Track evidence faithfulness, answer correctness, citation precision, citation coverage, citation resolution, abstention accuracy, Telugu naturalness/readability, and quote fidelity.

Use at least two Telugu-proficient reviewers for a sample of outputs where feasible. Keep the rubric and disagreement/adjudication notes.

LLM-as-judge metrics may be used as diagnostics only; they do not replace source-grounded human checks for this project.

## 4. Operational metrics

Measure ingestion success/failure rate and extraction yield; average and percentile query latency by stage; embedding, Qdrant, reranking, and generation latency separately; tokens/context passed to the generator; model memory and index size; citation-validation failures; abstention rate; and user feedback.

## 5. Baselines and experiments

Required comparison sequence:
1. Metadata/catalogue lookup baseline.
2. Dense retrieval only.
3. BM25/lexical retrieval only.
4. Dense + lexical with Reciprocal Rank Fusion.
5. Hybrid + cross-encoder reranking.
6. Grounded generation with and without adjacent-chunk expansion.

Change one major variable at a time: embedding model, chunk size/overlap, candidate K, reranker, or prompt. Use the same held-out queries for comparisons and retain prior reports.

## 6. V1 release criteria

Before public V1, all indexed content must have approved rights status; citations must resolve to stored work/edition/page anchors; retrieval must beat or match the agreed baseline on the held-out benchmark; human answer/citation review must meet thresholds agreed after baseline measurement; unanswerable questions must be handled safely; and known limitations, model IDs, manifests, and evaluation outputs must be published.

Do not invent numeric quality thresholds before we have a baseline. Set explicit thresholds after the first labelled query set and initial system measurements.
