# Dataset manifests

Store one JSON manifest per immutable dataset snapshot in external storage. A small, non-sensitive manifest may be committed here when it contains no restricted source content.

Recommended top-level fields:
- `dataset_id`, `version`, `created_at`
- `sources`: source IDs, canonical URLs, retrieval date, license, attribution
- `processing`: code commit, configuration, normalization/deduplication versions
- `splits`: file URI, record count, checksum, character/token counts
- `exclusions`: count and reason, without copying restricted text

Never place raw document text or credentials in a manifest.
