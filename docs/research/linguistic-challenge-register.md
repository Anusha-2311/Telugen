# TELUGEN V1 linguistic challenge register

**Status:** Active engineering requirements  
**Scope:** V1 Telugu-script text model  
**Last updated:** 2026-12-29

This register turns linguistic findings into implementation work and measurable tests. A challenge is not considered solved merely because its risks are documented.

## Principles

1. Preserve source text and provenance; transformations must be reproducible.
2. Prefer conservative normalization over lossy linguistic rewriting.
3. Do not remove suffixes, dialect forms, or colloquial constructions from a language-model corpus merely to make text look standardized.
4. Measure corpus and tokenizer behaviour on Telugu-specific test material.
5. Separate V1 Telugu-script scope from Romanized Telugu (V2) and code-mixed text (V3).
6. Do not infer a speaker's region or identity from text without reliable evidence.

## Challenge register

| ID | Challenge | V1 mitigation | Verification / evidence | Status |
|---|---|---|---|---|
| LING-01 | Unicode and code-point complexity | Preserve raw text; audit code points; apply documented NFC policy only after comparison; retain join controls unless a tested rule says otherwise | Unicode edge-case fixtures; before/after audit; no unexpected text loss | Open |
| LING-02 | Guninthalu, vowel signs, virama and conjuncts | Do not manipulate orthographic sequences with character-level substitutions; use grapheme-aware boundaries for text operations | Curated orthographic fixtures and round-trip tests | Open |
| LING-03 | Morphological richness and suffix variation | Do not stem or strip productive suffixes; include natural inflectional variety; inspect tokenizer segmentation | Annotated inflection set; suffix-preservation review; tokenizer morphology metrics | Open |
| LING-04 | Compounds and word-boundary variation | Preserve source spacing; do not join/split compounds using unverified heuristics | Word-boundary audit and examples from multiple sources | Open |
| LING-05 | Formal, literary, educational and colloquial registers | Track register/domain when supported by source metadata; include a measured mixture of contemporary registers | Register distribution report; register-tagged human evaluation | Open |
| LING-06 | Regional dialect and lexical variation | Preserve authentic forms; record region only when known from source/annotation; do not map regional forms to a single standard spelling | Region coverage report and reviewer assessment | Open |
| LING-07 | Loanwords and English terms in Telugu text | Preserve script and original spelling; distinguish Telugu-script text with occasional Latin spans from predominantly code-mixed content | Script-span statistics; reviewed loanword examples | Open |
| LING-08 | Token fragmentation | Compare SentencePiece BPE and Unigram at multiple vocabulary sizes; include morphology-aware diagnostics | Fertility, character coverage, sequence length, rare-word and morphology report | Open |
| LING-09 | Corpus imbalance | Track source, domain, time period, register and script composition; set sampling policy after measuring the corpus | Dataset composition report and sampling rationale | Open |
| LING-10 | Duplicates, boilerplate and noisy text | Apply exact and near-deduplication with documented thresholds; keep raw data immutable | Duplicate rates, removal counts, sampled false-positive review | Open |
| LING-11 | Train/test contamination | Assign splits at document/source-group level before chunking; keep test data out of tokenizer fitting and training | Split-overlap checks and manifest checksums | Open |
| LING-12 | Weak or misleading evaluation | Use held-out loss/perplexity, fixed prompt suites, Telugu-specific linguistic probes and native-speaker review | Reproducible evaluation report with limitations | Open |

## Implementation sequence

### Gate A — Before large-scale data ingestion
- Finalize the corpus record schema and source catalogue.
- Build Unicode and orthographic diagnostic fixtures.
- Establish raw-data immutability and transformation logs.
- Define V1 inclusion/exclusion rules.

### Gate B — During corpus engineering
- Implement decoding, normalization audit, script/language checks, filtering and deduplication.
- Measure domain/register/script composition before deciding sample weights.
- Split by document or source group before chunking.

### Gate C — Before choosing a tokenizer
- Create a held-out tokenizer diagnostic set.
- Compare BPE and Unigram on the same training corpus and test set.
- Report vocabulary size, fertility, unknown/byte fallback behaviour, sequence lengths and morphology examples.
- Keep tokenizer evaluation data separate from tokenizer training data.

### Gate D — Before V1 release
- Evaluate loss/perplexity on a fixed held-out corpus.
- Run fixed Telugu-script generation probes.
- Obtain native-speaker assessments using a documented rubric.
- Publish dataset and model cards, exact configurations and known limitations.

## What is explicitly out of scope for V1

- Full Romanized Telugu normalization and transliteration: V2.
- Broad Telugu-English code-mixed modelling: V3.
- Audio transcription and speech synthesis: V4 and V5.
- Claiming perfect grammaticality, dialect coverage or factual reliability from a small base model.

## Exit rule

A row can move from **Open** to **Validated for V1** only when the evidence listed in its verification column is available in the repository or linked experiment report. Passing a preprocessing test does not prove that the language model has learned the corresponding linguistic capability.
