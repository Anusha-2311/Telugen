# TELUGEN Unicode and text-normalization policy

**Status:** Proposed V1 policy; requires validation against book-extraction fixtures  
**Scope:** Telugu book ingestion for RAG

## Objectives

Normalize only what is necessary for reliable indexing while preserving the source passage needed for display and citation. Normalization must not rewrite the language.

## Preserve source text

- Retain immutable source files and extracted raw text.
- Store normalized text as a separate derived field.
- Record normalization-policy and parser versions.
- Keep source checksum and page/section anchors.
- Log before/after statistics and changed-record counts.

## Initial transformations

1. Decode using an explicit encoding and report decoding errors.
2. Normalize CRLF/CR line endings to LF in the processed representation.
3. Apply Unicode NFC and record whether the value changed.
4. Preserve paragraph boundaries and meaningful whitespace.
5. Quarantine invalid control characters after audit; do not silently discard them.
6. Do not globally strip ZWJ, ZWNJ, variation selectors, virama-related sequences or other format characters.
7. Do not apply NFKC, transliteration, stemming, suffix stripping, spell correction, or dialect rewriting in V1.
8. Preserve punctuation and Latin-script spans.

## Chunk boundaries

Prefer book structure, paragraphs, and stanzas. Never split UTF-8 bytes or Unicode code points. Use a grapheme-aware boundary algorithm if a fallback character boundary is unavoidable, and test Telugu sequences. An extended grapheme cluster is not necessarily identical to a linguistic akshara.

## Acceptance criteria

- Raw extracted text remains recoverable.
- NFC and line-ending rules are deterministic.
- Telugu vowel signs, virama sequences, conjuncts and join controls survive tests.
- Paragraph and page/section anchors remain available.
- Normalization audit statistics are generated for each ingestion batch.

Unicode normalization does not solve spelling variation, dialect variation, morphological equivalence, or retrieval quality. Those are separate corpus and search problems.
