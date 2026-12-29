import pytest

from telugen.data.schema import CorpusRecord


def test_valid_corpus_record_passes_validation() -> None:
    record = CorpusRecord(
        document_id="doc-001", text="తెలుగు భాష", source_id="source-001",
        license="CC-BY-4.0", retrieved_at="2026-12-29",
    )
    record.validate()


def test_empty_text_is_rejected() -> None:
    record = CorpusRecord(
        document_id="doc-001", text=" ", source_id="source-001",
        license="CC-BY-4.0", retrieved_at="2026-12-29",
    )
    with pytest.raises(ValueError, match="text"):
        record.validate()


def test_missing_provenance_is_rejected() -> None:
    record = CorpusRecord(
        document_id="doc-001", text="తెలుగు", source_id="",
        license="CC-BY-4.0", retrieved_at="2026-12-29",
    )
    with pytest.raises(ValueError, match="source_id"):
        record.validate()
