# Research and development roadmap

## Release gates

A version is not considered complete because its training script runs. Each release requires a documented dataset snapshot, configuration, trained artifact, evaluation report, limitations, and reproducible inference instructions.

## V1 — Telugu script

### Workstreams
- Corpus inventory, licensing, provenance, and quality analysis.
- Unicode normalization, script validation, filtering, deduplication, and leakage-resistant splits.
- Tokenizer comparison (SentencePiece Unigram and BPE) using vocabulary coverage, fertility, and sequence-length analysis.
- Decoder-only Transformer implementation and unit tests.
- Small-scale overfit test, baseline training, checkpoint/resume, and scaling experiments.
- Evaluation report and inference interface.

### Exit criteria
- End-to-end pipeline runs from a documented corpus manifest.
- Training is reproducible within documented hardware/software constraints.
- Checkpoint restore and inference work.
- Test-set evaluation is isolated from model and tokenizer selection.
- Native Telugu reviewers assess a fixed prompt suite.
- Known limitations and model card are published.

## V2 — Romanized Telugu

- Collect or create licensed Romanized Telugu text with spelling and dialect diversity.
- Define normalization rules without erasing meaningful variation.
- Evaluate transliteration-aware and direct Romanized tokenization strategies.
- Continue training or adapt V1 weights with a controlled mixture.
- Run V1 regression tests after every training change.

## V3 — Telugu-English code-mixing

- Build a code-mixed corpus with language-span and script statistics.
- Evaluate natural switching, entity preservation, and Telugu/English response behavior.
- Control mixture ratios and measure cross-version regressions.

## V4 — Speech input

Integrate an ASR interface that maps audio to text before language-model inference. Clearly identify whether ASR is an external pretrained component or a separately trained/adapted model.

## V5 — Speech output

Integrate a TTS interface for generated Telugu text. Evaluate pronunciation, intelligibility, prosody, and speaker rights. Clearly identify external model dependencies.

## 90-day planning baseline

This schedule is a planning hypothesis, not a guarantee of model quality:

| Window | Focus |
|---|---|
| Days 1–7 | Research, corpus plan, architecture |
| Days 8–20 | Data collection and quality pipeline |
| Days 21–27 | Tokenizer experiments |
| Days 28–40 | Transformer implementation and tests |
| Days 41–53 | Baseline training and diagnostics |
| Days 54–60 | V1 evaluation and release decision |
| Days 61–72 | Romanized Telugu data and preprocessing |
| Days 73–82 | V2 adaptation experiments |
| Days 83–90 | V2 evaluation and release decision |

If corpus quality, compute, or evaluation gates require more time, extend the schedule rather than lower acceptance standards. A small from-scratch model can validate the engineering pipeline without necessarily achieving broad conversational competence.
