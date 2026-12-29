import pytest

from telugen.data.unicode_audit import audit_text, is_telugu_block_codepoint


def test_audit_counts_telugu_letters_and_marks() -> None:
    report = audit_text("క కా కి కీ కు కూ")

    assert report.has_telugu_block_content
    assert report.telugu_letter_count >= 6
    assert report.telugu_mark_count >= 5


def test_audit_reports_latin_spans_without_calling_them_telugu() -> None:
    report = audit_text("తెలుగు AI model")

    assert report.has_telugu_block_content
    assert report.latin_letter_count == len("AImodel")


def test_audit_reports_join_controls_without_removing_them() -> None:
    text = "క్\u200cక క్\u200dక"
    report = audit_text(text)

    assert report.format_character_count == 2
    code_points = {item.code_point for item in report.format_character_examples}
    assert code_points == {"U+200C", "U+200D"}


def test_audit_reports_unexpected_controls_and_replacement_characters() -> None:
    report = audit_text("తెలుగు\x00 వాక్యం\uFFFD")

    assert report.control_character_count == 1
    assert report.replacement_character_count == 1
    assert report.control_character_examples[0].code_point == "U+0000"


def test_audit_does_not_count_newlines_as_unexpected_controls() -> None:
    report = audit_text("మొదటి పంక్తి\nరెండవ పంక్తి\t")

    assert report.control_character_count == 0
    assert report.whitespace_count >= 4


def test_examples_are_bounded() -> None:
    report = audit_text("\x00\x01\x02", max_examples=2)

    assert report.control_character_count == 3
    assert len(report.control_character_examples) == 2


def test_negative_example_limit_is_rejected() -> None:
    with pytest.raises(ValueError):
        audit_text("తెలుగు", max_examples=-1)


def test_telugu_block_check_requires_one_codepoint() -> None:
    assert is_telugu_block_codepoint("క")
    assert not is_telugu_block_codepoint("A")
    with pytest.raises(ValueError):
        is_telugu_block_codepoint("తెలుగు")
