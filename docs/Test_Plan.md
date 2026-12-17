# Test Plan — Code0 (`frigga.code0`) Evaluation

- **Document Owner:** shradha (GitHub: `Snehatk`)
- **Product Under Test:** CodeZero AI IDE (`frigga.code0` v2.3.4) by Frigga Cloud Labs
- **Test Data (Input Repository):** Personal fork of `psf/requests` (`https://github.com/Snehatk/requests`)
- **Preparation Completed On:** `2026-12-17` (live execution pending user OTP/account session)

---

## 1. Purpose

This test plan defines how I evaluate the **Code0 VS Code extension** (`frigga.code0` v2.3.4). The goal is to check installation, onboarding, repository indexing, code-understanding accuracy, cross-file analysis, follow-up handling, error recovery, usability, and reliability.

We are testing **Code0**, not the `psf/requests` library itself. `psf/requests` serves strictly as known, verifiable test data.

---

## 2. Scope

### In Scope

- Extension installation, version check, and Output channel availability (`INS`)
- Coding-agent CLI detection, free OpenRouter option, and missing-CLI fallback behaviour (`CFG`)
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

I combine **scripted test cases** (`44` cases in `test-management/Test_Cases.xlsx`) with **manual exploratory checks** and **oracle-based verification**.

An **oracle** (in QA) is a trusted reference used to verify whether a system's output is correct. Because Code0 explains Python code using AI models/agents, my oracle is the verified `psf/requests` source code inside `ground-truth/`:

- [`ground-truth/symbol_index.md`](../ground-truth/symbol_index.md) (built with Python's `ast` module)
- [`ground-truth/import_graph.md`](../ground-truth/import_graph.md) (built with Python's `ast` module)
- [`ground-truth/answer_key.md`](../ground-truth/answer_key.md) (20 verified entries with `file:line` references and shell `git grep` commands)

### Handling AI Non-Determinism

AI responses rarely repeat identical wording. I evaluate answers using these rules:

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

- **Environment:** Local Windows 11 (`10.0.26300`) workstation running VS Code `1.139.1`, Code0 `2.3.4` (`build 52`), Node.js `v22.14.0`, Git `2.46.0.windows.1`, and Python `3.13.2` (full table in [`Environment_Setup.md`](Environment_Setup.md)).
- **Test Data:** Personal GitHub fork `https://github.com/Snehatk/requests` cloned locally and matched against `psf/requests` commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`v2.34.2-31-g76dfda3d`). If the fork is at a newer commit, rebuild the oracle via `scripts/build_ground_truth.py`.
- **Backup Repository:** `pallets/flask` will only be used if `requests` cannot be connected or indexed in Code0, and any switch will be documented.

---

## 5. Entry and Exit Criteria

### Entry Criteria (Before Starting Live Execution)

- VS Code `>= 1.90.0`, Git, Python `3.10+`, and Code0 (`frigga.code0`) installed (done)
- Personal fork `https://github.com/Snehatk/requests` created and cloned locally with SHA checked against `ground-truth/README.md`
- Frigga account signed in with OTP and either free OpenRouter or one supported CLI (`copilot`, `claude`, `codex`, `cursor-agent`) configured (after running `TC-CFG-002`)

### Exit Criteria (Before Final Post-Execution Sign-Off)

- All `High` priority test cases executed (`Status` is `Pass`, `Fail`, or `Blocked` with a documented reason)
- Every `Fail` row has a non-empty `Actual Result`, `Evidence Reference`, and `Linked Issue ID` in `Bug_Reports.xlsx`
- 12-case regression suite run at least once after any Code0 update or retest session
- All 5 usage reflection examples completed in `docs/Code0_Usage_Reflection.md`
- `scripts/validate_project.py` finishes with `PASS` and all screenshots are redacted

---

## 6. Risks and Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| **Account, OTP, or fork setup delays** | Blocks `TC-ONB-*` and AI tests | Prepare environment/oracle ahead of time; execute `TC-INS-*` and `TC-CFG-002` first. |
| **Long repository indexing time** | Slows initial onboarding | Use medium-sized `psf/requests` (19 source modules); record indexing duration in `TC-ONB-004`. |
| **Free-tier quota or rate limits** | Tests fail mid-run or get blocked | Keep prompts focused, watch `CodeZero: OpenRouter Status`, and mark `Blocked` honestly if quota runs out. |
| **Code0 auto-updates mid-test** | Results differ across sessions | Monitor `code0.autoUpdate`, record `Code0 Version` on every test row, and run the 12-case regression suite after updates. |
| **Fork SHA drift** | Line numbers mismatch ground truth | Check SHA before testing and re-run `scripts/build_ground_truth.py` if needed. |

---

## 7. Defect Workflow

1. Re-run any failed AI prompt **3 times** to check reproducibility.
2. Classify the issue (`BUG` / `UX` / `FR` / `OBS`) following [`docs/bug_reports/README.md`](bug_reports/README.md).
3. Save screenshot/recording (`evidence/05_bug_reproduction/`, `evidence/07_recordings/`), pasted response (`evidence/responses/`), and sanitized `CodeZero` Output log (`evidence/logs/`).
4. Create `docs/bug_reports/BUG-NNN.md` from the template and add a row to `test-management/Bug_Reports.xlsx`.
5. Blur/redact email, OTPs, tokens, organisation IDs, and personal paths in all evidence.

---

## 8. Deliverables and Schedule

### Deliverables

- `README.md`, `CHANGES_FROM_PROMPT.md`, and `.gitignore`
- `docs/`: `Environment_Setup.md`, `Test_Plan.md`, `Execution_Guide.md`, `Test_Question_Bank.md`, `Test_Cases.md`, `Execution_Summary.md`, `Regression_Testing.md`, `Code0_Usage_Reflection.md`, `Final_Assessment_Report.md`, `docs/bug_reports/*`, and `docs/demo/*`
- `test-management/`: `Test_Cases.xlsx`, `Bug_Reports.xlsx`, `Scenario_Coverage.xlsx`
- `ground-truth/`: `README.md`, `symbol_index.md`, `import_graph.md`, `answer_key.md`
- `evidence/` and `scripts/`

### Schedule

| Phase / Session | Focus Area | Status |
| --- | --- | --- |
| **Preparation** | Repo clone, AST oracle, 44 test cases, workbooks, validation, demo package | **Completed (`2026-12-17`)** |
| **Session 1** | Fork `Snehatk/requests`, `TC-INS-*`, `TC-CFG-002`, `TC-ONB-*`, `TC-CFG-001` | Pending live execution |
| **Session 2** | Core exploration & accuracy (`TC-REP-*`, `TC-FIL-*`, `TC-FUN-*`, `TC-XFL-*`, `TC-DEP-*`) | Pending live execution |
| **Session 3** | Follow-up, consistency, error/recovery, usability, reliability (`TC-FUP-*` to `TC-REL-*`) | Pending live execution |
| **Session 4** | Retesting, 12-case regression run, 5 reflections, sync/validation, redaction | Pending live execution |
