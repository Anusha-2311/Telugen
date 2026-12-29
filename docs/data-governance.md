# TELUGEN data governance and rights policy

**Scope:** Shared Telugu digital library and future private user collections  
**Status:** Required ingestion policy

## 1. Core rule

A book being freely readable online, appearing in a public catalogue, or being downloadable does not automatically grant TELUGEN the right to ingest, index, display, or redistribute its full text.

Every work and digital edition requires a documented rights decision before it enters the shared corpus.

## 2. Rights status

Use the following controlled values:

- verified_public_domain
- verified_open_license
- permission_granted
- private_user_upload
- review_required
- prohibited

Default status is review_required. Only verified public-domain, verified open-license, or permission-granted material may enter the shared library. Private user uploads must remain in a separate private collection with user-level access controls if that feature is implemented. Prohibited/review-required material must not be embedded or indexed.

## 3. Source-level review checklist

For every source/edition, record:
- canonical URL or archive identifier;
- publisher/rights holder and author/contributor where known;
- title, edition, publication year, translator/editor/illustrator where relevant;
- exact license or evidence for public-domain status;
- attribution and share-alike requirements;
- commercial-use and redistribution restrictions;
- retrieval date and file checksum;
- reviewer, decision date, decision rationale, and evidence URL.

Do not assume that a book's underlying text, a modern translation, editorial notes, illustrations, cover, typography, or a scanned edition all share the same rights status.

## 4. Discovery sources

Potential sources for discovery and rights-reviewed ingestion:

- **Telugu Wikisource:** some individual works are openly licensed or public domain. A Centre for Internet and Society article documents ten Telugu books re-released under CC BY-SA 3.0 in 2014. This is evidence for those identified works, not a blanket license for every Wikisource item.
- **Pustaka Nidhi:** useful as a discovery catalogue for Telugu scans sourced from Internet Archive and other collections. Its listing/free-reading status is not a reuse license. Inspect the individual item and source rights.
- **Internet Archive:** item-level metadata and rights statements must be reviewed; do not treat every item as reusable.
- **Direct permission:** obtain written permission from the rights holder and store its scope and conditions.

## 5. Indian copyright caution

Section 22 of India's Copyright Act gives the general term for published literary, dramatic, musical, and artistic works created/published during the author's lifetime as sixty years from the beginning of the calendar year following the author's death. The Act contains other sections and exceptions, including rules for joint authorship, anonymous/pseudonymous and posthumous works. A simple author-death-year calculation is not enough for every book or edition.

This document is an engineering policy, not legal advice. Ambiguous cases require review by a qualified copyright professional. Do not automatically infer public-domain status from age, scan availability, or a catalogue label.

## 6. Private collection boundary

If private uploads are introduced:
- authenticate users;
- store collection ownership and authorization in PostgreSQL;
- apply collection/user filters to every retrieval request;
- isolate private source files and vector points;
- prevent private chunks from entering the shared index;
- support deletion of source files, extracted text, metadata, and embeddings;
- do not use private uploads for model training or evaluation without separate explicit permission.

## 7. Storage and Git policy

- Preserve source files in controlled storage, not Git.
- Store extracted text and page renders under access control.
- Commit schemas, manifests, rights evidence links, synthetic fixtures, and transformation code only when redistribution is allowed.
- Do not commit copyrighted books, OCR dumps, private uploads, model weights, API keys, or database/vector-store storage.
- Keep checksums and immutable ingestion manifests so the retrieval index can be rebuilt and audited.

## 8. Ingestion release gate

A document may enter the shared corpus only if its source and edition are identifiable, a permitted rights status is documented, extraction is quality-reviewed, every chunk retains source/edition provenance, and indexing/deletion behaviour is traceable.
