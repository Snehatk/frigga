# Test Plan — Code0 (`frigga.code0`) Evaluation

- **Document Owner:** shradha (GitHub: `Snehatk`)
- **Product Under Test:** CodeZero AI IDE (`frigga.code0`) by Frigga Cloud Labs
- **Test Data (Input Repository):** Personal fork of `psf/requests` (`<<FILL: fork URL — fork psf/requests under Snehatk>>`)
- **Planned Execution Window:** `<<FILL: Start Date>>` to `<<FILL: End Date>>`

---

## 1. Purpose

This test plan defines how I will evaluate the **Code0 VS Code extension** (`frigga.code0`). The goal is to check installation, onboarding, repository indexing, code-understanding accuracy, cross-file analysis, follow-up handling, error recovery, usability, and reliability.

We are testing **Code0**, not the `psf/requests` library itself. `psf/requests` serves only as known, verifiable test data.

---

## 2. Scope

### In Scope

- Extension installation, version check, and Output channel availability (`INS`)
- Coding-agent CLI detection and fallback behavior (`CFG`)
- Frigga sign-in, OTP validation, organisation/fork selection, indexing, and reload persistence (`ONB`)
- Repository overview, public API summary, and Code Graph inspection (`REP`)
- Single-file and single-function explanations (`FIL`, `FUN`)
- Cross-file call-chain tracing, hook flow, and Feature Mapping (`XFL`)
- Dependency and reverse-dependency identification (`DEP`)
- Multi-turn follow-up context and false-premise correction (`FUP`)
- Source-code accuracy and hallucination resistance (`ACC`)
- Multi-run, cross-session, rephrased, and multi-agent consistency (`CON`)
- Input validation, network loss, missing-file handling, and CLI re-auth recovery (`ERR`, `REC`)
- Response readability and clickable file references (`USA`)
- Sequential multi-turn stability and response timing (`REL`)

### Out of Scope

- Testing bugs inside `psf/requests` itself or running its `pytest` suite
- Performance load/stress benchmarking beyond 10 consecutive prompts (`TC-REL-001`)
- Security penetration testing of Frigga cloud APIs
- Git write operations (`commit`, `push`, `merge`, `rebase`, `reset`)
- Executing **Plans & Tasks**, **Auto Mode**, or **Coffee Mode** (Safety rule: code-changing features stay out of scope; only viewing an unapproved plan is permitted, and never target upstream `psf/requests`)

---

## 3. Test Approach and Oracle Verification

I will combine **scripted test cases** (`44` cases in `test-management/Test_Cases.xlsx`) with **manual exploratory checks** and **oracle-based verification**.

An **oracle** (in QA) is a trusted reference used to verify whether a system's output is correct. Because Code0 explains Python code using AI agents, my oracle is the verified `psf/requests` source code inside `ground-truth/`:

- `ground-truth/symbol_index.md` (built with Python's `ast` module)
- `ground-truth/import_graph.md` (built with Python's `ast` module)
- `ground-truth/answer_key.md` (verified expected facts, `file:line` references, and shell grep commands)

### Handling AI Non-Determinism

AI responses rarely repeat identical wording. I will judge answers using these rules:

1. **Key-fact comparison:** Check required modules, function names, call order, and `file:line` citations rather than prose style.
2. **3-run consistency check:** For `TC-CON-001`, run the same prompt three times and verify that core technical facts stay consistent.
3. **2-of-3 rule for accuracy bugs:** An inaccurate or hallucinated answer is logged as a confirmed Defect (`BUG-NNN`) only if it contradicts the verified source code and reproduces at least **2 out of 3** times. A one-off error that does not repeat is logged as an Observation (`OBS-NNN`).

### Response Readability Rubric (`TC-USA-002`)

Score each of 5 reviewed responses from `1` (poor) to `5` (clear) across:
- Structure (clear headings or ordered steps)
- Code formatting (properly fenced blocks and exact symbol names)
- Conciseness (answers the question without excessive filler)
- Clarity (easy for a developer new to `requests` to verify)

---

## 4. Test Environment and Test Data

- **Environment:** Local Windows/macOS/Linux workstation running VS Code `>= 1.90.0`, Code0 (`frigga.code0`), and one supported agent CLI (details recorded in `docs/Environment_Setup.md`).
- **Test Data:** Personal GitHub fork of `psf/requests` synced to commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`v2.34.2-31-g76dfda3d`). If my fork is at a newer commit, I will rebuild the oracle via `scripts/build_ground_truth.py`.
- **Backup Repository:** `pallets/flask` will only be used if `requests` cannot be connected or indexed in Code0, and any switch will be documented.

---

## 5. Entry and Exit Criteria

### Entry Criteria (Before Starting Execution)

- VS Code, Git, Python `3.10+`, and `scripts/requirements.txt` installed
- Personal fork of `psf/requests` created and local clone SHA verified against `ground-truth/README.md`
- Frigga account and at least one supported agent CLI ready (after running `TC-CFG-002`)

### Exit Criteria (Before Submission)

- All `High` priority test cases executed (`Status` is `Pass`, `Fail`, or `Blocked` with a documented reason)
- Every `Fail` row has a non-empty `Actual Result`, `Evidence Reference`, and `Linked Issue ID` in `Bug_Reports.xlsx`
- 12-case regression suite run at least once after any Code0 update or retest session
- All 5 usage reflection examples completed in `docs/Code0_Usage_Reflection.md`
- `scripts/validate_project.py` finishes with `PASS` and all screenshots are redacted

---

## 6. Risks and Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| **Account or org access delays** | Delays `TC-ONB-*` and all downstream tests | Request/verify Frigga account early; complete `TC-INS-*` and `TC-CFG-002` first. |
| **Long repository indexing time** | Slows initial onboarding | Use medium-sized `psf/requests` (~19 source modules); record indexing duration in `TC-ONB-004`. |
| **Agent CLI quota or rate limits** | Tests fail mid-run or get blocked | Keep prompts focused, space out runs if rate-limited, and mark blocked tests honestly if quota runs out. |
| **Code0 auto-updates mid-test** | Results differ across sessions | Set or monitor `code0.autoUpdate`, record `Code0 Version` on every test row, and run the regression suite after any update. |
| **Fork SHA drift** | Line numbers mismatch ground truth | Check SHA before testing and re-run `scripts/build_ground_truth.py` if needed. |

---

## 7. Defect Workflow

1. Re-run any failed AI prompt **3 times** to check reproducibility.
2. Classify the issue (`BUG` / `UX` / `FR` / `OBS`) following `docs/bug_reports/README.md`.
3. Save screenshot/recording (`evidence/05_bug_reproduction/`, `evidence/07_recordings/`), pasted response (`evidence/responses/`), and sanitized `CodeZero` Output log (`evidence/logs/`).
4. Create `docs/bug_reports/BUG-NNN.md` from the template and add a row to `test-management/Bug_Reports.xlsx`.
5. Remember to blur/redact email, OTPs, tokens, organisation IDs, and personal paths in all evidence.

---

## 8. Deliverables and Schedule

### Deliverables

- `README.md` and `CHANGES_FROM_PROMPT.md`
- `docs/`: `Environment_Setup.md`, `Test_Plan.md`, `Execution_Guide.md`, `Test_Question_Bank.md`, `Test_Cases.md`, `Execution_Summary.md`, `Regression_Testing.md`, `Code0_Usage_Reflection.md`, `Final_Assessment_Report.md`, and `docs/bug_reports/*`
- `test-management/`: `Test_Cases.xlsx`, `Bug_Reports.xlsx`, `Scenario_Coverage.xlsx`
- `ground-truth/`: `README.md`, `symbol_index.md`, `import_graph.md`, `answer_key.md`
- `evidence/` and `scripts/`

### Schedule

| Session | Focus Area | Target Date |
| --- | --- | --- |
| **Session 1** | Environment setup, fork, `TC-CFG-002`, `TC-INS-*`, `TC-ONB-*`, `TC-CFG-001` | `<<FILL: YYYY-MM-DD>>` |
| **Session 2** | Core exploration & accuracy (`TC-REP-*`, `TC-FIL-*`, `TC-FUN-*`, `TC-XFL-*`, `TC-DEP-*`) | `<<FILL: YYYY-MM-DD>>` |
| **Session 3** | Follow-up, consistency, error/recovery, usability, reliability (`TC-FUP-*` to `TC-REL-*`) | `<<FILL: YYYY-MM-DD>>` |
| **Session 4** | Retesting, 12-case regression run, reflection, sync/validation, redaction, final report | `<<FILL: YYYY-MM-DD>>` |
