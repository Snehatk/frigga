# Code0 (`frigga.code0`) QA Assessment Project

This repository contains the test plan, test cases, ground-truth oracle, bug-tracking workbooks, and evidence templates for evaluating the **Code0 (CodeZero AI IDE)** VS Code extension by Frigga Cloud Labs. Its purpose is to assess Code0's installation, onboarding, repository analysis, cross-file reasoning, accuracy, consistency, error handling, usability, and reliability using `psf/requests` as known test data.

- **Product Under Test:** [CodeZero AI IDE (`frigga.code0`)](https://marketplace.visualstudio.com/items?itemName=frigga.code0)
- **Test Data (Input Repository):** [`psf/requests`](https://github.com/psf/requests) (ground-truth snapshot at commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, tag `v2.34.2-31-g76dfda3d`)
- **Assessment Repository:** [`Snehatk/frigga`](https://github.com/Snehatk/frigga)
- **Execution Status:** Ready for manual execution (`Code0 v2.3.4` installed; `0/44` test cases executed; awaiting free provider/CLI setup, `Snehatk/requests` fork checkout, and Frigga login)
- **Author:** shradha (GitHub: `Snehatk`)
- **Date:** `2026-12-17`

> **Privacy Reminder:** Before pushing this repository publicly, blur or redact email addresses, one-time codes, API tokens, Frigga organisation IDs, and personal local paths in all screenshots, logs, and responses.

---

## Quick Links to Deliverables

| Deliverable | Path | Purpose |
| --- | --- | --- |
| **Execution Guide** | [`docs/Execution_Guide.md`](docs/Execution_Guide.md) | Step-by-step beginner walkthrough for running all tests |
| **Environment Setup** | [`docs/Environment_Setup.md`](docs/Environment_Setup.md) | Machine environment details, tool setup, and log channel steps |
| **Test Plan** | [`docs/Test_Plan.md`](docs/Test_Plan.md) | Scope, AI oracle approach, entry/exit criteria, and risks |
| **Test Question Bank** | [`docs/Test_Question_Bank.md`](docs/Test_Question_Bank.md) | Ready-to-paste Code0 prompts and verification commands |
| **Test Cases (Excel)** | [`test-management/Test_Cases.xlsx`](test-management/Test_Cases.xlsx) | Master tracker of 44 test cases across 15 modules |
| **Test Cases (Markdown)** | [`docs/Test_Cases.md`](docs/Test_Cases.md) | GitHub-readable export of `Test_Cases.xlsx` |
| **Scenario Coverage** | [`test-management/Scenario_Coverage.xlsx`](test-management/Scenario_Coverage.xlsx) | Module/scenario coverage matrix and assignment traceability |
| **Bug Tracker (Excel)** | [`test-management/Bug_Reports.xlsx`](test-management/Bug_Reports.xlsx) | Issue log (`Defect`, `UX`, `Feature Request`, `Observation`) |
| **Bug Report Guides** | [`docs/bug_reports/README.md`](docs/bug_reports/README.md) | Triage rules, template, and non-real example report |
| **Ground Truth Oracle** | [`ground-truth/README.md`](ground-truth/README.md) | AST symbol index, import graph, and verified answer key |
| **Usage Reflection** | [`docs/Code0_Usage_Reflection.md`](docs/Code0_Usage_Reflection.md) | 5 Code0 usage examples verified against source code |
| **Execution Summary** | [`docs/Execution_Summary.md`](docs/Execution_Summary.md) | Post-execution summary template |
| **Regression Testing** | [`docs/Regression_Testing.md`](docs/Regression_Testing.md) | Retest and 12-case regression log |
| **Final Report** | [`docs/Final_Assessment_Report.md`](docs/Final_Assessment_Report.md) | Executive assessment report for reviewer sign-off |
| **Prompt Deviations** | [`CHANGES_FROM_PROMPT.md`](CHANGES_FROM_PROMPT.md) | Differences verified against real source and Marketplace info |

---

## Folder Structure

```text
code0-qa-assessment/
├── README.md
├── CHANGES_FROM_PROMPT.md
├── .gitignore
├── docs/
│   ├── Environment_Setup.md
│   ├── Test_Plan.md
│   ├── Execution_Guide.md
│   ├── Test_Question_Bank.md
│   ├── Test_Cases.md
│   ├── Execution_Summary.md
│   ├── Regression_Testing.md
│   ├── Code0_Usage_Reflection.md
│   ├── Final_Assessment_Report.md
│   └── bug_reports/
│       ├── README.md
│       ├── BUG_REPORT_TEMPLATE.md
│       └── EXAMPLE_BUG_REPORT.md
├── test-management/
│   ├── Test_Cases.xlsx
│   ├── Bug_Reports.xlsx
│   └── Scenario_Coverage.xlsx
├── ground-truth/
│   ├── README.md
│   ├── symbol_index.md
│   ├── import_graph.md
│   └── answer_key.md
├── evidence/
│   ├── README.md
│   ├── 01_installation/
│   ├── 02_onboarding/
│   ├── 03_functional/
│   ├── 04_failed_tests/
│   ├── 05_bug_reproduction/
│   ├── 06_retesting/
│   ├── 07_recordings/
│   ├── responses/
│   └── logs/
└── scripts/
    ├── requirements.txt
    ├── data/test_cases.yaml
    ├── build_workbooks.py
    ├── build_ground_truth.py
    ├── sync_coverage.py
    ├── export_markdown.py
    ├── new_response_log.py
    └── validate_project.py
```

---

## How to Run the Helper Scripts

Install dependencies once (Python 3.10+):

```bash
pip install -r scripts/requirements.txt
```

Available scripts (run from the project root):

- `python scripts/build_ground_truth.py --repo target-repo/requests` — Regenerates `ground-truth/symbol_index.md` and `import_graph.md` using Python `ast` if your fork commit differs.
- `python scripts/build_workbooks.py` — Generates `Test_Cases.xlsx`, `Bug_Reports.xlsx`, and `Scenario_Coverage.xlsx` (refuses to overwrite existing files unless `--force` is passed).
- `python scripts/new_response_log.py --id TC-XFL-001 --run RUN1` — Creates a pre-filled Markdown log file in `evidence/responses/` for pasting a Code0 response.
- `python scripts/sync_coverage.py` — Syncs executed counts from `Test_Cases.xlsx` into `Scenario_Coverage.xlsx` and prints a summary table.
- `python scripts/export_markdown.py` — Exports `Test_Cases.xlsx` into `docs/Test_Cases.md` so test cases are readable directly on GitHub.
- `python scripts/validate_project.py` — Validates required files, workbook rules, evidence paths, relative Markdown links, and reports remaining `<<FILL: ...>>` placeholders.
