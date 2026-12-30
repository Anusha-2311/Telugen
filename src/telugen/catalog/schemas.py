"""Pydantic contracts for TELUGEN's Telugu digital-library domain.

These models define metadata and provenance boundaries. They deliberately do not
represent SQLAlchemy tables or Qdrant payloads; persistence adapters can map these
stable domain contracts to their respective storage formats.
"""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, model_validator


class RightsStatus(str, Enum):
    """Controlled rights decisions for a source/edition."""

    VERIFIED_PUBLIC_DOMAIN = "verified_public_domain"
    VERIFIED_OPEN_LICENSE = "verified_open_license"
    PERMISSION_GRANTED = "permission_granted"
    PRIVATE_USER_UPLOAD = "private_user_upload"
    REVIEW_REQUIRED = "review_required"
    PROHIBITED = "prohibited"


class CollectionVisibility(str, Enum):
    SHARED = "shared"
    PRIVATE = "private"


class SectionType(str, Enum):
    FRONT_MATTER = "front_matter"
    PART = "part"
    CHAPTER = "chapter"
    POEM = "poem"
    STORY = "story"
    ESSAY = "essay"
    APPENDIX = "appendix"
    INDEX = "index"
    OTHER = "other"


class IngestionStatus(str, Enum):
    QUEUED = "queued"
    VALIDATING = "validating"
    EXTRACTING = "extracting"
    AUDITING = "auditing"
    CHUNKING = "chunking"
    INDEXING = "indexing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ContractModel(BaseModel):
    """Base configuration shared by all public data contracts."""

    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        validate_assignment=True,
    )


class Author(ContractModel):
    """An author or contributor identity, independent of any single edition."""

    author_id: str = Field(min_length=1, max_length=128)
    display_name: str = Field(min_length=1, max_length=300)
    alternate_names: list[str] = Field(default_factory=list)
    pen_names: list[str] = Field(default_factory=list)
    birth_year: int | None = Field(default=None, ge=1000, le=2100)
    death_year: int | None = Field(default=None, ge=1000, le=2100)
    biography: str | None = None
    metadata_source_ids: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_life_dates(self) -> Author:
        if (
            self.birth_year is not None
            and self.death_year is not None
            and self.death_year < self.birth_year
        ):
            raise ValueError("death_year cannot be earlier than birth_year")
        return self


class Work(ContractModel):
    """The intellectual work; editions and digital sources are separate records."""

    work_id: str = Field(min_length=1, max_length=128)
    canonical_title: str = Field(min_length=1, max_length=500)
    alternate_titles: list[str] = Field(default_factory=list)
    author_ids: list[str] = Field(default_factory=list)
    language_code: str = Field(default="te", min_length=2, max_length=16)
    script_code: str = Field(default="Telu", min_length=2, max_length=16)
    subjects: list[str] = Field(default_factory=list)
    genres: list[str] = Field(default_factory=list)
    description: str | None = None
    first_publication_year: int | None = Field(default=None, ge=1000, le=2100)
    metadata_source_ids: list[str] = Field(default_factory=list)


class Edition(ContractModel):
    """A particular published or digital edition of a work."""

    edition_id: str = Field(min_length=1, max_length=128)
    work_id: str = Field(min_length=1, max_length=128)
    publisher: str | None = Field(default=None, max_length=300)
    publication_year: int | None = Field(default=None, ge=1000, le=2100)
    isbn: str | None = Field(default=None, max_length=32)
    editor_names: list[str] = Field(default_factory=list)
    translator_names: list[str] = Field(default_factory=list)
    illustrator_names: list[str] = Field(default_factory=list)
    edition_description: str | None = None
    source_ids: list[str] = Field(default_factory=list)


class RightsReview(ContractModel):
    """Evidence-backed rights decision attached to a digital source."""

    status: RightsStatus = RightsStatus.REVIEW_REQUIRED
    license_name: str | None = Field(default=None, max_length=200)
    license_uri: str | None = Field(default=None, max_length=2048)
    attribution_text: str | None = None
    commercial_use_allowed: bool | None = None
    redistribution_allowed: bool | None = None
    permission_scope: str | None = None
    rights_evidence_uri: str | None = Field(default=None, max_length=2048)
    reviewed_by: str | None = Field(default=None, max_length=200)
    reviewed_at: datetime | None = None
    decision_rationale: str | None = None

    @model_validator(mode="after")
    def validate_approved_decisions(self) -> RightsReview:
        evidence_required = {
            RightsStatus.VERIFIED_PUBLIC_DOMAIN,
            RightsStatus.VERIFIED_OPEN_LICENSE,
            RightsStatus.PERMISSION_GRANTED,
        }
        if self.status in evidence_required:
            if not self.rights_evidence_uri:
                raise ValueError("approved rights status requires rights_evidence_uri")
            if not self.reviewed_by or self.reviewed_at is None:
                raise ValueError("approved rights status requires reviewer and reviewed_at")
        if self.status == RightsStatus.VERIFIED_OPEN_LICENSE and not self.license_name:
            raise ValueError("verified_open_license requires license_name")
        if self.status == RightsStatus.PERMISSION_GRANTED and not self.permission_scope:
            raise ValueError("permission_granted requires permission_scope")
        if self.reviewed_at is not None and self.reviewed_at.tzinfo is None:
            raise ValueError("reviewed_at must be timezone-aware")
        return self


class Source(ContractModel):
    """A concrete digital file or remote source for one edition."""

    source_id: str = Field(min_length=1, max_length=128)
    edition_id: str = Field(min_length=1, max_length=128)
    source_uri: str = Field(min_length=1, max_length=2048)
    retrieved_at: datetime
    file_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    media_type: str = Field(min_length=1, max_length=128)
    file_size_bytes: int = Field(gt=0)
    storage_key: str = Field(min_length=1, max_length=1024)
    rights_review: RightsReview = Field(default_factory=RightsReview)
    owner_user_id: str | None = Field(default=None, max_length=128)

    @model_validator(mode="after")
    def validate_retrieval_timestamp(self) -> Source:
        if self.retrieved_at.tzinfo is None or self.retrieved_at.utcoffset() is None:
            raise ValueError("retrieved_at must be timezone-aware")
        return self


class Collection(ContractModel):
    """A searchable corpus boundary, either shared or user-private."""

    collection_id: str = Field(min_length=1, max_length=128)
    name: str = Field(min_length=1, max_length=200)
    slug: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$", max_length=100)
    visibility: CollectionVisibility = CollectionVisibility.SHARED
    owner_user_id: str | None = Field(default=None, max_length=128)
    version: int = Field(default=1, ge=1)
    description: str | None = None

    @model_validator(mode="after")
    def validate_visibility_owner(self) -> Collection:
        if self.visibility == CollectionVisibility.PRIVATE and not self.owner_user_id:
            raise ValueError("private collection requires owner_user_id")
        return self


class Section(ContractModel):
    """A structural node such as a chapter, poem, story, or appendix."""

    section_id: str = Field(min_length=1, max_length=128)
    edition_id: str = Field(min_length=1, max_length=128)
    parent_section_id: str | None = Field(default=None, max_length=128)
    section_type: SectionType = SectionType.OTHER
    title: str | None = Field(default=None, max_length=500)
    order_index: int = Field(ge=0)
    section_path: list[str] = Field(default_factory=list)
    pdf_page_start: int | None = Field(default=None, ge=1)
    pdf_page_end: int | None = Field(default=None, ge=1)
    printed_page_start: str | None = Field(default=None, max_length=64)
    printed_page_end: str | None = Field(default=None, max_length=64)

    @model_validator(mode="after")
    def validate_page_range(self) -> Section:
        if (
            self.pdf_page_start is not None
            and self.pdf_page_end is not None
            and self.pdf_page_end < self.pdf_page_start
        ):
            raise ValueError("pdf_page_end cannot be earlier than pdf_page_start")
        return self


class Chunk(ContractModel):
    """A retrieval passage with canonical provenance and citation anchors."""

    chunk_id: str = Field(min_length=1, max_length=128)
    work_id: str = Field(min_length=1, max_length=128)
    edition_id: str = Field(min_length=1, max_length=128)
    source_id: str = Field(min_length=1, max_length=128)
    collection_id: str = Field(min_length=1, max_length=128)
    section_id: str | None = Field(default=None, max_length=128)
    chapter_title: str | None = Field(default=None, max_length=500)
    section_path: list[str] = Field(default_factory=list)
    chunk_index: int = Field(ge=0)
    text_raw: str = Field(min_length=1)
    text_normalized: str = Field(min_length=1)
    pdf_page_start: int | None = Field(default=None, ge=1)
    pdf_page_end: int | None = Field(default=None, ge=1)
    printed_page_start: str | None = Field(default=None, max_length=64)
    printed_page_end: str | None = Field(default=None, max_length=64)
    previous_chunk_id: str | None = Field(default=None, max_length=128)
    next_chunk_id: str | None = Field(default=None, max_length=128)
    language_code: str = Field(default="te", min_length=2, max_length=16)
    script_code: str = Field(default="Telu", min_length=2, max_length=16)
    normalization_policy_version: str = Field(min_length=1, max_length=64)
    parser_version: str = Field(min_length=1, max_length=64)
    content_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")

    @model_validator(mode="after")
    def validate_chunk_integrity(self) -> Chunk:
        if not self.text_raw.strip():
            raise ValueError("text_raw cannot be whitespace-only")
        if not self.text_normalized.strip():
            raise ValueError("text_normalized cannot be whitespace-only")
        if (
            self.pdf_page_start is not None
            and self.pdf_page_end is not None
            and self.pdf_page_end < self.pdf_page_start
        ):
            raise ValueError("pdf_page_end cannot be earlier than pdf_page_start")
        if self.previous_chunk_id == self.chunk_id or self.next_chunk_id == self.chunk_id:
            raise ValueError("a chunk cannot reference itself as a neighbour")
        return self


class IngestionJob(ContractModel):
    """Auditable lifecycle record for processing one source into one collection."""

    job_id: str = Field(min_length=1, max_length=128)
    source_id: str = Field(min_length=1, max_length=128)
    edition_id: str = Field(min_length=1, max_length=128)
    collection_id: str = Field(min_length=1, max_length=128)
    status: IngestionStatus = IngestionStatus.QUEUED
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    started_at: datetime | None = None
    finished_at: datetime | None = None
    pages_processed: int = Field(default=0, ge=0)
    chunks_created: int = Field(default=0, ge=0)
    error_code: str | None = Field(default=None, max_length=100)
    error_message: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def validate_lifecycle(self) -> IngestionJob:
        timestamps = [self.created_at, self.started_at, self.finished_at]
        for timestamp in timestamps:
            if timestamp is not None and (
                timestamp.tzinfo is None or timestamp.utcoffset() is None
            ):
                raise ValueError("ingestion job timestamps must be timezone-aware")
        terminal = {
            IngestionStatus.COMPLETED,
            IngestionStatus.FAILED,
            IngestionStatus.CANCELLED,
        }
        if self.status in terminal and self.finished_at is None:
            raise ValueError("terminal ingestion job status requires finished_at")
        if self.finished_at is not None and self.started_at is None:
            raise ValueError("finished ingestion job requires started_at")
        if self.started_at is not None and self.started_at < self.created_at:
            raise ValueError("started_at cannot be earlier than created_at")
        if self.finished_at is not None and self.started_at is not None:
            if self.finished_at < self.started_at:
                raise ValueError("finished_at cannot be earlier than started_at")
        if self.status == IngestionStatus.FAILED and not self.error_code:
            raise ValueError("failed ingestion job requires error_code")
        return self
