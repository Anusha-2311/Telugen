# TELUGEN

**A Telugu-first digital library powered by Retrieval-Augmented Generation (RAG).**

TELUGEN is an open-source engineering project for discovering Telugu books and asking evidence-grounded questions about their contents. It combines a rights-aware book catalogue, document ingestion, Telugu text processing, hybrid retrieval, reranking, and a locally served multilingual language model.

> **Project direction:** TELUGEN is now a RAG application project. We are not pretraining a foundation LLM or building a Transformer from random initialization in the current roadmap. We use existing pretrained embedding and generation models, evaluate them for Telugu book retrieval, and build the retrieval, evidence, citation, API, and application layers ourselves.

> **Current status:** Architecture and RAG foundation are being established. The Telugu Unicode audit and conservative normalizer exist; book ingestion, retrieval, generation, and user interfaces are not yet implemented.

## Product scope

- Discover books by title, author, subject, and catalogue metadata.
- Search Telugu book content using semantic and lexical retrieval.
- Ask questions about an authorized collection of books.
- Receive answers grounded in retrieved passages.
- Open citations pointing to the exact book, edition, chapter/section, and page where available.
- Abstain when the indexed collection does not contain enough evidence.

TELUGEN is not intended to be an unrestricted Telugu chatbot. Its answers should be limited to evidence retrieved from the selected library collection.

## Initial release scope

| Release | Capability | Status |
|---|---|---|
| V1 | Telugu-script book catalogue, search, grounded Q&A, and citations | Planned |
| V1.1 | Retrieval quality, book filters, collections, and feedback improvements | Planned |
| V2 | Romanized Telugu queries | Future |
| V3 | Telugu-English code-mixed queries | Future |
| V4 | Private user libraries and multi-user access controls | Future |
| V5 | Optional voice input/output | Future |

The first release prioritizes Telugu-script queries and responses. English queries may be included in the evaluation set for bibliographic discovery, but Romanized Telugu is not a V1 acceptance requirement.

## System architecture

\`\`\`text
Authorized Telugu books
        |
        v
Source registry + rights review
        |
        v
Ingestion / extraction / OCR review
        |
        v
Unicode audit + conservative normalization
        |
        v
Book structure + page-aware chunking
        |
        +--------------------+
        |                    |
        v                    v
PostgreSQL metadata       Embedding model
        |                    |
        |                    v
        |                 Qdrant
        |              dense + BM25 index
        |                    |
        +---------+----------+
                  |
User query -> FastAPI query orchestration
                  |
        dense + lexical retrieval
                  |
          Reciprocal Rank Fusion
                  |
           optional reranker
                  |
        evidence/context assembly
                  |
       local pretrained LLM
                  |
       citation/evidence validation
                  |
       answer + source references
                  |
             Web client
\`\`\`

See [Architecture](docs/rag/architecture.md), [Model selection](docs/rag/model-selection.md), [Evaluation plan](docs/rag/evaluation-plan.md), [Data governance](docs/data-governance.md), and [Roadmap](docs/roadmap.md).

## Proposed technology stack

| Layer | Initial technology |
|---|---|
| Language | Python |
| API | FastAPI + Pydantic |
| Frontend | Next.js / React |
| Metadata catalogue | PostgreSQL |
| Vector and hybrid search | Qdrant |
| Embeddings | Telugu/Indic Sentence Transformers candidates |
| Reranking | Multilingual cross-encoder candidate, only if evaluation justifies it |
| Generation | Pretrained multilingual instruct model, served locally |
| Local model runtime | Ollama for the first integration |
| Document extraction | Format-specific parsers; OCR only for scanned pages |
| Deployment | Docker Compose for the reproducible demo |

The exact embedding model, reranker, chunk size, and generator are benchmark decisions—not permanent assumptions.

## Repository structure

\`\`\`text
telugen/
├── configs/                 # Versioned RAG and ingestion configuration
├── data/                    # Schemas, manifests, and synthetic fixtures only
├── docs/
│   ├── adr/                 # Architecture decision records
│   ├── data/                # Corpus contracts and normalization policy
│   ├── evaluation/          # Evaluation protocol
│   └── rag/                 # RAG architecture, model selection, evaluation
├── scripts/                 # Reproducible ingestion and evaluation commands
├── src/telugen/             # Python application package
├── tests/                   # Unit, integration, and regression tests
└── web/                     # Next.js frontend (planned)
\`\`\`

## Development setup

Python 3.10 or newer is required. Docker is planned for PostgreSQL and Qdrant during local integration.

\`\`\`bash
git clone https://github.com/Anusha-2311/Telugen.git
cd Telugen
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
\`\`\`

Install the RAG extras when the ingestion and service implementation is added:

\`\`\`bash
pip install -e ".[rag,dev]"
\`\`\`

## Data and copyright policy

A book being freely readable online or appearing in a public catalogue does not automatically grant permission to download, index, display, or redistribute its text. TELUGEN will ingest shared-corpus books only after a source- and edition-level rights review. Private user uploads, if introduced, must be isolated from the shared library and governed by explicit access controls.

Potential discovery sources include Telugu Wikisource and catalogues such as Pustaka Nidhi. Each individual work and edition must still be checked for its license, attribution requirements, and reuse permissions. See [Data governance](docs/data-governance.md).

Do not commit book files, OCR text, user uploads, embedding caches, vector database storage, model weights, credentials, or private data to Git.

## Reproducibility and quality

Every ingestion/index build should record the Git commit, source and edition IDs, rights status, content checksum, parser/normalization/chunking versions, embedding model revision, Qdrant index configuration, evaluation dataset version, metrics, generator model, runtime, and prompt version.

Every reported retrieval improvement must be measured on the same held-out Telugu-library evaluation set.

## License

The TELUGEN application source code is licensed under MIT. Book content, OCR, metadata, embedding models, and generator models retain their own licenses and usage restrictions. The repository license does not grant rights to library content or third-party model artifacts.
