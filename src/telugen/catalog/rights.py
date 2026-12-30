"""Rights-aware index admission rules for TELUGEN collections."""

from telugen.catalog.schemas import (
    Collection,
    CollectionVisibility,
    RightsStatus,
    Source,
)

ALLOWED_SHARED_RIGHTS_STATUSES = frozenset(
    {
        RightsStatus.VERIFIED_PUBLIC_DOMAIN,
        RightsStatus.VERIFIED_OPEN_LICENSE,
        RightsStatus.PERMISSION_GRANTED,
    }
)


class RightsGateError(ValueError):
    """Raised when a source is not eligible for the target collection."""


def validate_indexing_rights(source: Source, collection: Collection) -> None:
    """Raise RightsGateError unless source and collection satisfy the rights policy.

    Shared collections accept only evidence-backed public-domain, open-license,
    or permission-granted sources. Private-user uploads are restricted to the
    private collection owned by the same user. Review-required and prohibited
    sources are never admitted.
    """

    status = source.rights_review.status

    if collection.visibility == CollectionVisibility.SHARED:
        if status not in ALLOWED_SHARED_RIGHTS_STATUSES:
            raise RightsGateError(
                f"rights status '{status.value}' is not allowed in shared collections"
            )
        return

    if status != RightsStatus.PRIVATE_USER_UPLOAD:
        raise RightsGateError(
            "private collections accept only sources marked private_user_upload"
        )
    if not source.owner_user_id or source.owner_user_id != collection.owner_user_id:
        raise RightsGateError(
            "private source owner_user_id must match the collection owner_user_id"
        )
