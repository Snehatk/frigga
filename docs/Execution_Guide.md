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

## Step 2: Fork and Clone `https://github.com/Snehatk/requests`

- [ ] Confirm your fork `https://github.com/Snehatk/requests` exists on GitHub (on `2026-12-17`, `git ls-remote https://github.com/Snehatk/requests.git` returned `Repository not found`, meaning it is either not created yet or private). Fork `https://github.com/psf/requests` to `Snehatk/requests` if not created yet.
- [ ] Clone your personal fork locally into a separate folder (for example `C:\Users\<you>\repos\requests` — CodeZero v2.3.4 indexes **local Git checkouts on disk** and does not clone from GitHub itself). Never point CodeZero at upstream `psf/requests`.
- [ ] Check your fork clone's commit SHA (`git rev-parse HEAD`) and compare it with [`ground-truth/README.md`](../ground-truth/README.md) (`76dfda3dbbe33933fa68700320ad889a3b97aa6a`).
- [ ] If your fork's commit SHA differs, rebuild the ground-truth index before starting tests:
  ```bash
  py -3.13 scripts/build_ground_truth.py --repo <path-to-my-fork-clone>
  ```

## Step 3: Verify Code0 v2.3.4 (`TC-INS-001` to `TC-INS-003`) & Missing-CLI Fallback (`TC-CFG-002` First)

- [ ] Code0 v2.3.4 (`frigga.code0`) is already installed in VS Code. Open VS Code, check the Extensions view, run `CodeZero: Check for Updates`, and open `View -> Output -> CodeZero` to execute **`TC-INS-001`**, **`TC-INS-002`**, and **`TC-INS-003`**. Save screenshots in `evidence/01_installation/`.
- [ ] **Run `TC-CFG-002` right now while no agent CLI is installed** to verify that repo/Git views work and CodeZero clearly reports missing CLIs.

## Step 4: Choose a Free Provider (`OpenRouter` or `GitHub Copilot CLI`)

- [ ] **Zero-install free option:** Run `CodeZero: Connect OpenRouter` (or open CodeZero **Settings**) to connect a free OpenRouter account (`Auto (free)` models, no card required).
- [ ] **Free CLI option (needed for CLI detection/re-auth tests `TC-CFG-001` and `TC-REC-002`):** After running `TC-CFG-002`, install GitHub Copilot CLI via `npm install -g @github/copilot`, run `copilot --version`, sign in with `copilot login` (GitHub Copilot Free), and record the version in [`docs/Environment_Setup.md`](Environment_Setup.md).

## Step 5: Frigga Sign-In, Onboarding & Indexing (`TC-ONB-001` to `TC-ONB-005`, `TC-CFG-001`)

- [ ] Open the CodeZero icon in the VS Code Activity Bar and run `CodeZero: Sign In` (**`TC-ONB-001`**). Enter your email, complete the OTP verification yourself, and select your Frigga organisation.
- [ ] Test invalid OTP handling (**`TC-ONB-002`**).
- [ ] Open the **Files** view in CodeZero, click **`+`** (*Code Zero: Add a Repository to Your Team's Graph*), and add your local checkout of `Snehatk/requests` (**`TC-ONB-003`**).
- [ ] Time repository indexing with a stopwatch (**`TC-ONB-004`**) and verify completion via `Code Zero: Show Indexing Status` and `View -> Output -> CodeZero`.
- [ ] Run **`TC-ONB-005`** (`Developer: Reload Window` persistence) and **`TC-CFG-001`** (chat response using your selected free provider/CLI).
- [ ] Save all screenshots into `evidence/02_onboarding/` (redact email, OTP, tokens, org ID, and personal paths!).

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
