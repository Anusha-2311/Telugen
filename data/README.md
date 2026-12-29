# Data directory

This directory contains schemas, manifests, and small synthetic fixtures only. Do not commit raw corpora, processed corpora, user data, or licensed data dumps.

Suggested external storage layout:

```text
TELUGEN_DATA/
├── raw/<source_id>/
├── interim/
├── processed/<dataset_version>/
├── manifests/
└── reports/
```

Every corpus snapshot must have a manifest with source provenance, license, checksums, record counts, split assignments, and preprocessing version.
