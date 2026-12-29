# Data governance and corpus specification

## Non-negotiable requirements

- Record the origin, retrieval date, license, attribution requirements, and allowed use for every source.
- Preserve raw source snapshots separately from transformed data.
- Do not redistribute material unless its license permits redistribution.
- Exclude personal, confidential, and sensitive records unless there is a clear lawful basis and approved handling process.
- Deduplicate before splitting and split at source/document level to reduce leakage.
- Keep validation and test sets out of tokenizer fitting and training.
- Track dataset versions with immutable manifests and checksums.

## Suggested record schema

Each JSONL record should contain:

```json
{
  "document_id": "stable-source-document-id",
  "text": "Telugu text content",
  "source_id": "source-catalogue-id",
  "source_url": "https://example.org/item",
  "license": "SPDX identifier or documented terms",
  "retrieved_at": "YYYY-MM-DD",
  "language": "te",
  "script": "Telu",
  "quality_flags": []
}
```

Do not use the example URL or placeholder values as real provenance. Store source metadata in a separate catalogue and validate references.

## Corpus processing stages

1. Ingestion: preserve original bytes/text and metadata.
2. Decoding: identify encoding problems; do not silently replace large amounts of invalid text.
3. Normalization: apply a documented Unicode normalization policy and compare before/after counts.
4. Filtering: detect empty, corrupt, boilerplate-heavy, duplicate, and non-target-language records.
5. Deduplication: exact and near-duplicate methods, with thresholds recorded.
6. Segmentation: chunk only after source-level split assignment.
7. Audit: inspect random samples and language/script distributions.
8. Manifest: record counts, token totals, checksums, source distribution, exclusions, and code version.

## Storage policy

Raw and processed corpora, tokenizer model files, checkpoints, and large experiment outputs should be stored outside Git (for example, Google Drive or object storage). Commit manifests, schemas, scripts, and small synthetic test fixtures only.
