"""Canonical catalogue and ingestion contracts for TELUGEN."""

from telugen.catalog.rights import (
    ALLOWED_SHARED_RIGHTS_STATUSES,
    RightsGateError,
    validate_indexing_rights,
)
from telugen.catalog.schemas import (
    Author,
    Chunk,
    Collection,
    CollectionVisibility,
    Edition,
    IngestionJob,
    IngestionStatus,
    RightsReview,
    RightsStatus,
    Section,
    SectionType,
    Source,
    Work,
)

__all__ = [
    "ALLOWED_SHARED_RIGHTS_STATUSES",
    "Author",
    "Chunk",
    "Collection",
    "CollectionVisibility",
    "Edition",
    "IngestionJob",
    "IngestionStatus",
    "RightsGateError",
    "RightsReview",
    "RightsStatus",
    "Section",
    "SectionType",
    "Source",
    "Work",
    "validate_indexing_rights",
]
