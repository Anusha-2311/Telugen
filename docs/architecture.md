# Architecture

## Design principles

1. **From-scratch language model:** V1 model parameters are randomly initialized. No pretrained foundation-model weights are used for the primary model.
2. **Causal language modeling:** predict the next token conditioned on preceding tokens.
3. **Replaceable components:** data processing, tokenizer, model, training, and evaluation have explicit interfaces.
4. **Reproducibility:** every run is tied to code, configuration, data, tokenizer, and environment versions.
5. **Version compatibility:** later input formats must not regress Telugu-script behavior.

## V1 system flow

1. Ingest source documents and record provenance.
2. Validate encoding and Telugu-script content.
3. Normalize Unicode conservatively; retain raw source text.
4. Filter malformed/noisy records and deduplicate.
5. Split by document/source before chunking to reduce leakage.
6. Train a SentencePiece tokenizer using training data only.
7. Encode text into fixed-length training sequences.
8. Train a decoder-only Transformer with causal attention.
9. Evaluate on held-out data and human-reviewed prompts.
10. Package tokenizer, configuration, weights, and model card as a versioned artifact.

## Model components

The baseline decoder-only Transformer is expected to include token embeddings, positional information, pre-normalized Transformer blocks, causal multi-head self-attention, feed-forward networks, residual connections, dropout, and a language-model output head. Weight tying may be enabled through configuration.

The implementation must validate tensor shapes, context limits, padding/ignore-index behavior, and causal masking. Unit tests should verify that future tokens cannot influence earlier-token logits.

## Training subsystem

The training loop should support deterministic seeding where feasible, gradient accumulation, gradient clipping, learning-rate scheduling, mixed precision when supported, periodic validation, checkpoint save/resume, and structured metrics. Checkpoints must include optimizer and scheduler state, step, configuration, and RNG states where practical.

## Inference subsystem

V1 inference should support autoregressive sampling with configurable maximum new tokens, temperature, top-k, and top-p. Generation must stop at the configured end-of-sequence token and enforce context-window limits.

## Evaluation

- Held-out cross-entropy loss and perplexity.
- Telugu-script coverage and tokenizer fertility statistics.
- Prompt suite spanning grammar, factual recall from supplied context, summarization, completion, and open-ended generation.
- Repetition and degeneration analysis.
- Native-speaker review for grammaticality, coherence, and naturalness.

Perplexity is comparable only when tokenization and evaluation data are held constant. It is not a substitute for human evaluation or task-specific measurements.

## Future versions

- V2: Romanized Telugu normalization and training extension; maintain V1 regression suite.
- V3: code-mixed Telugu-English data and evaluation.
- V4: speech recognition integration; distinguish external ASR from TELUGEN-trained components.
- V5: speech synthesis integration; distinguish external TTS from TELUGEN-trained components.
