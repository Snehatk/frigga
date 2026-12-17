#!/usr/bin/env python3
"""Create a pre-filled verbatim response log template in evidence/responses/."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

import openpyxl


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def lookup_question(tc_id: str, root: Path) -> str:
    wb_path = root / "test-management" / "Test_Cases.xlsx"
    if not wb_path.is_file():
        return "<<FILL: Question asked to Code0>>"
    wb = openpyxl.load_workbook(wb_path, data_only=True)
    ws = wb["Test_Cases"]
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    id_col = headers.index("Test Case ID") + 1
    q_col = headers.index("Test Data / Question Asked") + 1
    for r in range(2, ws.max_row + 1):
        val = ws.cell(row=r, column=id_col).value
        if val and str(val).strip() == tc_id:
            q_val = ws.cell(row=r, column=q_col).value
            return str(q_val).strip() if q_val else "<<FILL: Question asked to Code0>>"
    return "<<FILL: Question asked to Code0>>"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a Markdown log file in evidence/responses/ for pasting a Code0 answer."
    )
    parser.add_argument("--id", required=True, help="Test Case ID (e.g., TC-XFL-001)")
    parser.add_argument("--run", default="RUN1", help="Run label (default: RUN1, e.g., RUN2, RUN3)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing response log file if present.")
    args = parser.parse_args()

    root = project_root()
    tc_id = args.id.strip().upper()
    run_id = args.run.strip().upper()
    out_dir = root / "evidence" / "responses"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{tc_id}_{run_id}_response.md"

    if out_file.exists() and not args.force:
        print(f"ERROR: Response log already exists: {out_file.relative_to(root).as_posix()} (pass --force to overwrite)", file=sys.stderr)
        return 1

    question = lookup_question(tc_id, root)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    content = f"""# Code0 Response Log — {tc_id} ({run_id})

> **Privacy Reminder:** Remove or redact any email addresses, tokens, organisation IDs, or personal file paths before pushing to GitHub.

- **Date/Time:** `{now_str}` (update if executed later)
- **Code0 Version:** `<<FILL: Code0 extension version>>`
- **Agent:** `<<FILL: Agent CLI name and version>>`
- **Response Time (s):** `<<FILL: seconds measured with stopwatch>>`
- **Accuracy Rating:** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated / N/A>>`

## Question

```text
{question}
```

## Response (Paste Verbatim Below)

```markdown
<<FILL: Paste the complete Code0 response here>>
```

## Verification Notes

- **Oracle / Command Run:** `<<FILL: command from ground-truth/answer_key.md>>`
- **Files / Lines Checked:** `<<FILL: file:line references verified>>`
- **Key Findings:** `<<FILL: Note any correct facts, missing details, wrong lines, or hallucinations>>`
"""
    out_file.write_text(content, encoding="utf-8")
    print(f"Created response log: {out_file.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
