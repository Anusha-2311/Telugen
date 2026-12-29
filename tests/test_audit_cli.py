import json
import sys

import pytest

from telugen.data.audit_cli import main


def test_cli_preserves_input_and_reports_original_line_endings(
    tmp_path, monkeypatch
) -> None:
    source = tmp_path / "source.txt"
    report_path = tmp_path / "report.json"
    normalized_path = tmp_path / "normalized.txt"
    original_bytes = "మొదటి పంక్తి\r\nరెండవ పంక్తి\r".encode()
    source.write_bytes(original_bytes)

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "telugen-unicode-audit",
            str(source),
            "--json-output",
            str(report_path),
            "--normalized-output",
            str(normalized_path),
        ],
    )

    assert main() == 0
    assert source.read_bytes() == original_bytes
    assert normalized_path.read_text(encoding="utf-8") == (
        "మొదటి పంక్తి\nరెండవ పంక్తి\n"
    )
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["normalization"]["transformations_applied"] == [
        "line_endings_to_lf"
    ]


def test_cli_refuses_to_overwrite_input(tmp_path, monkeypatch) -> None:
    source = tmp_path / "source.txt"
    source.write_text("తెలుగు", encoding="utf-8")
    monkeypatch.setattr(
        sys,
        "argv",
        ["telugen-unicode-audit", str(source), "--normalized-output", str(source)],
    )

    with pytest.raises(SystemExit):
        main()
