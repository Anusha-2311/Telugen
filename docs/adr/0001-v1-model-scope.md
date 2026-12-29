# ADR 0001: V1 model scope

- **Status:** Superseded by [ADR 0002](0002-pivot-to-telugu-library-rag.md)
- **Date:** 2026-12-29

## Context

The original project proposal was to build a Telugu-script causal language model with a custom tokenizer and randomly initialized decoder-only Transformer.

## Original decision

V1 was scoped as a Telugu-script, text-only, decoder-only Transformer language model. The project proposed implementing a tokenizer and model from scratch.

## Supersession

On 2026-12-29, the project direction changed to a Telugu digital-library RAG application. The original decision remains in the repository as historical context but is no longer the active implementation plan. See ADR 0002.
