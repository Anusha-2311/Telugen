# TELUGEN

**A Telugu-first language model research and engineering project.**

TELUGEN is an open research and engineering effort to build a Telugu language model from the ground up. The project emphasizes transparent data engineering, language-specific tokenization, decoder-only Transformer implementation, reproducible training, and systematic evaluation.

The initial milestone (V1) focuses exclusively on Telugu written in the Telugu script. Subsequent milestones extend the system to Romanized Telugu, Telugu-English code-mixing, and speech interfaces.

> **Project status:** Foundation and research phase. The repository structure and engineering conventions are being established. A trained model, benchmark scores, and production inference service are not yet available.

## Project objectives

- Build and document a Telugu text corpus with source-level provenance and licensing metadata.
- Develop and evaluate a tokenizer suitable for Telugu script.
- Implement a decoder-only Transformer language model with randomly initialized parameters.
- Train using a reproducible PyTorch pipeline and versioned configurations.
- Evaluate language-model quality using held-out data, quantitative metrics, qualitative probes, and native-speaker review.
- Preserve earlier-version capabilities as new input modalities and writing systems are introduced.

## Development roadmap

| Version | Scope | Status |
|---|---|---|
| V1 | Telugu-script text language model | Planned |
| V2 | Romanized Telugu understanding and generation | Planned |
| V3 | Telugu-English code-mixed text | Planned |
| V4 | Speech input via ASR integration | Planned |
| V5 | Speech output via TTS integration | Planned |

Each version is gated by documented acceptance criteria and regression tests. V2 onward must not silently degrade V1 Telugu-script performance.

## Architecture overview

```text
Source data
    │
    ▼
Ingestion + provenance ──► Raw corpus (immutable)
    │
    ▼
Normalization / filtering / deduplication
    │
    ▼
Train / validation / test split
    │
    ├──► Tokenizer training and audit
    │
    ▼
Tokenized datasets
    │
    ▼
Decoder-only Transformer (random initialization)
    │
    ▼
Training / checkpointing / experiment tracking
    │
    ▼
Evaluation ──► Model artifacts ──► Local inference
```

The initial implementation is designed around Python and PyTorch. SentencePiece is the planned tokenizer-training baseline. Configuration and data interfaces are kept explicit so model size, context length, corpus snapshots, and training settings can be changed without rewriting the pipeline.

See [Architecture](docs/architecture.md), [Data governance](docs/data-governance.md), and [Roadmap](docs/roadmap.md).

## Repository layout

```text
telugen/
├── configs/                 # Versioned experiment configurations
├── data/                    # Data contracts; corpora are not committed
├── docs/                    # Architecture, governance, experiments, decisions
├── notebooks/               # Exploratory analysis only
├── scripts/                 # Reproducible command-line entry points
├── src/telugen/             # Installable Python package
│   ├── data/                # Ingestion, validation and preprocessing
│   ├── tokenizer/            # Tokenizer training and inspection
│   ├── models/              # Transformer modules
│   ├── training/            # Training loop, checkpoints and utilities
│   ├── evaluation/          # Metrics and evaluation harness
│   └── inference/            # Local generation interfaces
└── tests/                   # Unit and integration tests
```

## Quick start

### Requirements

- Python 3.10 or newer
- Git
- CPU for lightweight unit tests; a CUDA-capable GPU is recommended for model training
- Optional: Google Colab or another managed GPU runtime for experiments

### Environment setup

```bash
git clone https://github.com/Anusha-2311/Telugen.git
cd Telugen

python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

PyTorch installation can vary by operating system and CUDA runtime. Install the appropriate build using the official [PyTorch installation selector](https://pytorch.org/get-started/locally/), then install the project dependencies.

## Data policy

Datasets are deliberately excluded from Git. Store raw and processed corpora in controlled storage (for example, Google Drive or object storage), and commit only:
- dataset manifests and schemas;
- source URLs, retrieval dates, license identifiers, and attribution;
- preprocessing code and configuration;
- small synthetic fixtures that are safe to redistribute.

Do not ingest or redistribute a source until its license and applicable terms have been reviewed. Never commit credentials, private data, access tokens, or restricted corpus files.

## Reproducibility

Every training run should record:
- Git commit and configuration snapshot;
- dataset manifest/version and tokenizer version;
- random seed, software versions, hardware, and precision;
- optimizer and scheduler settings;
- training/validation loss and checkpoint-selection rule;
- evaluation outputs and known limitations.

The project will use explicit configuration files and tests to make experiments inspectable. Numerical performance claims will only be published with reproducible evaluation evidence.

## Contributing and engineering standards

This is currently a single-maintainer research project. Contributions should be scoped, tested, documented, and traceable to an issue or experiment. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

The source code is licensed under the MIT License. Dataset and model-artifact licenses remain separate and must be checked independently. See [LICENSE](LICENSE).
