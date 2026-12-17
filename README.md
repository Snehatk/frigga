# Code0 (`frigga.code0`) QA Assessment Project

This repository contains the test plan, 44 test cases, AST ground-truth oracle, bug-reporting framework, demonstration walkthrough, and evidence templates for evaluating the **Code0 (CodeZero AI IDE)** VS Code extension (`frigga.code0` v2.3.4) by Frigga Cloud Labs. Its purpose is to evaluate Code0's installation, onboarding, repository analysis, cross-file reasoning, accuracy, consistency, error handling, usability, and reliability using `psf/requests` as verifiable test data.

- **Product Under Test:** [CodeZero AI IDE (`frigga.code0` v2.3.4)](https://marketplace.visualstudio.com/items?itemName=frigga.code0)
- **Test Data (Input Repository):** [`psf/requests`](https://github.com/psf/requests) (personal fork target: [`Snehatk/requests`](https://github.com/Snehatk/requests); ground-truth snapshot at commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, tag `v2.34.2-31-g76dfda3d`)
- **Assessment Repository:** [`Snehatk/frigga`](https://github.com/Snehatk/frigga)
- **Current Execution Status:** `0 / 44` test cases executed (`44 Not Executed`, `0` confirmed bugs logged). Environment setup, oracle, workbooks, final report, and demo materials are complete; live Code0 UI/CLI execution requires interactive Frigga OTP login and local fork indexing.
- **Author:** shradha (GitHub: `Snehatk`)
- **Date:** `2026-12-17`

> **Privacy Reminder:** Before pushing executed evidence publicly, blur or redact email addresses, one-time codes, API tokens, Frigga organisation IDs, and personal local paths in all screenshots, logs, and responses.

---

## Quick Links to Deliverables

| Deliverable | Path | Purpose |
| --- | --- | --- |
| **Final Assessment Report** | [`docs/Final_Assessment_Report.md`](docs/Final_Assessment_Report.md) | Complete 10-section QA report covering scope, design, status, defects, limitations, and next steps |
| **Demo Walkthrough Script** | [`docs/demo/DEMO_WALKTHROUGH_SCRIPT.md`](docs/demo/DEMO_WALKTHROUGH_SCRIPT.md) | Presenter script, 7-screen demo sequence, and presentation-ready summary |
| **Simulated Demo Dataset** | [`docs/demo/SIMULATED_DEMO_DATASET.md`](docs/demo/SIMULATED_DEMO_DATASET.md) | Clearly watermarked `[SIMULATED]` sample scenarios and expected-vs-observed templates |
| **Environment Setup** | [`docs/Environment_Setup.md`](docs/Environment_Setup.md) | Verified local versions (`VS Code 1.139.1`, `Code0 2.3.4`), free provider options, and Output channel guide |
| **Test Plan** | [`docs/Test_Plan.md`](docs/Test_Plan.md) | Scope, safety exclusions, oracle strategy, AI non-determinism rules, risks, and schedule |
| **Execution Guide** | [`docs/Execution_Guide.md`](docs/Execution_Guide.md) | Step-by-step checklist for executing all 44 tests manually |
| **Test Question Bank** | [`docs/Test_Question_Bank.md`](docs/Test_Question_Bank.md) | 24 ready-to-paste prompts with `AK` references and verification commands |
| **Test Cases (Excel)** | [`test-management/Test_Cases.xlsx`](test-management/Test_Cases.xlsx) | Master tracker of 44 test cases across 15 modules with live `Summary` formulas |
| **Test Cases (Markdown)** | [`docs/Test_Cases.md`](docs/Test_Cases.md) | GitHub-readable export of `Test_Cases.xlsx` |
| **Scenario Coverage** | [`test-management/Scenario_Coverage.xlsx`](test-management/Scenario_Coverage.xlsx) | Module/scenario coverage matrix and 15-requirement traceability |
| **Bug Tracker (Excel)** | [`test-management/Bug_Reports.xlsx`](test-management/Bug_Reports.xlsx) | Empty real `Issue_Log` (`0` bugs) + `Example` + severity/classification guides |
| **Bug Report Guides** | [`docs/bug_reports/README.md`](docs/bug_reports/README.md) | Triage rules (`BUG`, `UX`, `FR`, `OBS`), template, and non-real example report |
| **Ground Truth Oracle** | [`ground-truth/README.md`](ground-truth/README.md) | AST symbol index, import graph, and verified `answer_key.md` |
| **Execution Summary** | [`docs/Execution_Summary.md`](docs/Execution_Summary.md) | Honest execution breakdown (`0/44` executed, module table, risks) |
| **Regression Testing** | [`docs/Regression_Testing.md`](docs/Regression_Testing.md) | Retest vs. regression definitions, 12-case regression suite, and run logs |
| **Usage Reflection** | [`docs/Code0_Usage_Reflection.md`](docs/Code0_Usage_Reflection.md) | 5 structured Code0 verification slots (`TC-XFL-001`, `TC-FUN-002`, `TC-DEP-002`, `TC-FUP-003`, `TC-ACC-001`) |
| **Prompt Deviations** | [`CHANGES_FROM_PROMPT.md`](CHANGES_FROM_PROMPT.md) | Differences verified against real `requests` source and `Code0 v2.3.4` manifest |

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
│   ├── demo/
│   │   ├── DEMO_WALKTHROUGH_SCRIPT.md
│   │   └── SIMULATED_DEMO_DATASET.md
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

Install dependencies once (Python 3.10+; on this machine installed under `py -3.13`):

```bash
py -3.13 -m pip install -r scripts/requirements.txt
```

Available scripts (run from the project root):

- `py -3.13 scripts/build_ground_truth.py --repo target-repo/requests` — Regenerates `ground-truth/symbol_index.md` and `import_graph.md` using Python `ast`.
- `py -3.13 scripts/build_workbooks.py` — Generates `Test_Cases.xlsx`, `Bug_Reports.xlsx`, and `Scenario_Coverage.xlsx` (refuses overwrite unless `--force` is passed).
- `py -3.13 scripts/new_response_log.py --id TC-XFL-001 --run RUN1` — Creates a response log template in `evidence/responses/`.
- `py -3.13 scripts/sync_coverage.py` — Syncs executed counts from `Test_Cases.xlsx` into `Scenario_Coverage.xlsx`.
- `py -3.13 scripts/export_markdown.py` — Exports `Test_Cases.xlsx` into `docs/Test_Cases.md`.
- `py -3.13 scripts/validate_project.py` — Validates structure, workbooks, evidence paths, relative links, and remaining placeholder tags.
