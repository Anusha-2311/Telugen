# TELUGEN RAG — Model selection and benchmark plan

**Status:** Candidate shortlist; no model is permanently selected until evaluated on TELUGEN book queries.

## 1. Selection principles

- Telugu evidence is more important than a broad multilingual marketing claim.
- Prefer models with published Indic/Telugu retrieval evidence.
- Check model license, training-data restrictions, hardware footprint, maximum input length, and inference latency.
- Benchmark on our own rights-cleared books; public benchmarks are evidence for a shortlist, not a substitute for domain validation.
- Record exact model revision and tokenizer revision in every index manifest. Changing embedding models requires re-embedding all chunks.

## 2. Embedding candidates

| Candidate | Why benchmark it | Caveats |
|---|---|---|
| karmx/Llama-Karmx-Indic-Embedding-bge-m3 | Indic-focused retrieval model; model card reports Telugu nDCG@10 of 0.7285 on IndicQARetrieval versus 0.6896 for its bge-m3 dense baseline; 1,024-dimensional embeddings; MIT model-card license | Model-card results are author-reported and not book-domain results. The model card states its training questions used Llama 3.3 generated data and notes a naming requirement; retain upstream identity and follow its attribution/license notes. Dense retrieval only; lexical search must be a separate channel. |
| cidcodes/indic-e5-small | 47M-parameter model for 13 Indic languages and English; model card describes native-script, Romanized, casual-spelling and code-mixed support; useful low-footprint baseline and future V2 candidate | Do not assume the reported aggregate benchmark represents Telugu book retrieval. Check the model's intended query/passage formatting and use its prescribed inference recipe. |
| l3cube-pune/telugu-sentence-bert-nli | Telugu-specific sentence representation model; useful as a Telugu-only comparison | NLI training objective is not automatically optimal for long-form passage retrieval. Confirm the current model license and pooling recipe before use. |
| BAAI/bge-m3 | Broad multilingual baseline; supports dense, sparse and multi-vector retrieval | Indic-specialized candidate may outperform it on Telugu; measure on our own corpus. |

### Recommended first experiment

Benchmark at least the Indic-tuned BGE-M3 candidate, Indic-E5-Small, and BGE-M3 or TeluguSBERT where hardware/time allow.

Do not choose based only on embedding similarity examples. Compare Recall@K, MRR@K, nDCG@K, query latency, index size, and qualitative failure categories on the same held-out Telugu-library query set.

For the Indic-tuned BGE-M3 model, the model card reports 10-language evaluation and a Telugu gain on IndicQARetrieval. Its limitation section says the tuned model is dense-only and was evaluated at 512-token sequence length; this informs our initial chunk benchmark but does not prove 512 is the right chunk size for books.

## 3. Reranker candidates

Initial candidate: BAAI/bge-reranker-v2-m3.

It is documented as a multilingual cross-encoder reranker. Benchmark it on the top 20–50 hybrid candidates and compare nDCG@5/10, MRR@10, Recall@10, additional latency, memory footprint, and Telugu-specific ranking errors.

Reranking remains disabled in the first dense baseline. Enable it only if the measured quality improvement justifies the operational cost.

## 4. Generator candidate

Initial local generator candidate: **Qwen3-4B Instruct family**, served through Ollama or a compatible local runtime.

Rationale:
- The Qwen3 language list explicitly includes Telugu.
- Qwen3 open-weight releases are published under Apache 2.0, subject to the exact checkpoint's license file.
- A 4B dense checkpoint is a practical candidate for local experimentation compared with the largest family variants.

Caveats:
- Supported-language claims do not guarantee strong Telugu literary comprehension or natural Telugu generation.
- A 4B model may struggle with nuanced literary interpretation and long contexts.
- Use a non-thinking/instruct response mode for deterministic grounded answers where supported.
- Benchmark answer faithfulness, citation adherence, abstention, Telugu fluency, latency, and memory on our own questions.
- Do not fine-tune in V1 unless the evaluation identifies a specific failure that retrieval/prompting cannot address.

## 5. Model benchmark protocol

For each candidate, record model ID, immutable revision/commit, license, tokenizer, dimensions, maximum input length, quantization, runtime, and hardware. Use identical documents, chunking, query set, metadata filters, top-K, and relevance judgments. Keep a separate held-out evaluation query set. Report retrieval metrics and latency, not only cosine similarity. Manually inspect Telugu morphology, rare names, title variants, quotations, and colloquial query failures. Store results in docs/experiments/ or a versioned experiment report.

## 6. Decision rule

Select the smallest model configuration that meets the agreed retrieval and answer-quality requirements without unacceptable latency or memory use. If two candidates are statistically or practically close, prefer the simpler and more reproducible option.

No model is declared best for Telugu books until it is tested on TELUGEN's own rights-cleared evaluation corpus.
