# Data directory

This repository stores schemas, manifests, and synthetic test fixtures only. Do not commit book files, OCR text, extracted book content, user uploads, embeddings, or vector database storage.

Suggested external storage layout:

\`\`\`text
TELUGEN_LIBRARY/
├── originals/<source_id>/<edition_id>/
├── extracted/<edition_id>/<parser_version>/
├── normalized/<edition_id>/<normalization_version>/
├── chunks/<collection_version>/
├── manifests/
├── rights-evidence/
└── reports/
\`\`\`

Raw files should be immutable and checksummed. Every indexed chunk must retain work, edition, source, page/section, and rights metadata. See [Data governance](../docs/data-governance.md) and [Corpus specification](../docs/data/corpus-specification.md).
