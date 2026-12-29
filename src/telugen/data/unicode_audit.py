"""Unicode diagnostics for Telugu-script corpus text.

The audit is observational: it reports code points and character categories but
never changes the input. Script-block membership is not a language identifier.
"""

from __future__ import annotations

import unicodedata
from collections import Counter
from collections.abc import Callable
from dataclasses import asdict, dataclass

TELUGU_BLOCK_START = 0x0C00
TELUGU_BLOCK_END = 0x0C7F
REPLACEMENT_CHARACTER = "\uFFFD"


@dataclass(frozen=True, slots=True)
class CodePointOccurrence:
    """A compact, escaped description of a noteworthy code point."""

    index: int
    code_point: str
    escaped_character: str
    unicode_name: str
    general_category: str


@dataclass(frozen=True, slots=True)
class UnicodeAuditReport:
    """Summary of Unicode properties found in one text string."""

    unicode_database_version: str
    code_point_count: int
    utf8_byte_count: int
    whitespace_count: int
    telugu_block_codepoint_count: int
    telugu_letter_count: int
    telugu_mark_count: int
    latin_letter_count: int
    combining_mark_count: int
    control_character_count: int
    format_character_count: int
    unassigned_codepoint_count: int
    replacement_character_count: int
    category_counts: dict[str, int]
    control_character_examples: tuple[CodePointOccurrence, ...]
    format_character_examples: tuple[CodePointOccurrence, ...]
    unassigned_codepoint_examples: tuple[CodePointOccurrence, ...]
    has_telugu_block_content: bool

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-serializable representation."""
        return asdict(self)


def is_telugu_block_codepoint(character: str) -> bool:
    """Check whether one code point belongs to the Unicode Telugu block.

    Block membership does not establish that a character is a Telugu letter
    or that the surrounding text is Telugu.
    """
    if len(character) != 1:
        raise ValueError("character must contain exactly one Unicode code point")
    value = ord(character)
    return TELUGU_BLOCK_START <= value <= TELUGU_BLOCK_END


def _occurrence(index: int, character: str) -> CodePointOccurrence:
    category = unicodedata.category(character)
    return CodePointOccurrence(
        index=index,
        code_point=f"U+{ord(character):04X}",
        escaped_character=character.encode("unicode_escape").decode("ascii"),
        unicode_name=unicodedata.name(character, "<unnamed>"),
        general_category=category,
    )


def _examples(
    text: str,
    predicate: Callable[[str], bool],
    limit: int,
) -> tuple[CodePointOccurrence, ...]:
    return tuple(
        _occurrence(index, character)
        for index, character in enumerate(text)
        if predicate(character)
    )[:limit]


def audit_text(text: str, *, max_examples: int = 100) -> UnicodeAuditReport:
    """Inspect Unicode composition without modifying the input string.

    Counts are code-point counts, not grapheme-cluster, akshara, word, or
    language counts. Occurrence examples are capped to keep reports bounded.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if max_examples < 0:
        raise ValueError("max_examples must be non-negative")

    categories = Counter(unicodedata.category(character) for character in text)
    telugu_characters = [
        character for character in text if is_telugu_block_codepoint(character)
    ]
    telugu_letters = sum(
        unicodedata.category(character).startswith("L")
        for character in telugu_characters
    )
    telugu_marks = sum(
        unicodedata.category(character).startswith("M")
        for character in telugu_characters
    )
    latin_letters = sum(
        unicodedata.category(character).startswith("L")
        and "LATIN" in unicodedata.name(character, "")
        for character in text
    )

    def is_unexpected_control(character: str) -> bool:
        return (
            unicodedata.category(character) == "Cc"
            and character not in "\n\r\t"
        )

    def is_format_character(character: str) -> bool:
        return unicodedata.category(character) == "Cf"

    def is_unassigned(character: str) -> bool:
        return unicodedata.category(character) == "Cn"

    return UnicodeAuditReport(
        unicode_database_version=unicodedata.unidata_version,
        code_point_count=len(text),
        utf8_byte_count=len(text.encode("utf-8", errors="surrogatepass")),
        whitespace_count=sum(character.isspace() for character in text),
        telugu_block_codepoint_count=len(telugu_characters),
        telugu_letter_count=telugu_letters,
        telugu_mark_count=telugu_marks,
        latin_letter_count=latin_letters,
        combining_mark_count=sum(
            unicodedata.category(character).startswith("M") for character in text
        ),
        control_character_count=sum(is_unexpected_control(c) for c in text),
        format_character_count=sum(is_format_character(c) for c in text),
        unassigned_codepoint_count=sum(is_unassigned(c) for c in text),
        replacement_character_count=text.count(REPLACEMENT_CHARACTER),
        category_counts=dict(sorted(categories.items())),
        control_character_examples=_examples(
            text, is_unexpected_control, max_examples
        ),
        format_character_examples=_examples(
            text, is_format_character, max_examples
        ),
        unassigned_codepoint_examples=_examples(
            text, is_unassigned, max_examples
        ),
        has_telugu_block_content=bool(telugu_characters),
    )
