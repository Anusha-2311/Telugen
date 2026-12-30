# TELUGEN catalogue and ingestion data contracts

**Status:** Initial implementation contract  
**Implementation:** `src/telugen/catalog/schemas.py` and `src/telugen/catalog/rights.py`

## Why the records are separate

TELUGEN models a literary work, a specific edition, and the digital source file as
separate objects. A title may have multiple editions; a digital file is evidence
for one edition and has its own checksum, retrieval provenance, and rights review.
This prevents a license or page citation from being incorrectly applied to every
edition of a work.

## Domain records

| Record | Responsibility | Key relationships |
|---|---|---|
| Author | Contributor identity, name variants, pen names, life dates | Referenced by Work.author_ids |
| Work | Intellectual work, canonical/alternate titles, language, subjects, genres | Has one or more Editions |
| Edition | Publisher/year/ISBN and edition-specific contributors | Belongs to one Work; references Sources |
| Source | Concrete PDF/EPUB/TXT/HTML asset, URI, checksum, storage key, retrieval date | Belongs to one Edition; carries RightsReview |
| RightsReview | Controlled rights decision and supporting evidence | Attached to Source |
| Collection | Shared or user-private corpus boundary | Owns indexed Chunks |
| Section | Book hierarchy: part, chapter, poem, story, appendix, etc. | Belongs to an Edition; may have a parent |
| Chunk | Retrieval passage with raw/normalized text and citation anchors | References Work, Edition, Source, Collection, and optional Section |
| IngestionJob | Auditable processing state and counters/errors | Processes one Source into one Collection |

## Validation and data rules

- Unknown rights default to `review_required`; this is a deny-by-default state.
- A shared collection accepts only `verified_public_domain`,
  `verified_open_license`, or `permission_granted`.
- Every approved rights decision requires an evidence URI, reviewer, and
  timezone-aware review timestamp. Open-license decisions also require the
  license name; permission grants require a recorded permission scope.
- `private_user_upload` is not a shared-corpus license. It is accepted only in
  a private collection whose owner matches the source owner.
- `prohibited` and `review_required` sources are rejected from all indexing.
- PDF page anchors are one-based page numbers for citations. Printed page labels
  remain separate strings because books may use Roman numerals, regional digits,
  or other numbering conventions.
- Raw extracted text and normalized text are stored separately. Normalization
  must not overwrite source text.
- Chunk checksums are SHA-256 lowercase hexadecimal digests of the UTF-8 raw
  chunk text. Recompute them after any content transformation.
- Timestamps must be timezone-aware. Store canonical timestamps in UTC.
- Pydantic contracts are persistence-neutral: SQLAlchemy and Qdrant adapters
  should map from these models rather than becoming the source of domain rules.

## Example: a minimal work record

    {
      "work_id": "work-001",
      "canonical_title": "వేయి పడగలు",
      "alternate_titles": ["Veyi Padagalu"],
      "author_ids": ["author-viswanatha"],
      "language_code": "te",
      "script_code": "Telu"
    }

This record describes the work only. Publication year, ISBN, publisher, file
checksum, source URL, and rights evidence belong to Edition or Source records.

## V1 boundary

The initial implementation covers data validation and rights admission only. It
does not yet create database tables, ingest files, extract PDF text, write
vectors, or provide access-control authentication. Those are later adapters and
services and must call the same domain rules.
