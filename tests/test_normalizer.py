import pytest

from telugen.data.normalizer import NORMALIZATION_POLICY_VERSION, normalize_text


def test_normalizer_preserves_telugu_orthographic_sequences() -> None:
    text = "అ ఆ ఇ ఈ కా కి కీ కు కూ క్ క్క త్ర"

    result = normalize_text(text)

    assert result.normalized_text == text
    assert result.raw_text == text
    assert not result.changed


def test_normalizer_converts_line_endings_and_preserves_paragraphs() -> None:
    text = "మొదటి పంక్తి\r\nరెండవ పంక్తి\r\rమూడవ పంక్తి"

    result = normalize_text(text)

    assert result.normalized_text == "మొదటి పంక్తి\nరెండవ పంక్తి\n\nమూడవ పంక్తి"
    assert "line_endings_to_lf" in result.transformations_applied


def test_normalizer_preserves_join_controls() -> None:
    text = "క్\u200cక మరియు క్\u200dక"

    result = normalize_text(text)

    assert result.normalized_text == text
    assert "\u200c" in result.normalized_text
    assert "\u200d" in result.normalized_text


def test_normalizer_preserves_spaces_and_punctuation() -> None:
    text = "  తెలుగు   వాక్యం!  "

    result = normalize_text(text)

    assert result.normalized_text == text


def test_normalizer_is_idempotent() -> None:
    first = normalize_text("తెలుగు\r\nభాష")
    second = normalize_text(first.normalized_text)

    assert second.normalized_text == first.normalized_text
    assert second.transformations_applied == ()


def test_normalizer_rejects_empty_policy_version() -> None:
    with pytest.raises(ValueError):
        normalize_text("తెలుగు", policy_version="  ")


def test_normalizer_requires_string_input() -> None:
    with pytest.raises(TypeError):
        normalize_text(None)  # type: ignore[arg-type]


def test_default_policy_version_is_explicit() -> None:
    result = normalize_text("తెలుగు")

    assert result.policy_version == NORMALIZATION_POLICY_VERSION


def test_nfc_normalization_is_applied_and_reported() -> None:
    result = normalize_text("e\u0301")

    assert result.normalized_text == "é"
    assert "unicode_nfc" in result.transformations_applied
