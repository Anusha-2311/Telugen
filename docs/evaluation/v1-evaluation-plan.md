# TELUGEN V1 evaluation plan

**Scope:** Telugu-script base causal language model  
**Status:** Evaluation protocol proposal

## 1. Evaluation objectives

Evaluate whether TELUGEN learns useful Telugu-script sequence patterns and produces readable continuations. V1 is a base next-token model; do not describe it as an instruction-following assistant unless instruction tuning and separate evaluations are completed.

## 2. Data separation

- Assign train/validation/test at document-group level.
- Keep validation and test text out of tokenizer fitting and model training.
- Deduplicate before split assignment to reduce overlap.
- Version manifests and checksums.
- Maintain a small, manually reviewed linguistic diagnostic set that is not used for training.

## 3. Quantitative language-modelling metrics

- Training and validation cross-entropy loss.
- Held-out perplexity, with tokenizer and dataset version recorded.
- Tokens per whitespace-delimited word (fertility).
- Characters per token and sequence-length distributions.
- Coverage / byte-fallback / unknown-token statistics, as applicable.
- Training throughput, tokens processed, peak accelerator memory, and checkpoint size.

Perplexity is tokenizer-dependent. Compare models only with the same evaluation text and a clearly documented tokenization protocol. Do not compare raw perplexity across different tokenizers as though it were directly equivalent.

## 4. Linguistic diagnostic categories

Create fixed Telugu-script probes for:
- Orthographic validity: vowel signs, virama, conjuncts and punctuation.
- Morphology: noun number/case forms and verb inflection patterns.
- Agreement and grammatical sentence continuation.
- Word-boundary and compound handling.
- Formal, literary, educational and colloquial registers.
- Regional lexical and grammatical variation where examples have reliable provenance.
- Loanwords and Telugu sentences containing limited Latin-script terms.
- Repetition, degeneration and premature termination.

Each probe should record prompt, intended diagnostic, provenance, expected observations and reviewer notes. For generative tasks, do not insist on one exact reference string when multiple natural continuations are valid.

## 5. Human review

Use at least two Telugu-proficient reviewers where feasible. Score each output on a documented ordinal rubric:
- grammaticality;
- naturalness;
- semantic coherence with the prompt;
- orthographic correctness;
- register appropriateness;
- repetition / degeneration.

Keep individual ratings, adjudication notes and examples. Record reviewer qualifications without collecting unnecessary personal data.

## 6. Capability boundaries

A low validation loss does not prove factual accuracy, reasoning ability, dialect fairness or instruction following. A language model can produce fluent but incorrect text. Report each capability only when the relevant evaluation supports it.

## 7. Release evidence

A V1 release candidate needs:
- dataset card and exact manifest/checksum;
- tokenizer model, configuration and diagnostic report;
- model architecture and parameter count;
- training configuration, code commit and logs;
- checkpoint and reproducible inference instructions;
- held-out metrics and fixed-probe outputs;
- human-review summary;
- limitations and data/license notes.
