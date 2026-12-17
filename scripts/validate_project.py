#!/usr/bin/env python3
"""Validate structure, Excel rules, cross-references, links, and placeholders."""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

import openpyxl

TC_ID_RE = re.compile(r"^TC-[A-Z]{3}-\d{3}$")
ISSUE_ID_RE = re.compile(r"^(BUG|UX|FR|OBS)-\d{3}$")
EVIDENCE_EXECUTED_RE = re.compile(
    r"^(TC-[A-Z]{3}-\d{3}|(?:BUG|UX|FR|OBS)-\d{3})_(S\d{2}|RUN\d+|[a-z0-9-]+)_[a-z0-9-]+_\d{8}_\d{2}\.[a-z0-9]+$"
)
EVIDENCE_PLANNED_RE = re.compile(
    r"^(TC-[A-Z]{3}-\d{3}|(?:BUG|UX|FR|OBS)-\d{3})_(S\d{2}|RUN\d+|[a-z0-9-]+)_[a-z0-9-]+_(\d{8}|YYYYMMDD)_\d{2}\.[a-z0-9]+$"
)
FILL_RE = re.compile(r"<<FILL:[^>]*>>")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

ALLOWED_STATUS = {"Pass", "Fail", "Blocked", "Not Executed"}
ALLOWED_PRIORITY = {"High", "Medium", "Low"}
ALLOWED_ACCURACY = {"Accurate", "Partially Accurate", "Inaccurate", "Hallucinated", "N/A"}
ALLOWED_REGRESSION = {"Yes", "No"}
ALLOWED_ISSUE_TYPES = {"Defect", "Usability Improvement", "Feature Request", "Observation"}
ALLOWED_SEVERITY = {"Critical", "Major", "Minor", "Trivial"}
ALLOWED_REPRO = {"Always (e.g. 3/3)", "Intermittent", "Once", "Not Reproducible"}
ALLOWED_RETEST = {
    "Not Retested",
    "Still Reproducible",
    "Fixed – Verified",
    "Cannot Retest – No New Build",
}

REQUIRED_DIRS = [
    "docs",
    "docs/bug_reports",
    "test-management",
    "ground-truth",
    "evidence",
    "evidence/01_installation",
    "evidence/02_onboarding",
    "evidence/03_functional",
    "evidence/04_failed_tests",
    "evidence/05_bug_reproduction",
    "evidence/06_retesting",
    "evidence/07_recordings",
    "evidence/responses",
    "evidence/logs",
    "scripts",
]

REQUIRED_FILES = [
    "README.md",
    "CHANGES_FROM_PROMPT.md",
    ".gitignore",
    "scripts/requirements.txt",
    "scripts/build_workbooks.py",
    "scripts/build_ground_truth.py",
    "scripts/sync_coverage.py",
    "scripts/export_markdown.py",
    "scripts/new_response_log.py",
    "scripts/validate_project.py",
    "docs/Environment_Setup.md",
    "docs/Test_Plan.md",
    "docs/Execution_Guide.md",
    "docs/Test_Question_Bank.md",
    "docs/Test_Cases.md",
    "docs/Execution_Summary.md",
    "docs/Regression_Testing.md",
    "docs/Code0_Usage_Reflection.md",
    "docs/Final_Assessment_Report.md",
    "docs/bug_reports/README.md",
    "docs/bug_reports/BUG_REPORT_TEMPLATE.md",
    "docs/bug_reports/EXAMPLE_BUG_REPORT.md",
    "test-management/Test_Cases.xlsx",
    "test-management/Bug_Reports.xlsx",
    "test-management/Scenario_Coverage.xlsx",
    "ground-truth/README.md",
    "ground-truth/symbol_index.md",
    "ground-truth/import_graph.md",
    "ground-truth/answer_key.md",
    "evidence/README.md",
]


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def clean(val) -> str:
    return "" if val is None else str(val).strip()


def validate_markdown_links(root: Path, errors: list[str]) -> None:
    md_files = []
    for p in root.rglob("*.md"):
        rel = p.relative_to(root).as_posix()
        if rel.startswith("target-repo/") or rel.startswith(".git/"):
            continue
        md_files.append(p)

    for md_file in sorted(md_files):
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks before scanning Markdown links
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in MD_LINK_RE.finditer(stripped):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_no_anchor = target.split("#", 1)[0]
            if not target_no_anchor:
                continue
            if "<<FILL:" in target_no_anchor:
                continue
            resolved = (md_file.parent / target_no_anchor).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken relative link in {md_file.relative_to(root).as_posix()}: '{target}'"
                )


def collect_placeholders(root: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.startswith(("target-repo/", ".git/", "__pycache__/")):
            continue
        if p.suffix.lower() in {".md", ".yaml", ".yml", ".txt"}:
            text = p.read_text(encoding="utf-8", errors="ignore")
            hits = FILL_RE.findall(text)
            if hits:
                counts[rel] = len(hits)
        elif p.suffix.lower() == ".xlsx":
            wb = openpyxl.load_workbook(p, data_only=False)
            xlsx_hits = 0
            for ws in wb.worksheets:
                for row in ws.iter_rows(values_only=True):
                    for cell in row:
                        if isinstance(cell, str):
                            xlsx_hits += len(FILL_RE.findall(cell))
            if xlsx_hits:
                counts[rel] = xlsx_hits
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate QA project files, Excel workbooks, links, and placeholders."
    )
    parser.parse_args()

    root = project_root()
    errors: list[str] = []

    # 1. Required directories & files
    for d in REQUIRED_DIRS:
        if not (root / d).is_dir():
            errors.append(f"Missing directory: {d}")
    for f in REQUIRED_FILES:
        if not (root / f).is_file():
            errors.append(f"Missing file: {f}")

    for sub in REQUIRED_DIRS:
        if sub.startswith("evidence/") and sub.count("/") == 1:
            if not (root / sub / ".gitkeep").is_file():
                errors.append(f"Missing .gitkeep in {sub}")
            if not (root / sub / "README.md").is_file():
                errors.append(f"Missing README.md in {sub}")

    # 2. Load and validate workbooks
    tc_path = root / "test-management" / "Test_Cases.xlsx"
    bug_path = root / "test-management" / "Bug_Reports.xlsx"
    cov_path = root / "test-management" / "Scenario_Coverage.xlsx"

    tc_ids_seen: set[str] = set()
    issue_ids_seen: set[str] = set()
    fail_rows_needing_issue: list[tuple[str, str]] = []
    bug_links_to_check: list[tuple[str, str]] = []

    if bug_path.is_file():
        wb_bug = openpyxl.load_workbook(bug_path, data_only=False)
        for req_s in ["Issue_Log", "Example", "Severity_Guide", "Classification_Guide", "Field_Guide"]:
            if req_s not in wb_bug.sheetnames:
                errors.append(f"Bug_Reports.xlsx missing sheet '{req_s}'")
        if "Issue_Log" in wb_bug.sheetnames:
            ws_bug = wb_bug["Issue_Log"]
            bug_headers = [clean(ws_bug.cell(row=1, column=c).value) for c in range(1, ws_bug.max_column + 1)]
            b_idx = {h: i + 1 for i, h in enumerate(bug_headers) if h}
            for r in range(2, ws_bug.max_row + 1):
                iid = clean(ws_bug.cell(row=r, column=b_idx["Issue ID"]).value)
                if not iid:
                    continue
                if not ISSUE_ID_RE.match(iid):
                    errors.append(f"Bug_Reports.xlsx row {r}: invalid Issue ID '{iid}'")
                if iid in issue_ids_seen:
                    errors.append(f"Bug_Reports.xlsx row {r}: duplicate Issue ID '{iid}'")
                issue_ids_seen.add(iid)

                itype = clean(ws_bug.cell(row=r, column=b_idx["Issue Type"]).value)
                sev = clean(ws_bug.cell(row=r, column=b_idx["Severity"]).value)
                prio = clean(ws_bug.cell(row=r, column=b_idx["Priority"]).value)
                repro = clean(ws_bug.cell(row=r, column=b_idx["Reproducibility"]).value)
                retest = clean(ws_bug.cell(row=r, column=b_idx["Retest Status"]).value)
                linked_tc = clean(ws_bug.cell(row=r, column=b_idx["Linked Test Case"]).value)
                if itype not in ALLOWED_ISSUE_TYPES:
                    errors.append(f"Bug_Reports.xlsx {iid}: invalid Issue Type '{itype}'")
                if sev not in ALLOWED_SEVERITY:
                    errors.append(f"Bug_Reports.xlsx {iid}: invalid Severity '{sev}'")
                if prio not in ALLOWED_PRIORITY:
                    errors.append(f"Bug_Reports.xlsx {iid}: invalid Priority '{prio}'")
                if repro not in ALLOWED_REPRO:
                    errors.append(f"Bug_Reports.xlsx {iid}: invalid Reproducibility '{repro}'")
                if retest not in ALLOWED_RETEST:
                    errors.append(f"Bug_Reports.xlsx {iid}: invalid Retest Status '{retest}'")
                if not linked_tc:
                    errors.append(f"Bug_Reports.xlsx {iid}: missing Linked Test Case")
                else:
                    bug_links_to_check.append((iid, linked_tc))

    if tc_path.is_file():
        wb_tc = openpyxl.load_workbook(tc_path, data_only=False)
        for req_s in ["Test_Cases", "Summary", "Field_Guide"]:
            if req_s not in wb_tc.sheetnames:
                errors.append(f"Test_Cases.xlsx missing sheet '{req_s}'")
        if "Test_Cases" in wb_tc.sheetnames:
            ws_tc = wb_tc["Test_Cases"]
            expected_cols = [
                "Test Case ID",
                "Test Scenario",
                "Module",
                "Preconditions",
                "Test Steps",
                "Test Data / Question Asked",
                "Expected Result",
                "Actual Result",
                "Status",
                "Priority",
                "Remarks",
                "Evidence Reference",
                "Answer Key Ref",
                "Accuracy Rating",
                "Linked Issue ID",
                "Regression",
                "Executed By",
                "Executed On",
                "Code0 Version",
                "Agent CLI Used",
            ]
            actual_cols = [clean(ws_tc.cell(row=1, column=c).value) for c in range(1, len(expected_cols) + 1)]
            if actual_cols != expected_cols:
                errors.append(f"Test_Cases.xlsx header mismatch: {actual_cols}")
            else:
                t_idx = {h: i + 1 for i, h in enumerate(expected_cols)}
                non_empty_required = [
                    "Test Case ID",
                    "Test Scenario",
                    "Module",
                    "Preconditions",
                    "Test Steps",
                    "Test Data / Question Asked",
                    "Expected Result",
                    "Status",
                    "Priority",
                    "Remarks",
                    "Evidence Reference",
                    "Answer Key Ref",
                    "Regression",
                ]
                for r in range(2, ws_tc.max_row + 1):
                    tid = clean(ws_tc.cell(row=r, column=t_idx["Test Case ID"]).value)
                    if not tid:
                        continue
                    if not TC_ID_RE.match(tid):
                        errors.append(f"Test_Cases.xlsx row {r}: invalid ID '{tid}'")
                    if tid in tc_ids_seen:
                        errors.append(f"Test_Cases.xlsx row {r}: duplicate ID '{tid}'")
                    tc_ids_seen.add(tid)

                    for col_name in non_empty_required:
                        if not clean(ws_tc.cell(row=r, column=t_idx[col_name]).value):
                            errors.append(f"Test_Cases.xlsx {tid}: required column '{col_name}' is empty")

                    status = clean(ws_tc.cell(row=r, column=t_idx["Status"]).value)
                    prio = clean(ws_tc.cell(row=r, column=t_idx["Priority"]).value)
                    acc = clean(ws_tc.cell(row=r, column=t_idx["Accuracy Rating"]).value)
                    reg = clean(ws_tc.cell(row=r, column=t_idx["Regression"]).value)
                    actual_res = clean(ws_tc.cell(row=r, column=t_idx["Actual Result"]).value)
                    ev_ref = clean(ws_tc.cell(row=r, column=t_idx["Evidence Reference"]).value)
                    linked_issue = clean(ws_tc.cell(row=r, column=t_idx["Linked Issue ID"]).value)

                    if status not in ALLOWED_STATUS:
                        errors.append(f"Test_Cases.xlsx {tid}: invalid Status '{status}'")
                    if prio not in ALLOWED_PRIORITY:
                        errors.append(f"Test_Cases.xlsx {tid}: invalid Priority '{prio}'")
                    if acc and acc not in ALLOWED_ACCURACY:
                        errors.append(f"Test_Cases.xlsx {tid}: invalid Accuracy Rating '{acc}'")
                    if reg not in ALLOWED_REGRESSION:
                        errors.append(f"Test_Cases.xlsx {tid}: invalid Regression '{reg}'")

                    ev_name = Path(ev_ref).name
                    if status in {"Pass", "Fail"}:
                        if not actual_res:
                            errors.append(f"Test_Cases.xlsx {tid}: Status is {status} but Actual Result is empty")
                        if not ev_ref or not (root / ev_ref).is_file():
                            errors.append(f"Test_Cases.xlsx {tid}: Status is {status} but Evidence file missing: '{ev_ref}'")
                        if not EVIDENCE_EXECUTED_RE.match(ev_name):
                            errors.append(f"Test_Cases.xlsx {tid}: Evidence filename violates naming convention: '{ev_name}'")
                    else:
                        if ev_ref and not EVIDENCE_PLANNED_RE.match(ev_name):
                            errors.append(f"Test_Cases.xlsx {tid}: Planned evidence filename violates naming convention: '{ev_name}'")

                    if status == "Fail":
                        if not linked_issue:
                            errors.append(f"Test_Cases.xlsx {tid}: Status is Fail but Linked Issue ID is empty")
                        else:
                            fail_rows_needing_issue.append((tid, linked_issue))

                if len(tc_ids_seen) < 30:
                    errors.append(f"Test_Cases.xlsx has {len(tc_ids_seen)} test cases (minimum 30 required)")

    for tid, linked_issue in fail_rows_needing_issue:
        for part in [x.strip() for x in linked_issue.split(",") if x.strip()]:
            if part not in issue_ids_seen:
                errors.append(f"Test_Cases.xlsx {tid}: Linked Issue ID '{part}' not found in Bug_Reports.xlsx")

    for iid, linked_tc in bug_links_to_check:
        for part in [x.strip() for x in linked_tc.split(",") if x.strip()]:
            if part not in tc_ids_seen:
                errors.append(f"Bug_Reports.xlsx {iid}: Linked Test Case '{part}' not found in Test_Cases.xlsx")

    if cov_path.is_file():
        wb_cov = openpyxl.load_workbook(cov_path, data_only=False)
        for req_s in ["Coverage_Matrix", "Assignment_Traceability", "Field_Guide"]:
            if req_s not in wb_cov.sheetnames:
                errors.append(f"Scenario_Coverage.xlsx missing sheet '{req_s}'")
        if "Coverage_Matrix" in wb_cov.sheetnames:
            ws_cov = wb_cov["Coverage_Matrix"]
            mapped_ids: set[str] = set()
            for r in range(2, ws_cov.max_row + 1):
                mod_val = clean(ws_cov.cell(row=r, column=1).value)
                if not mod_val or mod_val.upper() == "TOTAL":
                    continue
                ids_str = clean(ws_cov.cell(row=r, column=3).value)
                for tid in [x.strip() for x in ids_str.split(",") if x.strip()]:
                    mapped_ids.add(tid)
            missing_in_cov = sorted(tc_ids_seen - mapped_ids)
            orphan_in_cov = sorted(mapped_ids - tc_ids_seen)
            if missing_in_cov:
                errors.append(f"Scenario_Coverage.xlsx missing test cases: {missing_in_cov}")
            if orphan_in_cov:
                errors.append(f"Scenario_Coverage.xlsx has unknown test case IDs: {orphan_in_cov}")

    # 3. Markdown relative links
    validate_markdown_links(root, errors)

    # 4. Placeholder report (informational)
    placeholders = collect_placeholders(root)
    print("=== Remaining <<FILL: ...>> Placeholders (Info) ===")
    if not placeholders:
        print("None remaining.")
    else:
        for rel, count in placeholders.items():
            print(f"  {rel}: {count}")
    print("")

    if errors:
        print("=== VALIDATION ERRORS ===")
        for err in errors:
            print(f"  - {err}")
        print(f"\nRESULT: FAIL ({len(errors)} error(s))")
        return 1

    print(f"RESULT: PASS (0 errors; {len(tc_ids_seen)} test cases validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
