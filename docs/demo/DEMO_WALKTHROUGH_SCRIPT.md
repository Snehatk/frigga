# Demo Walkthrough Script — Code0 (`frigga.code0`) QA Assessment

This guide provides a 5–7 minute demonstration script, screen sequence, and presentation-ready summary for reviewing this QA project.

---

## 1. Presentation-Ready Summary

- **Goal:** Evaluate **CodeZero AI IDE (`frigga.code0` v2.3.4)** across installation, onboarding, repository understanding, cross-file analysis, dependency mapping, accuracy, consistency, error recovery, usability, and reliability.
- **Test Data Strategy:** Uses `psf/requests` (commit `76dfda3d`) strictly as verifiable input data, backed by an AST-generated static oracle (`ground-truth/`) rather than subjective checking.
- **Test Design:** `44` test cases across `15` modules (`Test_Cases.xlsx`), mapped 1:1 in `Scenario_Coverage.xlsx`, with a `12`-case regression suite.
- **AI Quality Rigor:** Separates `Defect (BUG)`, `Usability Improvement (UX)`, `Feature Request (FR)`, and `Observation (OBS)`, applying a 2-of-3 reproduction rule for AI accuracy bugs.
- **Honesty & Integrity:** `0/44` tests executed (`44 Not Executed`), `0` real bugs logged in `Issue_Log`. All sample outcomes in `SIMULATED_DEMO_DATASET.md` are explicitly marked `[SIMULATED]` and never mixed into the real tracker.

---

## 2. Sequence of Screens to Demonstrate

Show these screens in order during a live review:

1. **Screen 1 — Project Hub ([`README.md`](../../README.md)):**
   - Point out the project structure, clickable deliverables table, and clear distinction between prepared test artifacts (`44` cases) and live execution (`0/44`).
2. **Screen 2 — Test Strategy ([`docs/Test_Plan.md`](../Test_Plan.md)) & Question Bank ([`docs/Test_Question_Bank.md`](../Test_Question_Bank.md)):**
   - Highlight scope boundaries (testing Code0, keeping code-changing Auto/Coffee Modes out of scope) and the 24 ready-to-paste prompts including false-premise (`TC-FUP-003`) and hallucination (`TC-ACC-001`, `TC-ERR-004`) probes.
3. **Screen 3 — Static Ground-Truth Oracle ([`ground-truth/symbol_index.md`](../../ground-truth/symbol_index.md), [`import_graph.md`](../../ground-truth/import_graph.md), [`answer_key.md`](../../ground-truth/answer_key.md)):**
   - Show how `scripts/build_ground_truth.py` mechanically extracts every `src/requests/*.py` symbol and import edge with `file:line` numbers, and how `AK-01`..`AK-20` provide repeatable `git grep` commands.
4. **Screen 4 — Master Test Tracker ([`test-management/Test_Cases.xlsx`](../../test-management/Test_Cases.xlsx)) & Coverage Matrix ([`Scenario_Coverage.xlsx`](../../test-management/Scenario_Coverage.xlsx)):**
   - Show the `Summary` dashboard formulas, dropdown validations, conditional formatting, `Not Executed` baseline integrity, and `Assignment_Traceability` mapping all 15 assessment requirements.
5. **Screen 5 — Bug Triage & Empty Tracker ([`test-management/Bug_Reports.xlsx`](../../test-management/Bug_Reports.xlsx) & [`docs/bug_reports/README.md`](../bug_reports/README.md)):**
   - Show that `Issue_Log` starts cleanly empty (zero fabricated bugs), alongside the watermarked `Example` tab and `Classification_Guide`.
6. **Screen 6 — VS Code + Installed Code0 v2.3.4 (`frigga.code0`):**
   - Show `frigga.code0@2.3.4` in VS Code Extensions view, the **CodeZero** Activity Bar icon (`Files`, `Settings`, `Session Usage`), and `View -> Output -> CodeZero`.
7. **Screen 7 — Simulated Walkthrough ([`SIMULATED_DEMO_DATASET.md`](SIMULATED_DEMO_DATASET.md)) & Validation Output:**
   - Walk through one or two `[SIMULATED]` expected-vs-observed examples, then run `py -3.13 scripts/validate_project.py` in the terminal to demonstrate automated quality checks (`PASS`).

---

## 3. Presenter Script (5–7 Minutes)

### Opening (0:00 – 1:00)
> "Hello, I am presenting my QA assessment framework for **CodeZero AI IDE (`frigga.code0` v2.3.4)** by Frigga Cloud Labs. Because we are evaluating an AI engineering workspace rather than the sample codebase, I selected **`psf/requests`** as verifiable test data—medium-sized, cleanly modularized across 19 files in `src/requests/`, and easy to inspect."

### Ground-Truth Oracle & Test Design (1:00 – 2:30)
> "Testing an AI assistant creates a common QA problem: wording changes between runs. To evaluate Code0 objectively, I wrote `scripts/build_ground_truth.py` using Python's `ast` module to index every class, method, line range, and import edge at `psf/requests` commit `76dfda3d`. From that, I built a 20-entry `answer_key.md` with exact `git grep` verification commands and hallucination checks—like probing non-existent `requests.download_file()` and `src/requests/graphql.py`.
> Across `Test_Cases.xlsx`, I designed **44 test cases** covering **15 modules**—from install and OTP onboarding to cross-file call chains, false-premise follow-ups, network-drop recovery, and 10-prompt reliability—with **12 core cases** flagged for regression testing."

### Defect Triage & Honesty Rule (2:30 – 4:00)
> "For bug reporting, I enforced strict rules: an AI inaccuracy only becomes a confirmed `BUG` if it contradicts verified source code and reproduces at least **2 out of 3 times**. Single occurrences become `OBS`, UX friction becomes `UX`, and unpromised capabilities become `FR`.
> Importantly, **no results are fabricated here**: `Test_Cases.xlsx` remains `0/44 Executed (Not Executed)`, and `Bug_Reports.xlsx` has `0` real issues. To show how the reporting workflow operates end-to-end without polluting real trackers, I created a separate `[SIMULATED]` demonstration dataset."

### Environment, Safety & Automation (4:00 – 5:30)
> "On this machine, VS Code `1.139.1`, Node.js `v22.14.0`, Git `2.46.0`, Python `3.13.2`, and **Code0 v2.3.4** are installed and verified. All Excel workbooks and Markdown exports stay synchronized via Python scripts (`build_workbooks.py`, `sync_coverage.py`, `export_markdown.py`), and `validate_project.py` checks headers, formulas, relative links, and naming conventions automatically. Code-changing modes like Auto Mode and Coffee Mode remain out of scope for safety."

### Closing (5:30 – 6:00)
> "To complete live execution after this walkthrough, only interactive user steps remain: creating/cloning the `Snehatk/requests` fork locally, running `TC-CFG-002` before adding a free provider (OpenRouter free tier or GitHub Copilot CLI), signing into Frigga with OTP, and capturing redacted screenshots and response logs. Thank you."
