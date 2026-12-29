"""Typed data contracts for corpus records."""

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class CorpusRecord:
    """A text record with source-level provenance."""

    document_id: str
    text: str
    source_id: str
    license: str
    retrieved_at: str
    language: str = "te"
    script: str = "Telu"
    source_url: str | None = None
    quality_flags: tuple[str, ...] = field(default_factory=tuple)

    def validate(self) -> None:
        """Raise ValueError when required metadata or text is missing."""
        required = {
            "document_id": self.document_id,
            "text": self.text,
            "source_id": self.source_id,
            "license": self.license,
            "retrieved_at": self.retrieved_at,
        }
        missing = [key for key, value in required.items() if not value.strip()]
        if missing:
            raise ValueError(f"Missing required corpus fields: {', '.join(missing)}")
