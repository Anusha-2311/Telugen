# Contributing

Thank you for your interest in TELUGEN. The project prioritizes reproducibility, corpus accountability, and measurable language quality.

## Before making changes

1. Open or identify an issue describing the problem or experiment.
2. Check the architecture and data-governance documents.
3. Keep changes scoped; avoid combining data, model, and infrastructure refactors in one pull request.

## Development workflow

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
ruff format --check .
```

Install a compatible PyTorch build separately when working on training or model components.

## Pull request expectations

- Explain the motivation and design trade-offs.
- Include tests for new behavior and regression coverage for changed behavior.
- Update documentation and configuration examples.
- Record data provenance and license implications for corpus changes.
- Do not commit raw datasets, model weights, secrets, credentials, or private user data.
- Do not report benchmark improvements without the evaluation command, dataset snapshot, configuration, and baseline.

## Research integrity

Clearly distinguish implemented functionality from planned work. Report failed experiments, limitations, and negative results; do not tune on the test set.
