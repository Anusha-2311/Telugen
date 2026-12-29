# TELUGEN corpus specification — V1

**Status:** Proposed contract for implementation  
**Target:** Telugu-script pretraining corpus

## 1. Purpose

Define a consistent, auditable representation for every document entering the TELUGEN corpus pipeline. The schema records both text and the information needed to establish provenance, rights, language/script composition, and processing history.

The corpus is a collection of documents, not an arbitrary count of scraped pages or model tokens. Reports must distinguish documents, records, characters, whitespace-delimited words, and tokenizer tokens.

## 2. Record lifecycle

1. **Raw snapshot:** retain source bytes/text and acquisition metadata in controlled storage. Do not edit this snapshot.
2. **Ingested record:** create a record with source identity, retrieval time, rights status, raw text, and document-group identity.
3. **Normalized record:** add normalized text and a normalization-policy version; never overwrite raw text.
4. **Filtered record:** record keep/exclude decision and reason codes.
5. **Curated dataset:** assign train/validation/test by document group before chunking; write an immutable manifest with checksums.
6. **Training examples:** derive chunks/token sequences from the assigned split. Never move chunks from the same source document into different splits.

## 3. Required metadata

The machine-readable contract is schemas/corpus-record.schema.json.

| Field | Meaning |
|---|---|
| record_id | Unique ID for this record |
| document_id | Stable identifier for the source document |
| document_group_id | Group used to prevent related records leaking across splits |
| source_id | ID from the source catalogue |
| text_raw | Text as obtained from the source after decoding, before TELUGEN normalization |
| text_normalized | Output of a named normalization policy |
| language | Language identification result: Telugu, English, mixed or undetermined |
| script | Script composition: Telugu, Latin, mixed or other |
| register | Register label, or unknown |
| region | Region only when reliable evidence exists; otherwise unknown |
| domain | Content domain such as literature, news, education or public information |
| source | URL/identifier, retrieval time, license and rights review status |
| processing | Pipeline version and normalization policy version |
| quality_flags | Machine- or reviewer-generated flags; flags must be documented |

Metadata labels are not ground truth merely because a classifier assigned them. Preserve confidence and annotation provenance when labels are inferred or manually assigned.

## 4. V1 inclusion policy

### Include for review
- Natural Telugu text written predominantly in Telugu script.
- Contemporary and older prose where rights and quality requirements are satisfied.
- Educational, informational, literary, news and other useful domains.
- Standard and colloquial constructions when they are authentic and source terms allow use.
- Telugu text containing occasional names, numbers, URLs or English technical terms, provided it remains within the measured V1 Telugu-script scope.

### Exclude or quarantine pending review
- Sources with unknown or incompatible usage rights.
- Private, confidential or sensitive personal content without an approved lawful basis.
- Empty, corrupt, badly decoded or mostly boilerplate records.
- Exact or near duplicates beyond the documented retention policy.
- Predominantly Romanized Telugu (reserved for V2).
- Predominantly Telugu-English code-mixed text (reserved for V3), unless intentionally included as a separately measured V1 diagnostic subset.
- Machine-translated or synthetic text unless provenance is explicit and a separate inclusion decision is approved.

Do not discard a complete record solely because it contains a small number of Latin-script entities. Measure script composition and make inclusion decisions with a documented rule.

## 5. Source and licensing policy

For each source, record its canonical URL, owner/publisher, retrieval date, exact license or terms, attribution requirements, commercial-use restrictions, redistribution restrictions, and review decision.

A dataset card's top-level license declaration does not automatically prove that every underlying source can be used or redistributed. Review source-level provenance and applicable terms. unknown or review_required rights status must not enter the training corpus.

## 6. Splitting and leakage prevention

- Deduplicate before final split assignment.
- Keep all chunks derived from one document in a single split.
- Group mirrored/reposted/related documents when feasible.
- Prefer source-aware or document-group-aware splits over random chunk-level splits.
- Fit tokenizer vocabulary on training text only.
- Do not inspect test-set results during tokenizer/model selection.
- Store split membership and file checksums in an immutable dataset manifest.

The exact split percentages should be selected after corpus inventory and size analysis; do not choose arbitrary percentages before understanding source structure.

## 7. Quality report requirements

Every dataset version must report:
- source count and source-level rights status;
- document and record counts;
- raw and normalized character counts;
- language and script composition;
- domain, register and known-region distribution;
- duplicate and near-duplicate rates;
- exclusions by reason;
- train/validation/test counts at document-group level;
- tokenizer token counts after a tokenizer version is fixed;
- manual audit findings and known limitations.

## 8. Data contract rule

Do not modify this schema silently after dataset collection begins. Propose schema changes with a version increment, migration notes, and tests. Keep raw snapshots immutable so transformations can be reproduced.
