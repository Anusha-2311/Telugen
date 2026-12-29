# TELUGEN Unicode and text-normalization policy

**Status:** Proposed V1 policy; requires validation against fixtures  
**Scope:** Telugu-script text preprocessing

## 1. Objectives

Normalization must improve consistency without erasing linguistic information. The original source text must remain recoverable.

## 2. Preserve raw input

- Store the decoded source text in text_raw.
- Store transformation output separately in text_normalized.
- Record the normalization-policy version and software version.
- Never overwrite the raw snapshot.
- Record counts and examples for every transformation.

## 3. Initial normalization rules

The following is the proposed baseline. Each rule must be tested on real Telugu examples and synthetic edge cases before large-scale execution.

1. Decode using an explicit encoding strategy; record decoding errors. Do not silently replace large amounts of invalid bytes.
2. Normalize line endings to LF in the processed representation.
3. Apply Unicode NFC and compare the result with the input. Preserve both forms and log changed records.
4. Normalize repeated horizontal whitespace only where it is safe to do so; preserve paragraph boundaries.
5. Remove or quarantine invalid control characters after inspection. Preserve tabs/newlines where structurally meaningful.
6. Do not strip ZWJ, ZWNJ, variation selectors, virama-related sequences, or other format characters globally. Inspect frequency and context first.
7. Do not apply NFKC, transliteration, stemming, suffix stripping, spell correction, or dialect-to-standard rewriting in V1.
8. Do not lowercase or otherwise case-transform Latin spans automatically; retain source text.

## 4. Grapheme and chunk boundaries

Unicode code points, rendered glyphs, grapheme clusters and linguistic aksharas are related but not identical concepts.

- Never split UTF-8 byte sequences or Unicode code points.
- Prefer paragraph and sentence boundaries when creating chunks.
- When a fallback character-level boundary is unavoidable, use a Unicode grapheme-cluster-aware implementation and test Telugu-specific sequences.
- Do not assume an extended grapheme cluster is always identical to a linguistic akshara.
- Tokenizer output must be decoded and round-trip tested against the normalized input.

## 5. Telugu-specific test fixtures

Build fixtures covering:
- Independent vowels and consonants.
- Consonants with dependent vowel signs (guninthalu).
- Virama and conjunct sequences.
- Chandrabindu/anusvara/visarga where present in corpus material.
- Telugu punctuation and danda-like marks where present.
- Digits, Latin names and embedded English technical terms.
- ZWJ/ZWNJ occurrences, if present in collected sources.
- Canonically equivalent input sequences where Unicode defines equivalence.
- Mixed line endings, repeated spaces and paragraph boundaries.

Fixtures should contain expected code-point sequences and expected normalized outputs. A reviewer who reads Telugu should inspect rendered output as well.

## 6. Acceptance criteria

The normalization implementation is not accepted until:
- Raw text is unchanged and recoverable.
- NFC behaviour is covered by unit tests.
- No tested Telugu orthographic sequence is unintentionally removed or rewritten.
- ZWJ/ZWNJ handling is explicit and tested.
- Paragraph boundaries are preserved.
- Character-level audit statistics are generated.
- Normalization is deterministic for a fixed code/version.

## 7. Important limitation

Unicode normalization does not solve spelling variation, dialect variation, morphological segmentation, or semantic equivalence. Those are separate corpus and tokenizer problems and must not be hidden inside a generic clean_text function.
