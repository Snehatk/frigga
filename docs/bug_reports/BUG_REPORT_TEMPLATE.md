# Issue Report Template

Copy this file to `BUG-NNN.md`, `UX-NNN.md`, `FR-NNN.md`, or `OBS-NNN.md` and replace every `<<FILL: ...>>` placeholder with real observed details.

- **Bug ID:** `<<FILL: BUG-NNN / UX-NNN / FR-NNN / OBS-NNN>>`
- **Title:** `<<FILL: Short summary of what failed and where>>`
- **Issue Type:** `<<FILL: Defect / Usability Improvement / Feature Request / Observation>>`
- **Description:** `<<FILL: Clear explanation of the issue and why it matters>>`

## Environment

- **OS:** `<<FILL: Windows / macOS / Linux and version>>`
- **VS Code Version:** `<<FILL: code --version output>>`
- **Code0 Extension Version:** `<<FILL: frigga.code0 version>>`
- **Agent CLI & Version:** `<<FILL: claude / codex / copilot / cursor-agent and version>>`
- **Node.js Version:** `<<FILL: node --version (especially if using Copilot CLI)>>`
- **Test Repository & Commit SHA:** `<<FILL: personal fork URL and 7-char or full SHA>>`

## Preconditions

- `<<FILL: Exact state required before step 1 (signed in, repo indexed, fresh chat, etc.)>>`

## Reproduction Steps

1. `<<FILL: Step 1>>`
2. `<<FILL: Step 2>>`
3. `<<FILL: Step 3>>`

## Expected Result

- `<<FILL: Documented behaviour or verified ground-truth fact with file:line reference>>`

## Actual Result

- `<<FILL: Exact behaviour observed across all attempts>>`

## Classification & Tracking

- **Severity:** `<<FILL: Critical / Major / Minor / Trivial>>`
- **Priority:** `<<FILL: High / Medium / Low>>`
- **Reproducibility and Repro Count:** `<<FILL: Always / Intermittent / Once / Not Reproducible (e.g., 3/3 or 2/3)>>`
- **Linked Test Case:** `<<FILL: TC-XXX-NNN>>`

## Evidence

- **Screenshot / Recording:** `<<FILL: Relative path in evidence/05_bug_reproduction/ or evidence/07_recordings/ (remember to redact email, OTP, tokens, org ID, personal paths)>>`
- **Pasted Response Log:** `<<FILL: Relative path in evidence/responses/>>`

## Output Log Excerpt

```text
<<FILL: Paste sanitized lines from View -> Output -> CodeZero (also save full excerpt in evidence/logs/)>>
```

## Retest Information

- **Retest Status:** `<<FILL: Not Retested / Still Reproducible / Fixed – Verified / Cannot Retest – No New Build>>`
- **Retest Date:** `<<FILL: YYYY-MM-DD or Pending>>`
- **Retest Evidence:** `<<FILL: Relative path in evidence/06_retesting/ or N/A>>`

## Notes

- `<<FILL: Any workaround, edge cases, or extra context>>`
