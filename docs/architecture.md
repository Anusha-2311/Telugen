# Architecture

TELUGEN's current architecture is a Telugu digital-library Retrieval-Augmented Generation (RAG) application. The detailed design is maintained in [docs/rag/architecture.md](rag/architecture.md).

## System boundaries

- **TELUGEN owns:** source/rights registry, book catalogue, ingestion workflow, Telugu text audit and normalization, structure-aware chunking, retrieval orchestration, evidence assembly, citations, API, UI, evaluation, and observability.
- **Third-party pretrained components:** embedding models, optional reranker, and the generator LLM.
- **Infrastructure:** PostgreSQL for catalogue metadata, Qdrant for vector and hybrid retrieval, local/object storage for book files and extracted text, FastAPI for APIs, and a local model runtime for generation.

## Explicitly out of scope for the current roadmap

- Pretraining a foundation LLM from random initialization.
- Training a custom SentencePiece tokenizer for a new foundation model.
- Claiming that RAG itself teaches a model Telugu.
- Indexing books without rights review.
- Returning uncited answers as though they came from the library.

The existing Unicode audit and conservative normalizer remain part of the ingestion foundation. The old scratch-LLM configuration is retained only as historical context and is not used by the RAG pipeline.
