#!/usr/bin/env python3
"""Export test-management/Test_Cases.xlsx into GitHub-readable docs/Test_Cases.md."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import openpyxl


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def clean_cell(val) -> str:
    if val is None:
        return ""
    return str(val).strip()


def md_escape_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export Test_Cases.xlsx into docs/Test_Cases.md."
    )
    parser.parse_args()

    root = project_root()
    tc_path = root / "test-management" / "Test_Cases.xlsx"
    out_path = root / "docs" / "Test_Cases.md"

    if not tc_path.is_file():
        print(f"ERROR: Missing workbook: {tc_path}", file=sys.stderr)
        return 1

    wb = openpyxl.load_workbook(tc_path, data_only=True)
    ws = wb["Test_Cases"]

    headers = [clean_cell(ws.cell(row=1, column=c).value) for c in range(1, ws.max_column + 1)]
    rows: list[dict[str, str]] = []
    for r in range(2, ws.max_row + 1):
        tc_id = clean_cell(ws.cell(row=r, column=1).value)
        if not tc_id:
            continue
        item = {headers[c - 1]: clean_cell(ws.cell(row=r, column=c).value) for c in range(1, len(headers) + 1)}
        rows.append(item)

    lines: list[str] = [
        "# Test Cases — Code0 (`frigga.code0`)",
        "",
        "Generated from [`test-management/Test_Cases.xlsx`](../test-management/Test_Cases.xlsx) via `scripts/export_markdown.py`.",
        "",
        f"- **Total Test Cases:** `{len(rows)}`",
        "",
        "## Summary Table",
        "",
        "| ID | Scenario | Module | Priority | Status |",
        "| --- | --- | --- | --- | --- |",
    ]

    for tc in rows:
        lines.append(
            f"| [`{tc['Test Case ID']}`](#{tc['Test Case ID'].lower()}) | "
            f"{md_escape_cell(tc['Test Scenario'])} | "
            f"{md_escape_cell(tc['Module'])} | "
            f"{md_escape_cell(tc['Priority'])} | "
            f"{md_escape_cell(tc['Status'])} |"
        )

    lines.extend(["", "## Detailed Test Cases", ""])

    for tc in rows:
        tid = tc["Test Case ID"]
        lines.append(f"### {tid} — {tc['Test Scenario']}")
        lines.append("")
        lines.append(f"- **Module:** {tc['Module']}")
        lines.append(f"- **Priority:** {tc['Priority']}")
        lines.append(f"- **Status:** {tc['Status']}")
        lines.append(f"- **Regression:** {tc['Regression']}")
        lines.append(f"- **Answer Key Ref:** {tc['Answer Key Ref'] or 'N/A'}")
        lines.append(f"- **Preconditions:** {tc['Preconditions']}")
        lines.append("- **Test Steps:**")
        for step_line in tc["Test Steps"].splitlines():
            lines.append(f"  {step_line}")
        lines.append(f"- **Test Data / Question Asked:** `{tc['Test Data / Question Asked']}`")
        lines.append(f"- **Expected Result:** {tc['Expected Result']}")
        lines.append(f"- **Actual Result:** {tc['Actual Result'] or '_(Not executed yet)_'}")
        lines.append(f"- **Accuracy Rating:** {tc['Accuracy Rating'] or '_(Pending)_'}")
        lines.append(f"- **Evidence Reference:** `{tc['Evidence Reference']}`")
        lines.append(f"- **Linked Issue ID:** {tc['Linked Issue ID'] or 'None'}")
        lines.append(f"- **Remarks:** {tc['Remarks']}")
        lines.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Exported {len(rows)} test cases to {out_path.relative_to(root).as_posix()}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
