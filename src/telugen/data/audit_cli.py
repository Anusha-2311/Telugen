"""Command-line entry point for Telugu Unicode auditing."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from telugen.data.normalizer import normalize_text
from telugen.data.unicode_audit import audit_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="telugen-unicode-audit",
        description=(
            "Audit Unicode composition and conservative normalization "
            "of a UTF-8 text file."
        ),
    )
    parser.add_argument("input", type=Path, help="Input UTF-8 text file")
    parser.add_argument(
        "--json-output",
        type=Path,
        help="Write the audit report to this path instead of stdout",
    )
    parser.add_argument(
        "--normalized-output",
        type=Path,
        help="Optionally write normalized text to this path",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    input_path = args.input.resolve()
    output_paths = [
        path.resolve()
        for path in (args.json_output, args.normalized_output)
        if path is not None
    ]
    if input_path in output_paths:
        parser.error("output paths must not overwrite the input file")
    if len(output_paths) != len(set(output_paths)):
        parser.error("JSON and normalized-text outputs must use different paths")

    try:
        with args.input.open("r", encoding="utf-8", newline="") as input_file:
            raw_text = input_file.read()
    except (OSError, UnicodeError) as error:
        parser.error(f"could not read UTF-8 input: {error}")

    result = normalize_text(raw_text)
    report = {
        "input_path": str(args.input),
        "normalization": {
            "policy_version": result.policy_version,
            "changed": result.changed,
            "transformations_applied": list(result.transformations_applied),
        },
        "raw_audit": audit_text(result.raw_text).to_dict(),
        "normalized_audit": audit_text(result.normalized_text).to_dict(),
    }
    serialized = json.dumps(report, ensure_ascii=False, indent=2)

    if args.json_output:
        try:
            args.json_output.parent.mkdir(parents=True, exist_ok=True)
            with args.json_output.open(
                "w", encoding="utf-8", newline="\n"
            ) as report_file:
                report_file.write(serialized + "\n")
        except OSError as error:
            parser.error(f"could not write JSON report: {error}")
    else:
        print(serialized)

    if args.normalized_output:
        try:
            args.normalized_output.parent.mkdir(parents=True, exist_ok=True)
            with args.normalized_output.open(
                "w", encoding="utf-8", newline=""
            ) as normalized_file:
                normalized_file.write(result.normalized_text)
        except OSError as error:
            parser.error(f"could not write normalized text: {error}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
