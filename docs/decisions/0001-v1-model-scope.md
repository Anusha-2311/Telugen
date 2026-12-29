# ADR 0001: V1 model scope

- **Status:** Accepted
- **Date:** 2026-12-29

## Context

The project needs a tractable first milestone that demonstrates end-to-end Telugu language-model engineering without mixing multiple writing systems and modalities in the initial data pipeline.

## Decision

V1 is a Telugu-script, text-only, decoder-only Transformer language model with randomly initialized parameters. The project will implement and train its own tokenizer and model pipeline. Pretrained foundation-model weights and external hosted LLM inference are excluded from the primary V1 model.

## Consequences

- Data, tokenizer, training, and evaluation decisions can be measured on a single initial input representation.
- Results may be limited by corpus size, data quality, compute, and model scale.
- Later versions must preserve V1 regression performance and clearly identify external ASR/TTS components.
