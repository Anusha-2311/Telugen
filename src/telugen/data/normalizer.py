"""Conservative, versioned normalization for V1 Telugu-script text."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass

NORMALIZATION_POLICY_VERSION = "telugen-v1-nfc-1"


@dataclass(frozen=True, slots=True)
class NormalizationResult:
    """Raw and normalized text plus an auditable transformation summary."""

    raw_text: str
    normalized_text: str
    policy_version: str
    transformations_applied: tuple[str, ...]

    @property
    def changed(self) -> bool:
        """Whether the normalized representation differs from the raw input."""
        return self.raw_text != self.normalized_text


def normalize_text(
    text: str,
    *,
    policy_version: str = NORMALIZATION_POLICY_VERSION,
) -> NormalizationResult:
    """Apply only conservative, documented text normalization.

    V1 policy:
    - Convert CRLF and CR line endings to LF.
    - Apply Unicode NFC.
    - Preserve whitespace, punctuation, spelling, suffixes, join controls,
      virama sequences, and Latin-script spans.

    The caller must retain raw_text separately. No stripping, stemming,
    spell correction, transliteration, NFKC conversion, or dialect rewriting
    is performed.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not policy_version.strip():
        raise ValueError("policy_version must be a non-empty string")

    transformations: list[str] = []
    normalized = text

    line_normalized = normalized.replace("\r\n", "\n").replace("\r", "\n")
    if line_normalized != normalized:
        transformations.append("line_endings_to_lf")
    normalized = line_normalized

    nfc_normalized = unicodedata.normalize("NFC", normalized)
    if nfc_normalized != normalized:
        transformations.append("unicode_nfc")
    normalized = nfc_normalized

    return NormalizationResult(
        raw_text=text,
        normalized_text=normalized,
        policy_version=policy_version,
        transformations_applied=tuple(transformations),
    )
