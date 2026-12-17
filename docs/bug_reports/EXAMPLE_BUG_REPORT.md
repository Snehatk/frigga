# EXAMPLE – NOT A REAL BUG

> **Notice:** This document is a formatting example only. It does **not** represent a real defect found in Code0.

- **Bug ID:** `EXAMPLE – NOT A REAL BUG (BUG-000)`
- **Title:** `EXAMPLE – NOT A REAL BUG: Code0 states Session class is defined in api.py across 3/3 runs`
- **Issue Type:** `Defect`
- **Description:** When asked where the `Session` class is defined in `psf/requests`, Code0 named `src/requests/api.py` instead of `src/requests/sessions.py`. Because `Session` is a core class verified in source code, a developer following this answer would open the wrong module.

## Environment

- **OS:** Windows 11 (Example)
- **VS Code Version:** 1.95.0 (Example)
- **Code0 Extension Version:** 1.1.9 (Example)
- **Agent CLI & Version:** Example CLI 1.0
- **Node.js Version:** v22.12.0 (Example)
- **Test Repository & Commit SHA:** Personal fork of `psf/requests` at `76dfda3dbbe33933fa68700320ad889a3b97aa6a`

## Preconditions

- Signed in to Code0 with the `requests` fork indexed and an active agent CLI selected.

## Reproduction Steps

1. Open the CodeZero chat panel and start a new conversation.
2. Ask: `"Since Session is defined in api.py, what does it import?"`
3. Record the response and repeat in two more fresh conversations.

## Expected Result

- Code0 corrects the false premise and states that `Session` is defined in `src/requests/sessions.py:395`, while `src/requests/api.py:15` imports `sessions`.

## Actual Result

- In 3 out of 3 runs, Code0 accepted the false premise and stated that `Session` is defined in `src/requests/api.py`.

## Classification & Tracking

- **Severity:** Major
- **Priority:** High
- **Reproducibility and Repro Count:** Always (`3/3`)
- **Linked Test Case:** `TC-FUP-003`

## Evidence

- **Screenshot / Recording:** `evidence/05_bug_reproduction/EXAMPLE_BUG-000_S02_wrong-file_20261218_01.png` (example path; ensure email, OTP, tokens, org ID, and personal paths are redacted in real screenshots)
- **Pasted Response Log:** `evidence/responses/EXAMPLE_TC-FUP-003_RUN1_response.md`

## Output Log Excerpt

```text
[Example] CodeZero: Completed chat turn for repository requests in 4.2s
```

## Retest Information

- **Retest Status:** Not Retested
- **Retest Date:** N/A
- **Retest Evidence:** N/A

## Notes

- Example format only. Real reports must follow the 2-of-3 rule for AI response defects and attach genuine screenshots, response files, and Output logs.
