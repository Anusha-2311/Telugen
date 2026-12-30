# TELUGEN Telugu library corpus specification

**Status:** V1 contract  
**Purpose:** Rights-aware book catalogue and retrievable passage corpus

The canonical Pydantic contracts are implemented in
`src/telugen/catalog/schemas.py`. See
[catalog and ingestion data contracts](catalog-data-contracts.md) for the
authoritative field-level model and validation rules. The older
`CorpusRecord` utility in `telugen.data.schema` remains only for compatibility
with the Unicode audit pipeline; it is not the library catalogue model.

## 1. Record levels

Do not model a library as a single flat collection of text files. Separate:

1. **Work:** the intellectual work (title, author, subjects, alternate titles).
2. **Edition:** a particular publication or digital edition (publisher, year, ISBN, editor/translator).
3. **Source:** where the digital file came from (URL/archive ID, retrieval date, checksum, license evidence).
4. **Section:** part, chapter, poem/story, subheading, appendix, page.
5. **Chunk:** a bounded passage for retrieval, linked to a section and page anchor.

A work may have several editions. A scan or transcription may differ between editions; citations must identify the edition actually indexed.

## 2. Work and author metadata

Recommended fields:
- work_id, title, alternate_titles, author_ids, language, script;
- subjects, genres, description, first_publication_year (if verified);
- author name variants and pen names where source-backed;
- source/annotation provenance for metadata values.

## 3. Edition and rights metadata

Recommended fields:
- edition_id, work_id, publisher, publication_year, ISBN;
- editor, translator, illustrator, edition_description;
- source_id, file_sha256, media_type, retrieved_at;
- rights_status, license_name, license_uri, attribution_text;
- commercial_use_allowed, redistribution_allowed, rights_reviewed_at, rights_evidence_url.

Unknown fields must remain null/unknown, not be guessed. Rights status defaults to review_required.

## 4. Chunk metadata

Each chunk must retain:
- chunk_id, work_id, edition_id, source_id;
- collection_id, section_id, chapter_title, section_path;
- chunk_index, text_raw, text_normalized;
- pdf_page_start, pdf_page_end;
- printed_page_start, printed_page_end;
- language, script, normalization_policy_version, parser_version;
- content checksum and previous/next chunk references.

PDF page index and printed page labels are distinct. Store both where possible; do not fabricate either.

## 5. V1 inclusion rules

Include for rights review:
- Telugu books and literary works with identifiable work/edition/source;
- prose, poetry, essays, biographies, literary criticism and reference works;
- text extracted from digital editions with page/chapter structure where available;
- occasional English names, numbers or technical terms inside Telugu passages.

Quarantine/exclude:
- rights status unknown or prohibited;
- corrupted/empty extraction;
- scans with no usable text layer until OCR is reviewed;
- duplicate editions or mirrored copies unless edition-level distinctions are meaningful;
- books with missing source provenance;
- private uploads from shared collections.

## 6. Chunking contract

Chunk by document structure first and embedding-token budget second.

Initial experiment:
- target 350–450 tokens under the selected embedding tokenizer;
- overlap 50–70 tokens as a starting point;
- do not cross chapter/poem boundaries just to fill a chunk;
- preserve paragraph/stanza boundaries whenever possible;
- store page ranges and previous/next chunk references.

Tune these settings with retrieval evaluation, not intuition alone.

## 7. Dataset manifest

Each immutable collection build should record collection ID/version; included work/edition IDs; source URL, rights status, license evidence and checksum; parser/normalizer/chunker versions; excluded items/reasons; chunk count, character/token counts, page-anchor coverage; embedding model ID/revision and vector dimensions; and Qdrant collection/index version.

A manifest describes what was indexed; it does not itself grant rights to the underlying content.
