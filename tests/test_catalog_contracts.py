import pytest

from telugen.catalog.schemas import (
    Author,
    Chunk,
    Collection,
    CollectionVisibility,
    IngestionJob,
    IngestionStatus,
    RightsReview,
    RightsStatus,
    Work,
)


UTC_NOW = "2026-12-30T01:30:00+00:00"
HASH = "a" * 64


def test_work_keeps_work_metadata_separate_from_editions() -> None:
    work = Work(
        work_id="work-001",
        canonical_title="వేయి పడగలు",
        alternate_titles=["Veyi Padagalu"],
        author_ids=["author-viswanatha"],
    )

    assert work.language_code == "te"
    assert work.script_code == "Telu"
    assert work.author_ids == ["author-viswanatha"]


def test_author_rejects_impossible_life_dates() -> None:
    with pytest.raises(ValueError, match="death_year"):
        Author(
            author_id="author-001",
            display_name="Example Author",
            birth_year=1980,
            death_year=1970,
        )


def test_unknown_rights_default_to_review_required() -> None:
    review = RightsReview()
    assert review.status == RightsStatus.REVIEW_REQUIRED


def test_open_license_requires_evidence_and_reviewer() -> None:
    with pytest.raises(ValueError, match="rights_evidence_uri"):
        RightsReview(
            status=RightsStatus.VERIFIED_OPEN_LICENSE,
            license_name="CC BY 4.0",
        )


def test_private_collection_requires_owner() -> None:
    with pytest.raises(ValueError, match="owner_user_id"):
        Collection(
            collection_id="private-001",
            name="My library",
            slug="my-library",
            visibility=CollectionVisibility.PRIVATE,
        )


def test_chunk_rejects_reversed_pdf_page_range() -> None:
    with pytest.raises(ValueError, match="pdf_page_end"):
        Chunk(
            chunk_id="chunk-001",
            work_id="work-001",
            edition_id="edition-001",
            source_id="source-001",
            collection_id="collection-001",
            chunk_index=0,
            text_raw="మూల పాఠ్యం",
            text_normalized="మూల పాఠ్యం",
            pdf_page_start=12,
            pdf_page_end=10,
            normalization_policy_version="nfc-v1",
            parser_version="pymupdf-v1",
            content_sha256=HASH,
        )


def test_terminal_ingestion_job_requires_finish_timestamp() -> None:
    with pytest.raises(ValueError, match="finished_at"):
        IngestionJob(
            job_id="job-001",
            source_id="source-001",
            edition_id="edition-001",
            collection_id="collection-001",
            status=IngestionStatus.COMPLETED,
            created_at=UTC_NOW,
            started_at=UTC_NOW,
        )
