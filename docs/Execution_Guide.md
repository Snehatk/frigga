# Execution Guide (Step-by-Step)

Follow this guide in order across **3–4 working sessions** to run all 44 tests manually, collect clean evidence, and finish your submission.

## Suggested Time Plan

- **Session 1 (~60–90 min):** Machine prep, fork & clone, `TC-CFG-002`, Code0 install (`TC-INS-*`), onboarding & indexing (`TC-ONB-*`, `TC-CFG-001`).
- **Session 2 (~90 min):** Repository, file, function, cross-file, and dependency tests (`TC-REP-*`, `TC-FIL-*`, `TC-FUN-*`, `TC-XFL-*`, `TC-DEP-*`).
- **Session 3 (~90 min):** Follow-ups, accuracy probes, consistency, error/recovery, usability, and reliability (`TC-FUP-*` to `TC-REL-*`).
- **Session 4 (~60 min):** Retesting & 12-case regression run, 5 usage reflections, `sync_coverage.py`, `validate_project.py`, redaction review, and final report.

> **Privacy Reminder:** In every screenshot, recording, and pasted log, blur or redact your email address, one-time codes, API tokens, Frigga organisation IDs, and personal local folder paths before pushing to GitHub.
> **Safety Reminder:** Never run Git write actions (`push`, `merge`, `rebase`, `reset`), Auto Mode, Coffee Mode, or Plan execution against the upstream `psf/requests` repository. Keep code-changing features out of scope.

---

## Step 1: Prepare Your Machine

- [x] Install **Visual Studio Code** (`>= 1.90.0`), **Git**, and **Python** (`>= 3.10`) — verified `VS Code 1.139.1`, `Git 2.46.0.windows.1`, `Node v22.14.0`, and `Python 3.13.2` / `3.12.6`.
- [x] Install script dependencies (`openpyxl==3.1.5`, `pyyaml==6.0.2`) under Python 3.13 (`py -3.13 -m pip install -r scripts/requirements.txt`).
- [x] Record available machine versions in [`docs/Environment_Setup.md`](Environment_Setup.md) (still enter `Code0`, `Agent CLI`, `Network Type`, `Fork URL`, and `Commit SHA` once installed/created).

## Step 2: Fork and Clone `psf/requests`

- [ ] On GitHub, fork `https://github.com/psf/requests` to your own GitHub account. (Code0 only indexes repositories connected to your Frigga organisation, and you must never point test actions at upstream.)
- [ ] Clone your personal fork locally (either into `target-repo/requests` or another local folder).
- [ ] Check your fork's commit SHA (`git rev-parse HEAD`) and compare it with [`ground-truth/README.md`](../ground-truth/README.md) (`76dfda3dbbe33933fa68700320ad889a3b97aa6a`).
- [ ] If your fork's commit SHA differs, rebuild the ground-truth index before starting tests:
  ```bash
  python scripts/build_ground_truth.py --repo <path-to-my-fork-clone>
  ```

## Step 3: Agent CLI Check & Setup (`TC-CFG-002` First)

- [ ] **Run `TC-CFG-002` before installing any agent CLI** (or with no CLI on `PATH`) after installing Code0 in Step 4, if possible, to observe the documented fallback behaviour when no CLI is available.
- [ ] Install and sign in to **one** supported coding-agent CLI (`claude`, `codex`, `copilot`, or `cursor-agent`) following its official install page. Check pricing/quota rules first.
- [ ] Run `<cli> --version` in a fresh terminal and record it in [`docs/Environment_Setup.md`](Environment_Setup.md).

## Step 4: Install Code0 (`TC-INS-001` to `TC-INS-003`)

- [ ] Open VS Code (`Ctrl+Shift+X`), search for `frigga.code0`, and run **`TC-INS-001`**, **`TC-INS-002`**, and **`TC-INS-003`**.
- [ ] Save screenshots into `evidence/01_installation/` following `evidence/README.md`.
- [ ] Record the exact Code0 version and update `Actual Result` and `Status` in `test-management/Test_Cases.xlsx`.

## Step 5: Onboarding & Agent Detection (`TC-ONB-001` to `TC-ONB-005`, `TC-CFG-001`)

- [ ] Run **`TC-ONB-001`** (sign in + email OTP) and **`TC-ONB-002`** (invalid OTP test).
- [ ] Run **`TC-ONB-003`** (select your Frigga organisation and your personal fork of `requests`).
- [ ] Run **`TC-ONB-004`** with a stopwatch to record how many seconds repository indexing takes.
- [ ] Run **`TC-ONB-005`** (`Developer: Reload Window` persistence) and **`TC-CFG-001`** (agent detected in chat header).
- [ ] Save all screenshots into `evidence/02_onboarding/` (redact email, OTP, tokens, and org ID!).

## Step 6: Functional Testing (`REP` -> `FIL` -> `FUN` -> `XFL` -> `DEP` -> `FUP` -> `ACC` -> `CON`)

Run each module in order (`TC-REP-001` through `TC-CON-004`). For every AI-response test:

- [ ] Create a blank response log first:
  ```bash
  python scripts/new_response_log.py --id TC-XFL-001 --run RUN1
  ```
- [ ] Paste the exact question from `Test_Cases.xlsx` (or `docs/Test_Question_Bank.md`) into CodeZero chat.
- [ ] Paste the full Code0 answer into the generated `evidence/responses/<ID>_<RUN>_response.md` file.
- [ ] Take a screenshot and save it in `evidence/03_functional/` (or `evidence/04_failed_tests/` if it fails).
- [ ] Run the shell verification command from `ground-truth/answer_key.md` yourself in your cloned repo and compare key facts and `file:line` numbers.
- [ ] Fill `Actual Result`, `Status`, `Accuracy Rating`, `Executed By`, `Executed On`, `Code0 Version`, and `Agent CLI Used` in `Test_Cases.xlsx`.

## Step 7: Error Handling and Recovery (`TC-ERR-001` to `TC-ERR-004`, `TC-REC-001` to `TC-REC-002`)

- [ ] Run **`TC-ERR-001`** (empty/whitespace prompt), **`TC-ERR-002`** (~5,000-character prompt), and **`TC-ERR-004`** (`src/requests/graphql.py` probe).
- [ ] Run **`TC-ERR-003`** safely: send the prompt, turn off Wi-Fi (or unplug Ethernet) mid-response, time up to 60 seconds, screenshot the error, and copy `View -> Output -> CodeZero` logs into `evidence/logs/`.
- [ ] Immediately run **`TC-REC-001`** after turning Wi-Fi back on.
- [ ] Run **`TC-REC-002`**: sign out of your agent CLI in a terminal, test Code0's error message, sign back in to the CLI, and retry without reinstalling Code0.
- [ ] Save error screenshots in `evidence/04_failed_tests/` and recovery screenshots in `evidence/03_functional/`.

## Step 8: Usability and Reliability (`TC-USA-001`, `TC-USA-002`, `TC-REL-001`)

- [ ] Run **`TC-USA-001`** (test clicking file references in answers; remember to log missing unpromised click-navigation as `UX` or `FR`, not `BUG`).
- [ ] Run **`TC-USA-002`** (score 5 responses using the Readability Rubric in `docs/Test_Plan.md`).
- [ ] Run **`TC-REL-001`** (10 consecutive module questions in one session, recording every response time with a stopwatch).

## Step 9: When Something Fails (Triage & Logging)

- [ ] Repeat the exact steps **3 times** to confirm reproducibility and record the repro count (for example `2/3` or `3/3`).
- [ ] Classify honestly using [`docs/bug_reports/README.md`](bug_reports/README.md):
  - `BUG-NNN` (Defect: verified against source/docs and reproduced >= 2/3 for AI answers)
  - `UX-NNN` (Usability Improvement)
  - `FR-NNN` (Feature Request)
  - `OBS-NNN` (1/3 non-reproducible observation)
- [ ] Copy [`docs/bug_reports/BUG_REPORT_TEMPLATE.md`](bug_reports/BUG_REPORT_TEMPLATE.md) to `docs/bug_reports/BUG-001.md` (or matching prefix) and add a row to `test-management/Bug_Reports.xlsx`.
- [ ] Save reproduction screenshots in `evidence/05_bug_reproduction/` and the sanitized `CodeZero` Output log excerpt in `evidence/logs/`.
- [ ] Record a short `.mp4` screen video into `evidence/07_recordings/` for every `BUG`:
  - **Windows:** Xbox Game Bar (`Win+G`) or Windows Snipping Tool (`Win+Shift+S` -> Record)
  - **macOS:** Built-in screenshot toolbar (`Cmd+Shift+5`)
  - **Cross-platform:** OBS Studio (free, open-source)
  - *(Keep videos under 50 MB for GitHub; store larger videos in Google Drive and link them.)*

## Step 10: Retest and Regression (`RUN-YYYYMMDD-01`)

- [ ] On a later day, or after any Code0/VS Code/CLI update, retest every logged issue and run the 12-case regression suite listed in [`docs/Regression_Testing.md`](Regression_Testing.md).
- [ ] If no new Code0 build was released, mark `Retest Status` honestly as `Cannot Retest – No New Build` or `Still Reproducible`.
- [ ] Save retest screenshots in `evidence/06_retesting/` and fill out `docs/Regression_Testing.md`.

## Step 11: Usage Reflection

- [ ] Complete all 5 verified usage examples (`TC-XFL-001`, `TC-FUN-002`, `TC-DEP-002`, `TC-FUP-003`, `TC-ACC-001`) and the reflection section in [`docs/Code0_Usage_Reflection.md`](Code0_Usage_Reflection.md).

## Step 12: Wrap Up & Validate

- [ ] Run these three commands from the project root:
  ```bash
  python scripts/sync_coverage.py
  python scripts/export_markdown.py
  python scripts/validate_project.py
  ```
- [ ] Fill out [`docs/Execution_Summary.md`](Execution_Summary.md) and [`docs/Final_Assessment_Report.md`](Final_Assessment_Report.md) using the synced real numbers.

## Pre-Submission Checklist

- [ ] Zero `<<FILL: ...>>` placeholders left in any submitted file (`validate_project.py` lists none).
- [ ] All screenshots, recordings, and logs redacted (no email, OTPs, tokens, org IDs, or personal paths).
- [ ] No secrets or `.env` / API key files anywhere in the repo.
- [ ] All recordings in Git are under 50 MB (or linked externally via Google Drive).
- [ ] `README.md` execution status line updated.
- [ ] `python scripts/validate_project.py` prints `PASS`.
- [ ] **Push updated results to GitHub:** The `origin` remote points to `https://github.com/Snehatk/frigga.git`. After completing execution and passing all checks above, commit and push your updated results:
  ```bash
  git status
  git add .
  git commit -m "Add executed Code0 QA results and evidence"
  git push -u origin main
  ```

---

## Troubleshooting

- **Repository not listed in Code0:** Make sure you forked `psf/requests` to your GitHub account and connected that GitHub account/repo to your Frigga organisation.
- **Indexing stuck:** Open `View -> Output -> CodeZero` to check for network or auth errors; wait a couple of minutes or reload the window and retry.
- **Agent CLI not detected:** Verify the binary is on `PATH` by running `<cli> --version` in a new terminal, then restart VS Code completely.
- **Copilot CLI hidden in agent picker:** Check `node --version`; GitHub Copilot CLI requires **Node.js 20.19+ or 22.12+** (hidden on older Node versions).
- **Support contact:** If Code0 still fails due to a platform issue, contact `hello@frigga.cloud` and attach the sanitized `CodeZero` Output log.
