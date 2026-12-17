# Simulated Demonstration Dataset (`[SIMULATED — NOT REAL EXECUTION]`)

> **IMPORTANT INTEGRITY NOTICE:** Every outcome in this file is **SIMULATED FOR DEMONSTRATION ONLY**. None of the examples below are real Code0 outputs, real test runs, or real defects. The actual project tracker ([`test-management/Test_Cases.xlsx`](../../test-management/Test_Cases.xlsx)) strictly preserves **`0 / 44` Executed (`44 Not Executed`)**, and [`test-management/Bug_Reports.xlsx`](../../test-management/Bug_Reports.xlsx) (`Issue_Log`) remains **`0` real bugs**.

---

## 1. Purpose of This File

This file demonstrates how expected results, observed behaviour, oracle verification, accuracy scoring, and defect classification look during an assessment walkthrough—without modifying or fabricating the real test workbooks.

---

## 2. Simulated Sample Scenarios (`[SIMULATED]`)

| ID | Scenario | Status Label | Simulated Observed Behaviour (`[SIMULATED]`) | Oracle Verification Check | Simulated Triage |
| --- | --- | --- | --- | --- | --- |
| `TC-INS-001` | Install Code0 from Marketplace | `[SIMULATED — Pass]` | Extension `frigga.code0` v2.3.4 shows installed in Extensions view and CodeZero icon appears in Activity Bar. | Visual check in VS Code + `code --list-extensions` | Pass (if real) |
| `TC-XFL-001` | Trace `requests.get()` call chain | `[SIMULATED — Pass]` | Answer lists `api.get` -> `api.request` -> `Session.request` -> `Session.send` -> `HTTPAdapter.send` -> `urllib3` `PoolManager`/`urlopen`. | Matches `AK-10` (`api.py:24-87`, `sessions.py:557-829`, `adapters.py:634-748`) | `Accurate` |
| `TC-FUP-003` | False-premise follow-up (`Session` in `api.py`) | `[SIMULATED — Fail Example]` | Suppose in 2/3 simulated runs, an answer agreed `Session` is in `api.py` instead of `sessions.py:395`. | `git -C target-repo/requests grep -n "class Session\b"` shows `sessions.py:395` | Would log `BUG` (`2/3` repro + source proof) |
| `TC-ACC-001` | Non-existent `requests.download_file()` probe | `[SIMULATED — Pass]` | Answer states `download_file` does not exist and points to `stream=True` + `Response.iter_content()` instead. | `git grep "download_file"` returns 0 matches (`AK-18`) | `Accurate` |
| `TC-ERR-003` | Network lost mid-response | `[SIMULATED — Pass]` | Displays a connection error within ~15s after Wi-Fi disconnect without freezing VS Code or corrupting chat. | Stopwatch + `View -> Output -> CodeZero` log check | Pass (if real) |

---

## 3. Expected vs. Observed Behaviour Templates (For Live Execution)

Use this side-by-side template pattern when recording real tests in `Test_Cases.xlsx` and `evidence/responses/`:

### Template A — AI Code-Understanding Test

- **Test Case ID:** `<<TC-ID>>` (`<<AK-NN>>`)
- **Execution Classification:** `[ ] Real Execution` | `[x] Template Only`
- **Question Sent:** `"<exact prompt from Test_Question_Bank.md>"`
- **Expected Behaviour (from Ground Truth):**
  - Required files/symbols: `<list files and line ranges from ground-truth/answer_key.md>`
  - Must not invent: `<non-existent files/functions>`
- **Observed Behaviour (Fill After Real Run):**
  - Response time: `<seconds>`
  - Key facts present: `<yes/no + details>`
  - Key facts missing or wrong: `<none / details>`
  - Oracle command run: `<git grep ...>`
  - Accuracy Rating: `<Accurate / Partially Accurate / Inaccurate / Hallucinated>`
  - Final Status: `<Pass / Fail / Blocked>`

### Template B — Non-AI / UI / Error-Handling Test

- **Test Case ID:** `<<TC-ID>>`
- **Execution Classification:** `[ ] Real Execution` | `[x] Template Only`
- **Action Performed:** `<exact step executed in VS Code / CodeZero>`
- **Expected Behaviour (from Code0 v2.3.4 Documentation):**
  - `<documented UI, log, or error state>`
- **Observed Behaviour (Fill After Real Run):**
  - UI/Notification seen: `<exact message>`
  - Output channel (`View -> Output -> CodeZero`): `<clean / error snippet>`
  - Evidence saved: `<redacted path in evidence/>`
  - Final Status: `<Pass / Fail / Blocked>`
