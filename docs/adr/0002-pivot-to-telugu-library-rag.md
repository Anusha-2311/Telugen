# ADR 0002: Pivot TELUGEN from scratch LLM pretraining to Telugu-library RAG

- **Status:** Accepted
- **Date:** 2026-12-29
- **Supersedes:** ADR 0001 for the active roadmap

## Context

The original proposal required collecting a large Telugu pretraining corpus, training a custom tokenizer, implementing a decoder-only Transformer, and allocating compute for random-initialization pretraining. The product objective has been refined to an achievable, useful Telugu-library assistant with verifiable answers from books.

## Decision

TELUGEN will be developed as a domain-focused Retrieval-Augmented Generation application for a rights-cleared Telugu digital library.

The system will maintain a book/work/edition/source catalogue; ingest authorized Telugu books and preserve provenance/page anchors; reuse the existing Telugu Unicode audit and conservative normalization components; use pretrained embedding models and evaluate them on Telugu-library retrieval queries; use Qdrant for dense and lexical/hybrid retrieval; optionally rerank candidates when evaluation justifies the cost; use a pretrained multilingual instruction model for grounded generation; validate citations against retrieved chunk IDs and canonical book metadata; expose the workflow through FastAPI and a web frontend; and maintain a reproducible retrieval and answer evaluation set.

## Why

- The domain is bounded and can be demonstrated with a small rights-cleared corpus.
- The project focuses engineering effort on high-value RAG problems: ingestion, retrieval quality, Telugu morphology/orthography, evidence grounding, citations, and production integration.
- Existing multilingual/Indic models can be benchmarked instead of spending the project timeline pretraining a base model.
- The system can be evaluated with measurable retrieval and citation metrics.

## Consequences

- The project does not claim to have trained its own foundation LLM.
- Custom tokenizer training and decoder-only Transformer pretraining are removed from the active V1 roadmap.
- Pretrained embedding/reranking/generation model IDs, revisions, and licenses must be recorded.
- Books enter a shared corpus only after source- and edition-level rights review.
- The current Unicode audit/normalizer remains useful for ingestion.
- Retrieval evaluation and citation correctness become core release gates.
- Romanized Telugu, code-mixed queries, user-private libraries, and voice are future extensions, not initial V1 requirements.

## Revisit conditions

Consider training/fine-tuning a retrieval or generation component only after a measured TELUGEN evaluation set identifies a specific failure that cannot be addressed through data quality, chunking, retrieval, or prompting.
