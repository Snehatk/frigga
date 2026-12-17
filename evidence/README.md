# Evidence Management Guide

This folder stores screenshots, screen recordings, verbatim Code0 responses, and CodeZero Output logs collected during testing.

## Privacy and Redaction Rules

Before uploading or sharing this repository publicly, review every image, video, response file, and log excerpt and blur or redact:

- Your email address and Frigga account details
- One-time verification codes (OTPs)
- API keys, session tokens, and auth headers
- Frigga organisation IDs or internal URLs
- Personal Windows/macOS usernames in file paths (for example `C:\Users\<your-name>\...`)

## Naming Convention

Use this exact filename format for all test and issue evidence:

`<ID>_<step>_<short-desc>_<YYYYMMDD>_<NN>.<ext>`

- `<ID>`: Test Case ID (`TC-INS-001`) or Issue ID (`BUG-001`, `UX-001`, `FR-001`, `OBS-001`).
- `<step>`: Step number (`S01`, `S02`, ...) or run label (`RUN1`, `RUN2`, `RUN3`).
- `<short-desc>`: Lower-case kebab-case summary (for example `extension-installed`).
- `<YYYYMMDD>`: Capture date (8 digits).
- `<NN>`: Two-digit sequence number (`01`, `02`, ...).
- `<ext>`: File extension (`png`, `mp4`, `md`, `log`, `txt`).

### Examples

- `evidence/01_installation/TC-INS-001_S04_extension-installed_20261218_01.png`
- `evidence/03_functional/TC-CON-001_RUN2_same-question_20261219_01.png`
- `evidence/05_bug_reproduction/BUG-001_S04_wrong-file-reference_20261219_01.png`
- `evidence/07_recordings/BUG-001_repro-recording_20261219_01.mp4`
- `evidence/responses/TC-XFL-001_RUN1_response.md`

## Folder Map

- `01_installation/`: Marketplace install, version check, Output channel (`TC-INS-*`).
- `02_onboarding/`: Agent CLI detection, Frigga sign-in, OTP, fork selection, indexing, reload (`TC-CFG-*`, `TC-ONB-*`).
- `03_functional/`: Repository, file, function, cross-file, dependency, follow-up, accuracy, consistency, usability, reliability (`TC-REP-*` to `TC-REL-*`).
- `04_failed_tests/`: Failed test runs and error-handling states (`TC-ERR-*`, plus any failed test).
- `05_bug_reproduction/`: Step-by-step screenshots for logged defects and issues.
- `06_retesting/`: Retest screenshots and regression run evidence (`RUN-YYYYMMDD-NN`).
- `07_recordings/`: Screen recordings (`.mp4`). Keep GitHub files under 50 MB; store larger recordings in Google Drive and add the link inside the bug report.
- `responses/`: Full verbatim Code0 chat responses saved via `scripts/new_response_log.py`.
- `logs/`: Sanitized excerpts from VS Code `View -> Output -> CodeZero`.
