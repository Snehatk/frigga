# Retesting and Regression Testing

## 1. Plain Definitions

- **Retesting:** Re-running the exact steps of a previously failed test case or reported issue to check whether the problem still happens.
- **Regression Testing:** Re-running a selected suite of working core test cases after a change (such as a Code0 extension update or repository re-index) to make sure existing behaviour did not break.

## 2. Triggers for Running Regression

I will run a regression pass (using Run IDs formatted as `RUN-YYYYMMDD-NN`) whenever any of the following occurs:

- Code0 extension updates to a new version (or `CodeZero: Check for Updates` installs an update)
- VS Code updates to a new version
- The configured coding-agent CLI changes or updates
- The test repository fork is re-indexed in Code0
- A previously reported fix is released by Frigga

> **Honest Note on External Testing:** As an external assessment candidate, I may not receive patched builds for bugs I report during the evaluation window. If no new build arrives before submission, retesting confirms whether the issue is still reproducible on a later day, and its status in `Bug_Reports.xlsx` is recorded honestly as `Cannot Retest – No New Build` or `Still Reproducible`.

## 3. Core 12-Case Regression Suite

These 12 test cases are flagged `Regression = Yes` in `test-management/Test_Cases.xlsx`:

| # | Test Case ID | Module | Focus |
| --- | --- | --- | --- |
| 1 | `TC-INS-001` | Installation | Marketplace installation and Activity Bar icon |
| 2 | `TC-CFG-001` | Configuration and agent setup | Agent CLI detection and basic chat response |
| 3 | `TC-ONB-004` | Onboarding and authentication | Repository indexing completion |
| 4 | `TC-REP-001` | Repository understanding | High-level summary accuracy |
| 5 | `TC-FIL-001` | File investigation | `sessions.py` classes and helpers |
| 6 | `TC-FUN-001` | Function investigation | `Session.request()` flow |
| 7 | `TC-XFL-001` | Cross-file and module investigation | `requests.get()` call chain to `urllib3` |
| 8 | `TC-DEP-001` | Dependency and relationship analysis | Runtime dependencies in `pyproject.toml` |
| 9 | `TC-FUP-001` | Follow-up questions | Pronoun context retention |
| 10 | `TC-ACC-001` | Response accuracy | Non-existent function hallucination probe |
| 11 | `TC-CON-001` | Response consistency | 3-run consistency on call chain |
| 12 | `TC-ERR-003` | Error handling | Network drop error handling |

## 4. Retest Log

Save retest screenshots inside `evidence/06_retesting/` (remember to blur/redact personal info before sharing).

| Issue ID | Original Date | Retest Date | Code0 Version | Result | Evidence Path |
| --- | --- | --- | --- | --- | --- |
| `<<FILL: BUG-001 or N/A if no defects>>` | `<<FILL: YYYY-MM-DD>>` | `<<FILL: YYYY-MM-DD>>` | `<<FILL: version>>` | `<<FILL: Fixed – Verified / Still Reproducible / Cannot Retest – No New Build>>` | `<<FILL: evidence/06_retesting/...>>` |

## 5. Regression Run Log

| Run ID | Date | Trigger | Code0 Version | TCs Run | Pass / Fail / Blocked | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `<<FILL: RUN-YYYYMMDD-01>>` | `<<FILL: YYYY-MM-DD>>` | `<<FILL: e.g., Day 2 re-check / Code0 update>>` | `<<FILL: version>>` | `<<FILL: 12>>` | `<<FILL: P / F / B>>` | `<<FILL: short summary>>` |
