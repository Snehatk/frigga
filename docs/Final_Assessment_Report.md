# Final QA Assessment Report — Code0 (`frigga.code0`)

- **Author:** shradha (GitHub: `Snehatk`)
- **Report Date:** `2026-12-17`
- **Product Under Test:** CodeZero AI IDE (`frigga.code0` v2.3.4, build `52`) by Frigga Cloud Labs
- **Assessment Repository:** `https://github.com/Snehatk/frigga`
- **Test Repository (Input Data):** `psf/requests` (fork target: `https://github.com/Snehatk/requests`; ground-truth baseline at commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, tag `v2.34.2-31-g76dfda3d`)

---

## 1. Project Overview

This project is a structured QA assessment of **Code0 (CodeZero AI IDE)**, a VS Code extension published by Frigga Cloud Labs. Instead of evaluating the sample codebase (`psf/requests`), the project uses `requests` strictly as known, verifiable input data to test Code0's installation, onboarding, repository indexing, code explanation, cross-file tracing, dependency analysis, error handling, usability, and reliability.

As of `2026-12-17`, all test engineering preparation, ground-truth oracle generation, workbook automation, validation checks, and demonstration materials are complete. Live interactive execution stands at **`0 / 44`** (`44 Not Executed`) and **`0` confirmed bugs** because Frigga OTP onboarding, fork creation, and provider authentication require interactive user steps.

---

## 2. Testing Objectives

- Verify Code0 (`frigga.code0` v2.3.4) installation, update checks, and diagnostic logging (`View -> Output -> CodeZero`).
- Evaluate onboarding, email OTP validation, missing-CLI fallback behaviour, and local repository indexing.
- Measure factual accuracy and hallucination resistance against a mechanically built source oracle (`ground-truth/`).
- Test multi-turn follow-ups, false-premise resistance, and 3-run consistency.
- Check error handling (empty input, ~5,000-character input, missing files, mid-stream network loss) and recovery.
- Assess usability and 10-prompt sequential reliability.

---

## 3. Testing Environment

Verified on the test workstation (`2026-12-17`):

| Component | Verified Value |
| --- | --- |
| **Operating System** | Microsoft Windows 11 Home Single Language (`Version 10.0.26300, Build 26300`) |
| **VS Code** | `1.139.1` (commit `04c0d99f4fb0d8afe6ce4f0c58e31e183ac3e4b1`, `x64`) |
| **Code0 Extension** | `frigga.code0` v`2.3.4` (build `52`, enabled in VS Code) |
| **Node.js** | `v22.14.0` (satisfies Copilot CLI `20.19+` / `22.12+` requirement) |
| **Git & Python** | Git `2.46.0.windows.1`; Python `3.13.2` (`openpyxl==3.1.5`, `pyyaml==6.0.2`) and `3.12.6` |
| **Supported Free Providers** | OpenRouter free tier (built-in, zero CLI) or GitHub Copilot CLI (`@github/copilot`, not installed yet) |
| **Test Data Fork** | `https://github.com/Snehatk/requests` (baseline oracle at `76dfda3dbbe33933fa68700320ad889a3b97aa6a`) |

Full setup instructions are in [`Environment_Setup.md`](Environment_Setup.md).

---

## 4. Test Strategy

- **Test Design:** `44` manual test cases in [`Test_Cases.xlsx`](../test-management/Test_Cases.xlsx) mapped 1:1 to scenarios and assignment requirements in [`Scenario_Coverage.xlsx`](../test-management/Scenario_Coverage.xlsx).
- **Static Oracle Verification:** Built [`symbol_index.md`](../ground-truth/symbol_index.md) and [`import_graph.md`](../ground-truth/import_graph.md) using Python's `ast` module (`scripts/build_ground_truth.py`), paired with 20 source-verified entries in [`answer_key.md`](../ground-truth/answer_key.md).
- **AI Non-Determinism Handling:** Responses are graded on key technical facts rather than exact prose. An inaccurate answer becomes a confirmed Defect (`BUG-NNN`) only after source verification and reproduction in **>= 2 out of 3** runs.
- **Safety Boundaries:** Code-changing features (`Plans & Tasks` execution, `Auto Mode`, `Coffee Mode`, and Git write operations) stay out of scope; upstream `psf/requests` is never targeted.

---

## 5. Test Case Distribution

`44` test cases span `15` functional and quality modules (`12` flagged `Regression = Yes`):

| Module | Code | Test Cases | Regression Flagged |
| --- | --- | --- | --- |
| Installation | `INS` | 3 | `TC-INS-001` |
| Configuration and agent setup | `CFG` | 2 | `TC-CFG-001` |
| Onboarding and authentication | `ONB` | 5 | `TC-ONB-004` |
| Repository understanding | `REP` | 3 | `TC-REP-001` |
| File investigation | `FIL` | 2 | `TC-FIL-001` |
| Function investigation | `FUN` | 4 | `TC-FUN-001` |
| Cross-file and module investigation | `XFL` | 4 | `TC-XFL-001` |
| Dependency and relationship analysis | `DEP` | 3 | `TC-DEP-001` |
| Follow-up questions | `FUP` | 3 | `TC-FUP-001` |
| Response accuracy | `ACC` | 2 | `TC-ACC-001` |
| Response consistency | `CON` | 4 | `TC-CON-001` |
| Error handling | `ERR` | 4 | `TC-ERR-003` |
| Recovery | `REC` | 2 | - |
| Usability | `USA` | 2 | - |
| Reliability | `REL` | 1 | - |
| **Total** | **15** | **44** | **12** |

---

## 6. Execution Status

| Category | Count | Notes |
| --- | --- | --- |
| **Passed** | `0` | No live Code0 tests run yet |
| **Failed** | `0` | No live Code0 failures observed |
| **Blocked** | `0` | None marked blocked in tracker yet |
| **Not Executed** | `44` | Genuine unexecuted baseline preserved in `Test_Cases.xlsx` |
| **Simulated Demo Scenarios** | `5` (separate file) | Strictly isolated in [`docs/demo/SIMULATED_DEMO_DATASET.md`](demo/SIMULATED_DEMO_DATASET.md) and watermarked `[SIMULATED]` |

Details and future sync instructions are in [`Execution_Summary.md`](Execution_Summary.md).

---

## 7. Defect Management

- **Confirmed Defects (`BUG-NNN`):** `0` (real `Issue_Log` in [`Bug_Reports.xlsx`](../test-management/Bug_Reports.xlsx) is empty).
- **Usability Improvements (`UX-NNN`) / Feature Requests (`FR-NNN`) / Observations (`OBS-NNN`):** `0` logged so far.
- **Triage Standard:** Defined in [`docs/bug_reports/README.md`](bug_reports/README.md), supported by [`BUG_REPORT_TEMPLATE.md`](bug_reports/BUG_REPORT_TEMPLATE.md) and [`EXAMPLE_BUG_REPORT.md`](bug_reports/EXAMPLE_BUG_REPORT.md) (`EXAMPLE – NOT A REAL BUG`).
- **Automated Validation:** `py -3.13 scripts/validate_project.py` enforces dropdown values, evidence naming rules, `Fail -> Issue ID` linkage, and zero broken links.

---

## 8. Regression Strategy

The `12`-case regression suite (Section 5) is defined in [`Regression_Testing.md`](Regression_Testing.md) and is triggered by any Code0 update, VS Code update, provider/CLI change, or repository re-index. Because external candidates may not receive patched builds during the assessment window, retesting honestly distinguishes `Fixed – Verified`, `Still Reproducible`, and `Cannot Retest – No New Build`.

---

## 9. Limitations

1. **Interactive Execution Not Run:** Frigga account login, email OTP verification, and interactive VS Code UI/chat execution require human interaction and could not be automated safely.
2. **Fork & Provider Setup Pending:** `https://github.com/Snehatk/requests` was not publicly reachable (`Repository not found`) as of `2026-12-17`, and no coding-agent CLI (`claude`, `codex`, `copilot`, `cursor-agent`) or OpenRouter session is configured yet.
3. **Evidence Files Pending:** All 9 evidence subfolders are structured and documented, but live screenshots, recordings, response logs, and Output logs remain to be captured during execution.
4. **Scope Exclusions:** Code-writing modes (`Auto`, `Coffee`, `Plans & Tasks` execution, Git write actions) remain out of scope for safety.

---

## 10. Conclusion and Future Improvements

### Conclusion

This QA assessment establishes a reproducible, oracle-backed testing framework for Code0 (`frigga.code0` v2.3.4) with 44 verified test cases, automated Excel/Markdown synchronization, strict anti-hallucination and triage rules, and ready-to-present demonstration materials. Every execution metric is reported honestly at `0 / 44` without fabricated screenshots, responses, or bugs.

### Future Improvements

1. Execute Sessions 1–4 using [`Execution_Guide.md`](Execution_Guide.md) (starting with `TC-CFG-002` before connecting OpenRouter free tier or installing `@github/copilot`), capture redacted screenshots, and run `sync_coverage.py`.
2. Expand the question bank with a second multi-repository project (for example `pallets/flask`) to evaluate Code0's cross-repository graph features.
3. Add a lightweight VS Code test runner or response-comparison helper to diff `evidence/responses/` automatically against `ground-truth/answer_key.md`.

---

## Appendix — Deliverables Index

- [Project README](../README.md) | [Prompt Deviations](../CHANGES_FROM_PROMPT.md)
- [Environment Setup](Environment_Setup.md) | [Test Plan](Test_Plan.md) | [Execution Guide](Execution_Guide.md)
- [Demo Walkthrough Script](demo/DEMO_WALKTHROUGH_SCRIPT.md) | [Simulated Demo Dataset](demo/SIMULATED_DEMO_DATASET.md)
- [Test Question Bank](Test_Question_Bank.md) | [Test Cases (Markdown)](Test_Cases.md)
- [Test Cases (Excel)](../test-management/Test_Cases.xlsx) | [Scenario Coverage (Excel)](../test-management/Scenario_Coverage.xlsx) | [Bug Reports (Excel)](../test-management/Bug_Reports.xlsx)
- [Bug Reporting Guide](bug_reports/README.md) | [Ground Truth Oracle](../ground-truth/README.md)
- [Execution Summary](Execution_Summary.md) | [Regression Testing](Regression_Testing.md) | [Code0 Usage Reflection](Code0_Usage_Reflection.md)
- [Evidence Guide](../evidence/README.md)
