import pytest

from telugen.catalog import (
    Collection,
    CollectionVisibility,
    RightsGateError,
    RightsReview,
    RightsStatus,
    Source,
    validate_indexing_rights,
)


UTC_NOW = "2026-12-30T01:30:00+00:00"
HASH = "b" * 64


def make_source(
    status: RightsStatus,
    *,
    owner_user_id: str | None = None,
) -> Source:
    review_fields: dict[str, object] = {"status": status}
    if status in {
        RightsStatus.VERIFIED_PUBLIC_DOMAIN,
        RightsStatus.VERIFIED_OPEN_LICENSE,
        RightsStatus.PERMISSION_GRANTED,
    }:
        review_fields.update(
            {
                "license_name": "CC BY 4.0"
                if status == RightsStatus.VERIFIED_OPEN_LICENSE
                else None,
                "permission_scope": "Non-exclusive digitisation and indexing"
                if status == RightsStatus.PERMISSION_GRANTED
                else None,
                "rights_evidence_uri": "https://example.org/rights-evidence",
                "reviewed_by": "rights-reviewer",
                "reviewed_at": UTC_NOW,
            }
        )
    return Source(
        source_id="source-001",
        edition_id="edition-001",
        source_uri="https://example.org/book.pdf",
        retrieved_at=UTC_NOW,
        file_sha256=HASH,
        media_type="application/pdf",
        file_size_bytes=1024,
        storage_key="sources/source-001.pdf",
        rights_review=RightsReview(**review_fields),
        owner_user_id=owner_user_id,
    )


def test_verified_open_license_is_allowed_in_shared_collection() -> None:
    source = make_source(RightsStatus.VERIFIED_OPEN_LICENSE)
    collection = Collection(
        collection_id="shared-001",
        name="Telugu Library",
        slug="telugu-library",
        visibility=CollectionVisibility.SHARED,
    )

    validate_indexing_rights(source, collection)


@pytest.mark.parametrize(
    "status",
    [RightsStatus.REVIEW_REQUIRED, RightsStatus.PROHIBITED, RightsStatus.PRIVATE_USER_UPLOAD],
)
def test_non_shared_rights_statuses_are_rejected_from_shared_collection(
    status: RightsStatus,
) -> None:
    source = make_source(
        status,
        owner_user_id="user-001" if status == RightsStatus.PRIVATE_USER_UPLOAD else None,
    )
    collection = Collection(
        collection_id="shared-001",
        name="Telugu Library",
        slug="telugu-library",
    )

    with pytest.raises(RightsGateError):
        validate_indexing_rights(source, collection)


def test_private_upload_is_allowed_only_for_its_owner_collection() -> None:
    source = make_source(RightsStatus.PRIVATE_USER_UPLOAD, owner_user_id="user-001")
    collection = Collection(
        collection_id="private-001",
        name="Personal library",
        slug="personal-library",
        visibility=CollectionVisibility.PRIVATE,
        owner_user_id="user-001",
    )

    validate_indexing_rights(source, collection)


def test_private_upload_cannot_be_added_to_another_users_collection() -> None:
    source = make_source(RightsStatus.PRIVATE_USER_UPLOAD, owner_user_id="user-001")
    collection = Collection(
        collection_id="private-002",
        name="Another library",
        slug="another-library",
        visibility=CollectionVisibility.PRIVATE,
        owner_user_id="user-002",
    )

    with pytest.raises(RightsGateError, match="must match"):
        validate_indexing_rights(source, collection)
