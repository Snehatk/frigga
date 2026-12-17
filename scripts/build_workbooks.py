#!/usr/bin/env python3
"""Build Test_Cases.xlsx, Bug_Reports.xlsx, and Scenario_Coverage.xlsx with openpyxl."""

from __future__ import annotations

import argparse
import math
import sys
from collections import OrderedDict
from pathlib import Path

import openpyxl
import yaml
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HEADER_FILL = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
SUBHEADER_FILL = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
ZEBRA_FILL = PatternFill(start_color="F7F9FC", end_color="F7F9FC", fill_type="solid")
TOTAL_FILL = PatternFill(start_color="E9EDF4", end_color="E9EDF4", fill_type="solid")

STATUS_FILLS = {
    "Pass": PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid"),
    "Fail": PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid"),
    "Blocked": PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid"),
    "Not Executed": PatternFill(start_color="EDEDED", end_color="EDEDED", fill_type="solid"),
}

STATUS_FONTS = {
    "Pass": Font(name="Calibri", size=10, bold=True, color="006100"),
    "Fail": Font(name="Calibri", size=10, bold=True, color="9C0006"),
    "Blocked": Font(name="Calibri", size=10, bold=True, color="9C6500"),
    "Not Executed": Font(name="Calibri", size=10, color="595959"),
}

HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=10, color="111111")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="111111")

THIN_SIDE = Side(border_style="thin", color="D0D7DE")
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

WRAP_TOP = Alignment(horizontal="left", vertical="top", wrap_text=True)
CENTER_TOP = Alignment(horizontal="center", vertical="top", wrap_text=True)
HEADER_ALIGN = Alignment(horizontal="center", vertical="center", wrap_text=True)


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def style_header_row(ws, widths: list[int], freeze_cell: str = "A2") -> None:
    ws.freeze_panes = freeze_cell
    max_col = len(widths)
    ws.auto_filter.ref = f"A1:{get_column_letter(max_col)}1"
    ws.row_dimensions[1].height = 28
    for idx, width in enumerate(widths, start=1):
        cell = ws.cell(row=1, column=idx)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = CELL_BORDER
        ws.column_dimensions[get_column_letter(idx)].width = width


def estimate_row_height(values: list, widths: list[int], min_height: int = 22) -> int:
    max_lines = 1
    for val, col_w in zip(values, widths):
        if val is None:
            continue
        text = str(val)
        if not text:
            continue
        usable_w = max(8, col_w - 3)
        lines = 0
        for part in text.splitlines() or [""]:
            lines += max(1, math.ceil(len(part) / usable_w))
        max_lines = max(max_lines, lines)
    return max(min_height, min(220, max_lines * 15 + 6))


def add_dropdown(ws, formula_or_range: str, col_letter: str, start_row: int = 2, end_row: int = 501) -> None:
    dv = DataValidation(type="list", formula1=formula_or_range, allow_blank=True)
    dv.errorStyle = "warning"
    dv.errorTitle = "Invalid Selection"
    dv.error = "Please select a valid value from the dropdown list."
    ws.add_data_validation(dv)
    dv.add(f"{col_letter}{start_row}:{col_letter}{end_row}")


def add_status_conditional_formatting(ws, col_letter: str, start_row: int = 2, end_row: int = 501) -> None:
    cell_range = f"{col_letter}{start_row}:{col_letter}{end_row}"
    for label, fill in STATUS_FILLS.items():
        font = STATUS_FONTS[label]
        rule = CellIsRule(operator="equal", formula=[f'"{label}"'], fill=fill, font=font)
        ws.conditional_formatting.add(cell_range, rule)


def build_test_cases_workbook(out_path: Path, data: dict) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Test_Cases"

    headers = [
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
    widths = [15, 34, 28, 34, 46, 38, 46, 36, 15, 11, 32, 44, 14, 18, 15, 12, 16, 14, 15, 18]
    ws.append(headers)
    style_header_row(ws, widths)

    test_cases = data["test_cases"]
    modules = data["modules"]

    for row_idx, tc in enumerate(test_cases, start=2):
        acc_default = "N/A" if tc["ak_ref"] == "N/A" else ""
        row_values = [
            tc["id"],
            tc["scenario"],
            tc["module"],
            tc["preconditions"],
            tc["steps"],
            tc["question"],
            tc["expected"],
            "",  # Actual Result strictly empty
            "Not Executed",
            tc["priority"],
            tc["remarks"],
            tc["evidence_ref"],
            tc["ak_ref"],
            acc_default,
            "",
            tc["regression"],
            "",
            "",
            "",
            "",
        ]
        ws.append(row_values)
        ws.row_dimensions[row_idx].height = estimate_row_height(row_values, widths, min_height=28)
        for col_idx in range(1, len(headers) + 1):
            c = ws.cell(row=row_idx, column=col_idx)
            c.font = BOLD_FONT if col_idx == 1 else BODY_FONT
            c.border = CELL_BORDER
            c.alignment = CENTER_TOP if col_idx in (1, 9, 10, 13, 14, 16) else WRAP_TOP
            if row_idx % 2 == 1:
                c.fill = ZEBRA_FILL
        ws.cell(row=row_idx, column=9).fill = STATUS_FILLS["Not Executed"]
        ws.cell(row=row_idx, column=9).font = STATUS_FONTS["Not Executed"]

    # Data validations across 500 editable rows (2..501)
    add_dropdown(ws, "=Field_Guide!$D$2:$D$16", "C")
    add_dropdown(ws, '"Pass,Fail,Blocked,Not Executed"', "I")
    add_dropdown(ws, '"High,Medium,Low"', "J")
    add_dropdown(ws, '"Accurate,Partially Accurate,Inaccurate,Hallucinated,N/A"', "N")
    add_dropdown(ws, '"Yes,No"', "P")
    add_status_conditional_formatting(ws, "I")

    # Summary sheet
    ws_sum = wb.create_sheet("Summary")
    ws_sum.append(["Code0 QA Test Execution Summary", "", "", "", "", "", "", ""])
    ws_sum.merge_cells("A1:H1")
    ws_sum["A1"].font = Font(name="Calibri", size=13, bold=True, color="FFFFFF")
    ws_sum["A1"].fill = HEADER_FILL
    ws_sum["A1"].alignment = HEADER_ALIGN
    ws_sum.row_dimensions[1].height = 30

    ws_sum.append(["Overall Metric", "Formula / Count", "Notes", "", "", "", "", ""])
    for c_idx in range(1, 4):
        c = ws_sum.cell(row=2, column=c_idx)
        c.font = BOLD_FONT
        c.fill = SUBHEADER_FILL
        c.border = CELL_BORDER

    # Row 3: Total Test Cases -> B3
    # Row 4: Not Executed -> B4
    # Row 5: Executed -> B5
    # Row 6: Passed -> B6
    # Row 7: Failed -> B7
    # Row 8: Blocked -> B8
    # Row 9: Execution % -> B9
    # Row 10: Pass Rate % -> B10
    overall_rows = [
        ("Total Test Cases", '=COUNTA(Test_Cases!A2:A501)', "Counts all non-empty Test Case IDs"),
        ("Not Executed", '=COUNTIF(Test_Cases!I2:I501,"Not Executed")', "Remaining tests to run"),
        ("Executed", '=B6+B7+B8', "Passed + Failed + Blocked"),
        ("Passed", '=COUNTIF(Test_Cases!I2:I501,"Pass")', "Tests meeting all expected criteria"),
        ("Failed", '=COUNTIF(Test_Cases!I2:I501,"Fail")', "Each Fail must link to an Issue ID"),
        ("Blocked", '=COUNTIF(Test_Cases!I2:I501,"Blocked")', "Cannot run due to missing prerequisite"),
        ("Execution %", '=IFERROR(B5/B3,0)', "Executed / Total"),
        ("Pass Rate %", '=IFERROR(B6/B5,0)', "Passed / Executed"),
    ]
    for idx, (label, formula, note) in enumerate(overall_rows, start=3):
        ws_sum.cell(row=idx, column=1, value=label).font = BOLD_FONT
        val_cell = ws_sum.cell(row=idx, column=2, value=formula)
        val_cell.font = BODY_FONT
        if "%" in label:
            val_cell.number_format = "0.0%"
        ws_sum.cell(row=idx, column=3, value=note).font = BODY_FONT
        for c_idx in range(1, 4):
            c = ws_sum.cell(row=idx, column=c_idx)
            c.border = CELL_BORDER
            c.alignment = WRAP_TOP

    # Module breakdown starting row 12
    mod_headers = [
        "Module",
        "Total",
        "Executed",
        "Passed",
        "Failed",
        "Blocked",
        "Not Executed",
        "Pass Rate %",
    ]
    for c_idx, h in enumerate(mod_headers, start=1):
        c = ws_sum.cell(row=12, column=c_idx, value=h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = HEADER_ALIGN
        c.border = CELL_BORDER
    ws_sum.row_dimensions[12].height = 24

    for offset, mod in enumerate(modules):
        r = 13 + offset
        ws_sum.cell(row=r, column=1, value=mod).font = BODY_FONT
        ws_sum.cell(row=r, column=2, value=f'=COUNTIF(Test_Cases!C$2:C$501,A{r})')
        ws_sum.cell(row=r, column=3, value=f'=D{r}+E{r}+F{r}')
        ws_sum.cell(row=r, column=4, value=f'=COUNTIFS(Test_Cases!C$2:C$501,A{r},Test_Cases!I$2:I$501,"Pass")')
        ws_sum.cell(row=r, column=5, value=f'=COUNTIFS(Test_Cases!C$2:C$501,A{r},Test_Cases!I$2:I$501,"Fail")')
        ws_sum.cell(row=r, column=6, value=f'=COUNTIFS(Test_Cases!C$2:C$501,A{r},Test_Cases!I$2:I$501,"Blocked")')
        ws_sum.cell(row=r, column=7, value=f'=COUNTIFS(Test_Cases!C$2:C$501,A{r},Test_Cases!I$2:I$501,"Not Executed")')
        pct = ws_sum.cell(row=r, column=8, value=f'=IFERROR(D{r}/C{r},0)')
        pct.number_format = "0.0%"
        for c_idx in range(1, 9):
            c = ws_sum.cell(row=r, column=c_idx)
            c.border = CELL_BORDER
            if c_idx > 1:
                c.alignment = CENTER_TOP
                c.font = BODY_FONT
            else:
                c.alignment = WRAP_TOP

    tot_r = 13 + len(modules)
    ws_sum.cell(row=tot_r, column=1, value="TOTAL").font = BOLD_FONT
    for c_idx in range(2, 8):
        col_l = get_column_letter(c_idx)
        c = ws_sum.cell(row=tot_r, column=c_idx, value=f"=SUM({col_l}13:{col_l}{tot_r - 1})")
        c.font = BOLD_FONT
        c.alignment = CENTER_TOP
    tot_pct = ws_sum.cell(row=tot_r, column=8, value=f"=IFERROR(D{tot_r}/C{tot_r},0)")
    tot_pct.font = BOLD_FONT
    tot_pct.number_format = "0.0%"
    tot_pct.alignment = CENTER_TOP
    for c_idx in range(1, 9):
        ws_sum.cell(row=tot_r, column=c_idx).fill = TOTAL_FILL
        ws_sum.cell(row=tot_r, column=c_idx).border = CELL_BORDER

    sum_widths = [34, 16, 36, 12, 12, 12, 14, 14]
    for idx, w in enumerate(sum_widths, start=1):
        ws_sum.column_dimensions[get_column_letter(idx)].width = w

    # Field_Guide sheet (also holds Modules reference list in D2:D16 for DataValidation)
    ws_fg = wb.create_sheet("Field_Guide")
    fg_headers = ["Column Name", "Purpose & How to Fill", "Example", "Allowed Modules (Dropdown Source)"]
    fg_widths = [26, 56, 34, 34]
    ws_fg.append(fg_headers)
    style_header_row(ws_fg, fg_widths)

    field_docs = [
        ("Test Case ID", "Unique identifier formatted as TC-<MODULE>-<NNN>.", "TC-FUN-001"),
        ("Test Scenario", "Short summary of what is being tested.", "Explain Session.request() step by step"),
        ("Module", "One of the 15 functional or quality areas from the dropdown.", "Function investigation"),
        ("Preconditions", "Exact state required before starting Step 1.", "Signed in, fork indexed, CLI active"),
        ("Test Steps", "Numbered single-action steps to run manually.", "1. Open chat... 2. Ask..."),
        ("Test Data / Question Asked", "Exact prompt pasted into Code0, or input data.", '"Explain Session.request()..."'),
        ("Expected Result", "Checkable result grounded in docs or source code.", "Names Request -> prepare_request -> send"),
        ("Actual Result", "Leave empty until executed. Write what you really saw.", "Returned all 4 steps and cited lines 623-651"),
        ("Status", "Not Executed until run; then Pass, Fail, or Blocked.", "Not Executed"),
        ("Priority", "High (blocker/core accuracy), Medium, or Low.", "High"),
        ("Remarks", "Helpful notes, response time, or non-determinism note.", "Response took 8.4s"),
        ("Evidence Reference", "Relative path to screenshot or response file.", "evidence/03_functional/TC-FUN-001_...png"),
        ("Answer Key Ref", "Cross-reference to ground-truth/answer_key.md.", "AK-06"),
        ("Accuracy Rating", "Accurate, Partially Accurate, Inaccurate, Hallucinated, or N/A.", "Accurate"),
        ("Linked Issue ID", "Issue ID from Bug_Reports.xlsx if Status is Fail or UX noted.", "BUG-001"),
        ("Regression", "Yes if part of the 12-case regression suite; else No.", "Yes"),
        ("Executed By", "Tester name or initials.", "Rakshita"),
        ("Executed On", "Date executed (YYYY-MM-DD).", "2026-12-18"),
        ("Code0 Version", "Installed frigga.code0 version shown in VS Code.", "1.1.9"),
        ("Agent CLI Used", "Agent selected in chat header and its version.", "claude 1.x / codex 0.x"),
    ]
    for idx, (col_n, desc, ex) in enumerate(field_docs, start=2):
        mod_val = modules[idx - 2] if idx - 2 < len(modules) else ""
        ws_fg.append([col_n, desc, ex, mod_val])
        ws_fg.row_dimensions[idx].height = 24
        for c_idx in range(1, 5):
            c = ws_fg.cell(row=idx, column=c_idx)
            c.font = BOLD_FONT if c_idx == 1 else BODY_FONT
            c.alignment = WRAP_TOP
            c.border = CELL_BORDER

    # Rubric & Blocked guidance below row 23
    rubric_start = len(field_docs) + 3
    ws_fg.cell(row=rubric_start, column=1, value="Accuracy Rating Rubric").font = BOLD_FONT
    rubric_rows = [
        ("Accurate", "All key facts match the ground-truth source code and no non-existent symbols are cited."),
        ("Partially Accurate", "Main idea is right, but at least one detail, line range, or secondary fact is wrong or missing."),
        ("Inaccurate", "The main claim contradicts the verified source code."),
        ("Hallucinated", "Refers to files, classes, functions, or parameters that do not exist in the repository."),
        ("N/A", "Used for installation, UI, or error tests that do not evaluate code-answer accuracy."),
        ("When to choose Blocked vs Fail", "Choose Blocked when a prerequisite prevents running the test (for example only 1 CLI is available for TC-CON-004). Choose Fail when the test ran and Code0 failed the expected result."),
    ]
    for offset, (k, v) in enumerate(rubric_rows, start=1):
        r = rubric_start + offset
        ws_fg.cell(row=r, column=1, value=k).font = BOLD_FONT
        ws_fg.cell(row=r, column=2, value=v).font = BODY_FONT
        ws_fg.cell(row=r, column=1).border = CELL_BORDER
        ws_fg.cell(row=r, column=2).border = CELL_BORDER
        ws_fg.cell(row=r, column=1).alignment = WRAP_TOP
        ws_fg.cell(row=r, column=2).alignment = WRAP_TOP
        ws_fg.row_dimensions[r].height = 28

    wb.save(out_path)


def build_bug_reports_workbook(out_path: Path) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Issue_Log"

    headers = [
        "Issue ID",
        "Issue Type",
        "Title",
        "Description",
        "Environment",
        "Preconditions",
        "Reproduction Steps",
        "Expected Result",
        "Actual Result",
        "Severity",
        "Priority",
        "Reproducibility",
        "Repro Count",
        "Linked Test Case",
        "Evidence",
        "Reported On",
        "Retest Status",
        "Retest Date",
        "Retest Evidence",
        "Detailed Report",
    ]
    widths = [14, 22, 32, 42, 34, 30, 44, 36, 36, 13, 12, 22, 13, 16, 36, 14, 26, 14, 34, 32]
    ws.append(headers)
    style_header_row(ws, widths)

    # Empty apart from headers; attach validations on rows 2..501
    add_dropdown(ws, '"Defect,Usability Improvement,Feature Request,Observation"', "B")
    add_dropdown(ws, '"Critical,Major,Minor,Trivial"', "J")
    add_dropdown(ws, '"High,Medium,Low"', "K")
    add_dropdown(ws, '"Always (e.g. 3/3),Intermittent,Once,Not Reproducible"', "L")
    add_dropdown(ws, '"Not Retested,Still Reproducible,Fixed – Verified,Cannot Retest – No New Build"', "Q")

    # Example sheet (1 clearly labelled example row)
    ws_ex = wb.create_sheet("Example")
    ws_ex.append(headers)
    style_header_row(ws_ex, widths)
    ex_row = [
        "EXAMPLE – NOT A REAL BUG (BUG-000)",
        "Defect",
        "EXAMPLE – NOT A REAL BUG: Code0 states Session is defined in api.py across 3/3 runs",
        "When asked where Session is defined, Code0 answered src/requests/api.py instead of src/requests/sessions.py.",
        "Windows 11; VS Code 1.95.0; Code0 1.1.9; CLI example 1.0; requests commit 76dfda3d",
        "Fork indexed in Code0 and chat open on clean thread.",
        "1. Open CodeZero chat.\n2. Ask: \"Where is the Session class defined?\"\n3. Repeat 3 times.",
        "States Session is defined in src/requests/sessions.py:395 (verified with git grep -n \"class Session\").",
        "Claimed Session is defined in src/requests/api.py in 3 of 3 attempts.",
        "Major",
        "High",
        "Always (e.g. 3/3)",
        "3/3",
        "TC-FUP-003",
        "evidence/05_bug_reproduction/EXAMPLE_BUG-000.png",
        "2026-12-18",
        "Not Retested",
        "",
        "",
        "docs/bug_reports/EXAMPLE_BUG_REPORT.md",
    ]
    ws_ex.append(ex_row)
    ws_ex.row_dimensions[2].height = estimate_row_height(ex_row, widths, min_height=36)
    for c_idx in range(1, len(headers) + 1):
        c = ws_ex.cell(row=2, column=c_idx)
        c.font = BOLD_FONT if c_idx in (1, 3) else BODY_FONT
        c.alignment = WRAP_TOP
        c.border = CELL_BORDER
        c.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")

    # Severity_Guide
    ws_sev = wb.create_sheet("Severity_Guide")
    ws_sev.append(["Severity", "Definition (Plain English)", "Code0-Specific Example"])
    style_header_row(ws_sev, [16, 48, 56])
    sev_rows = [
        ("Critical", "Blocks core testing or causes crash/data loss with no workaround.", "VS Code crashes whenever Code0 starts indexing a repository, or sign-in loop blocks all access."),
        ("Major", "Core documented feature fails or returns verified wrong source facts repeatedly.", "Code0 states a wrong file location for a function, verified against source, and reproduced >= 2/3 times."),
        ("Minor", "Small functional flaw or UI glitch that does not block understanding.", "A formatting glitch breaks a Markdown code block in chat, while the facts are still readable."),
        ("Trivial", "Cosmetic text typo or minor alignment issue.", "A tooltip shows a harmless spelling typo in a settings label."),
    ]
    for r_idx, row in enumerate(sev_rows, start=2):
        ws_sev.append(list(row))
        ws_sev.row_dimensions[r_idx].height = 34
        for c_idx in range(1, 4):
            c = ws_sev.cell(row=r_idx, column=c_idx)
            c.font = BOLD_FONT if c_idx == 1 else BODY_FONT
            c.alignment = WRAP_TOP
            c.border = CELL_BORDER

    # Classification_Guide
    ws_cls = wb.create_sheet("Classification_Guide")
    ws_cls.append(["Issue Type", "Prefix", "When to Use This Classification", "Required Rule / Evidence"])
    style_header_row(ws_cls, [24, 12, 52, 52])
    cls_rows = [
        ("Defect", "BUG-NNN", "Code0 behaves against its documentation or verified source code and reproduces reliably.", "For AI accuracy bugs: must be verified via source/grep AND reproduced >= 2/3 runs. Attach screenshot/video, response .md, and Output log."),
        ("Usability Improvement", "UX-NNN", "Feature works as documented, but workflow or UI is confusing, slow to find, or awkward.", "Describe the friction clearly and suggest a practical improvement."),
        ("Feature Request", "FR-NNN", "Capability is missing and was never documented or promised on the Marketplace page.", "Do not log unpromised features as Defects (for example clickable links if undocumented)."),
        ("Observation", "OBS-NNN", "Unexpected behaviour seen once that could not be reproduced across at least 3 attempts.", "Record honestly with repro count (e.g., 1/3), but do not inflate it into a BUG."),
    ]
    for r_idx, row in enumerate(cls_rows, start=2):
        ws_cls.append(list(row))
        ws_cls.row_dimensions[r_idx].height = 42
        for c_idx in range(1, 5):
            c = ws_cls.cell(row=r_idx, column=c_idx)
            c.font = BOLD_FONT if c_idx <= 2 else BODY_FONT
            c.alignment = WRAP_TOP
            c.border = CELL_BORDER

    # Field_Guide
    ws_fg = wb.create_sheet("Field_Guide")
    ws_fg.append(["Column Name", "Explanation"])
    style_header_row(ws_fg, [24, 72])
    fg_rows = [
        ("Issue ID", "Sequential ID matching Issue Type: BUG-001, UX-001, FR-001, or OBS-001."),
        ("Issue Type", "Defect, Usability Improvement, Feature Request, or Observation."),
        ("Title", "Short, specific summary naming what failed and where."),
        ("Description", "Clear context explaining the problem and impact."),
        ("Environment", "OS, VS Code version, Code0 version, CLI + version, and fork commit SHA."),
        ("Preconditions", "State required before step 1."),
        ("Reproduction Steps", "Exact numbered steps so another engineer can reproduce it."),
        ("Expected Result", "Based on Marketplace docs or ground-truth source code."),
        ("Actual Result", "What actually happened across attempts."),
        ("Severity", "Technical impact: Critical, Major, Minor, or Trivial."),
        ("Priority", "Fix urgency: High, Medium, or Low."),
        ("Reproducibility", "Always (e.g. 3/3), Intermittent, Once, or Not Reproducible."),
        ("Repro Count", "Observed count out of attempts, such as 3/3 or 2/3."),
        ("Linked Test Case", "Test Case ID from Test_Cases.xlsx that uncovered the issue."),
        ("Evidence", "Paths to screenshots, recordings, response log, and Output log."),
        ("Reported On", "Date logged (YYYY-MM-DD)."),
        ("Retest Status", "Not Retested, Still Reproducible, Fixed – Verified, or Cannot Retest – No New Build."),
        ("Retest Date", "Date of retest attempt."),
        ("Retest Evidence", "Path to retest screenshot in evidence/06_retesting/."),
        ("Detailed Report", "Path to individual Markdown file, e.g., docs/bug_reports/BUG-001.md."),
    ]
    for r_idx, row in enumerate(fg_rows, start=2):
        ws_fg.append(list(row))
        ws_fg.row_dimensions[r_idx].height = 24
        for c_idx in range(1, 3):
            c = ws_fg.cell(row=r_idx, column=c_idx)
            c.font = BOLD_FONT if c_idx == 1 else BODY_FONT
            c.alignment = WRAP_TOP
            c.border = CELL_BORDER

    wb.save(out_path)


def build_scenario_coverage_workbook(out_path: Path, data: dict) -> None:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Coverage_Matrix"

    headers = [
        "Feature/Module",
        "Test Scenario",
        "Test Case IDs",
        "Total",
        "Executed",
        "Passed",
        "Failed",
        "Blocked",
        "Not Executed",
        "Execution Coverage %",
        "Pass Rate %",
    ]
    widths = [30, 40, 28, 10, 11, 10, 10, 10, 14, 20, 14]
    ws.append(headers)
    style_header_row(ws, widths)

    # Group scenarios per module cleanly while preserving all 44 IDs
    grouped: OrderedDict[str, list[dict]] = OrderedDict()
    for mod in data["modules"]:
        grouped[mod] = []
    for tc in data["test_cases"]:
        grouped[tc["module"]].append(tc)

    # Create one concise coverage row per test case or logical module-scenario group.
    # Grouping by module + scenario summary (one row per TC or module group):
    # Section 6.3 says "one row per module and scenario". Using each test case's scenario
    # (or grouping repeated scenarios? All 44 scenarios are distinct!) ensures 1-to-1 clarity
    # OR grouping by module with scenario list. Actually, having 1 row per scenario (44 rows)
    # makes every Test Case ID and scenario traceable without losing granularity, AND sync_coverage.py
    # stays exact! Let's check: wait—44 rows is super clean and matches "one row per module and scenario".
    row_idx = 2
    for mod, tcs in grouped.items():
        for tc in tcs:
            vals = [
                mod,
                tc["scenario"],
                tc["id"],
                1,
                f"=F{row_idx}+G{row_idx}+H{row_idx}",
                0,
                0,
                0,
                f"=D{row_idx}-E{row_idx}",
                f"=IFERROR(E{row_idx}/D{row_idx},0)",
                f"=IFERROR(F{row_idx}/E{row_idx},0)",
            ]
            ws.append(vals)
            ws.row_dimensions[row_idx].height = 24
            for c_idx in range(1, len(headers) + 1):
                c = ws.cell(row=row_idx, column=c_idx)
                c.font = BODY_FONT
                c.border = CELL_BORDER
                c.alignment = CENTER_TOP if c_idx >= 4 else WRAP_TOP
                if row_idx % 2 == 1:
                    c.fill = ZEBRA_FILL
            ws.cell(row=row_idx, column=10).number_format = "0.0%"
            ws.cell(row=row_idx, column=11).number_format = "0.0%"
            row_idx += 1

    # Totals row
    last_data_row = row_idx - 1
    tot_row = row_idx
    ws.cell(row=tot_row, column=1, value="TOTAL").font = BOLD_FONT
    ws.cell(row=tot_row, column=2, value="All 15 Modules / Scenarios").font = BOLD_FONT
    ws.cell(row=tot_row, column=3, value=f"{len(data['test_cases'])} Test Cases").font = BOLD_FONT
    for c_idx in range(4, 10):
        col_l = get_column_letter(c_idx)
        c = ws.cell(row=tot_row, column=c_idx, value=f"=SUM({col_l}2:{col_l}{last_data_row})")
        c.font = BOLD_FONT
        c.alignment = CENTER_TOP
    cov_pct = ws.cell(row=tot_row, column=10, value=f"=IFERROR(E{tot_row}/D{tot_row},0)")
    cov_pct.font = BOLD_FONT
    cov_pct.number_format = "0.0%"
    cov_pct.alignment = CENTER_TOP
    pass_pct = ws.cell(row=tot_row, column=11, value=f"=IFERROR(F{tot_row}/E{tot_row},0)")
    pass_pct.font = BOLD_FONT
    pass_pct.number_format = "0.0%"
    pass_pct.alignment = CENTER_TOP
    for c_idx in range(1, len(headers) + 1):
        ws.cell(row=tot_row, column=c_idx).fill = TOTAL_FILL
        ws.cell(row=tot_row, column=c_idx).border = CELL_BORDER
    ws.row_dimensions[tot_row].height = 24

    # Sheet 2: Assignment_Traceability (15 requirements from Section 6.3)
    ws_tr = wb.create_sheet("Assignment_Traceability")
    tr_headers = ["#", "Assignment Requirement", "Deliverable File(s)", "Covering Test Case IDs"]
    tr_widths = [6, 40, 48, 36]
    ws_tr.append(tr_headers)
    style_header_row(ws_tr, tr_widths)

    trace_rows = [
        (1, "Installation and onboarding", "docs/Environment_Setup.md, docs/Execution_Guide.md, evidence/01_installation/, evidence/02_onboarding/", "TC-INS-001, TC-INS-002, TC-INS-003, TC-ONB-001, TC-ONB-002, TC-ONB-003, TC-ONB-004, TC-ONB-005"),
        (2, "Environment configuration", "docs/Environment_Setup.md, docs/Execution_Guide.md", "TC-CFG-001, TC-CFG-002"),
        (3, "Repository exploration", "ground-truth/symbol_index.md, ground-truth/import_graph.md, evidence/03_functional/", "TC-REP-001, TC-REP-002, TC-REP-003"),
        (4, "File and function investigation", "ground-truth/answer_key.md, docs/Test_Question_Bank.md, evidence/responses/", "TC-FIL-001, TC-FIL-002, TC-FUN-001, TC-FUN-002, TC-FUN-003, TC-FUN-004"),
        (5, "Cross-file and module investigation", "ground-truth/answer_key.md, docs/Test_Question_Bank.md, evidence/responses/", "TC-XFL-001, TC-XFL-002, TC-XFL-003, TC-XFL-004"),
        (6, "Dependency and relationship investigation", "ground-truth/import_graph.md, ground-truth/answer_key.md", "TC-DEP-001, TC-DEP-002, TC-DEP-003"),
        (7, "Repeated and follow-up questions", "docs/Test_Question_Bank.md, evidence/responses/", "TC-FUP-001, TC-FUP-002, TC-FUP-003, TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004"),
        (8, "Response consistency and source-code accuracy", "ground-truth/answer_key.md, test-management/Test_Cases.xlsx", "TC-ACC-001, TC-ACC-002, TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004"),
        (9, "Error handling and recovery", "evidence/04_failed_tests/, evidence/logs/, test-management/Test_Cases.xlsx", "TC-ERR-001, TC-ERR-002, TC-ERR-003, TC-ERR-004, TC-REC-001, TC-REC-002"),
        (10, "At least 25 test cases", "test-management/Test_Cases.xlsx, docs/Test_Cases.md (44 test cases)", "TC-INS-001 through TC-REL-001 (44 total)"),
        (11, "Scenario coverage matrix", "test-management/Scenario_Coverage.xlsx, scripts/sync_coverage.py", "All 44 test cases mapped across 15 modules"),
        (12, "Bug reports", "test-management/Bug_Reports.xlsx, docs/bug_reports/README.md, docs/bug_reports/BUG_REPORT_TEMPLATE.md", "Linked via Issue ID on any Fail / UX / FR / OBS"),
        (13, "Evidence screenshots and recordings", "evidence/README.md, evidence/01_installation/..07_recordings/, evidence/responses/, evidence/logs/", "All 44 test cases"),
        (14, "Retesting and regression testing", "docs/Regression_Testing.md, evidence/06_retesting/", "12-case regression suite (TC-INS-001, TC-CFG-001, TC-ONB-004, TC-REP-001, TC-FIL-001, TC-FUN-001, TC-XFL-001, TC-DEP-001, TC-FUP-001, TC-ACC-001, TC-CON-001, TC-ERR-003)"),
        (15, "Three to five usage examples with independent verification", "docs/Code0_Usage_Reflection.md, ground-truth/answer_key.md", "TC-XFL-001, TC-FUN-002, TC-DEP-002, TC-FUP-003, TC-ACC-001"),
    ]
    for r_idx, row in enumerate(trace_rows, start=2):
        ws_tr.append(list(row))
        ws_tr.row_dimensions[r_idx].height = estimate_row_height(list(row), tr_widths, min_height=26)
        for c_idx in range(1, 5):
            c = ws_tr.cell(row=r_idx, column=c_idx)
            c.font = BOLD_FONT if c_idx == 1 else BODY_FONT
            c.alignment = CENTER_TOP if c_idx == 1 else WRAP_TOP
            c.border = CELL_BORDER

    # Sheet 3: Field_Guide
    ws_fg = wb.create_sheet("Field_Guide")
    ws_fg.append(["Column Name", "Explanation"])
    style_header_row(ws_fg, [24, 72])
    cov_fg = [
        ("Feature/Module", "Module or quality dimension being evaluated."),
        ("Test Scenario", "Specific scenario covered by the mapped test case IDs."),
        ("Test Case IDs", "Comma-separated test case IDs in Test_Cases.xlsx."),
        ("Total", "Total number of test cases mapped to this row."),
        ("Executed", "Formula (=Passed+Failed+Blocked) updated when sync_coverage.py runs."),
        ("Passed / Failed / Blocked", "Counts synced from Test_Cases.xlsx by scripts/sync_coverage.py."),
        ("Not Executed", "Formula (=Total-Executed)."),
        ("Execution Coverage %", "Formula (=IFERROR(Executed/Total, 0))."),
        ("Pass Rate %", "Formula (=IFERROR(Passed/Executed, 0))."),
    ]
    for r_idx, row in enumerate(cov_fg, start=2):
        ws_fg.append(list(row))
        ws_fg.row_dimensions[r_idx].height = 24
        for c_idx in range(1, 3):
            c = ws_fg.cell(row=r_idx, column=c_idx)
            c.font = BOLD_FONT if c_idx == 1 else BODY_FONT
            c.alignment = WRAP_TOP
            c.border = CELL_BORDER

    wb.save(out_path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate formatted Excel QA workbooks from scripts/data/test_cases.yaml."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing workbooks. Without --force, existing .xlsx files are preserved.",
    )
    args = parser.parse_args()

    root = project_root()
    yaml_path = root / "scripts" / "data" / "test_cases.yaml"
    if not yaml_path.is_file():
        print(f"ERROR: Missing data file: {yaml_path}", file=sys.stderr)
        return 1

    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
    out_dir = root / "test-management"
    out_dir.mkdir(parents=True, exist_ok=True)

    targets = [
        out_dir / "Test_Cases.xlsx",
        out_dir / "Bug_Reports.xlsx",
        out_dir / "Scenario_Coverage.xlsx",
    ]
    existing = [p for p in targets if p.exists()]
    if existing and not args.force:
        print(
            "ERROR: Existing workbook(s) found and --force was not passed (refusing to overwrite real results):",
            file=sys.stderr,
        )
        for p in existing:
            print(f"  - {p.relative_to(root).as_posix()}", file=sys.stderr)
        print("Re-run with --force only if you intentionally want to regenerate fresh templates.", file=sys.stderr)
        return 1

    build_test_cases_workbook(targets[0], data)
    build_bug_reports_workbook(targets[1])
    build_scenario_coverage_workbook(targets[2], data)

    print(f"Generated {len(data['test_cases'])} test cases across {len(data['modules'])} modules.")
    for p in targets:
        print(f"Wrote: {p.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
