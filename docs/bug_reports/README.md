# Bug Reporting Rules and Triage Guide

This folder contains individual Markdown reports for issues discovered while testing Code0 (`frigga.code0`). Each issue is also tracked in [`test-management/Bug_Reports.xlsx`](../../test-management/Bug_Reports.xlsx).

## Issue Classification: Defect vs UX vs Feature Request vs Observation

Because Code0 uses AI coding agents, responses can vary slightly between runs. Before logging an issue, classify it carefully using the definitions below:

| Issue Type | ID Prefix | When to Use It | Rule |
| --- | --- | --- | --- |
| **Defect** | `BUG-NNN` | Code0 behaves against its Marketplace documentation or contradicts verified source code. | Must be reproduced reliably. For AI-answer inaccuracy, verify against `ground-truth/` and reproduce at least **2 out of 3** runs. |
| **Usability Improvement** | `UX-NNN` | The feature works as documented, but the workflow, wording, or layout is confusing, slow to find, or awkward. | Explain why it slows a user down and propose a simple improvement. |
| **Feature Request** | `FR-NNN` | A useful capability is missing, and the documentation never promised it. | Do not file unpromised features (such as clickable file links if undocumented) as Defects. |
| **Observation** | `OBS-NNN` | Something unexpected happened once, but could not be reproduced across at least 3 attempts. | Record it honestly with the repro count (for example `1/3`), and do not treat it as a confirmed defect. |

### Defect Examples

- Code0 cites a wrong file or function name, verified with `git grep`, and repeats it in 2/3 or 3/3 runs.
- Code0 invents a function or file that does not exist (hallucination) in 2/3 or 3/3 runs.
- Code0 crashes, freezes VS Code, or throws an unhandled error.
- Chat state or sign-in session is lost even though the documentation says it persists.

## Required Evidence for Every `BUG-NNN`

Do not submit a defect without reproduction proof. Every `BUG-NNN` report must include:

1. A screenshot in `evidence/05_bug_reproduction/` or a short screen recording in `evidence/07_recordings/`.
2. The verbatim pasted Code0 response in `evidence/responses/` (if the bug involves a chat answer).
3. The exact Code0 extension version, agent CLI name and version, and fork commit SHA.
4. The relevant excerpt from `View -> Output -> CodeZero` saved in `evidence/logs/`.
5. The exact reproduction count (for example `2/3` or `3/3`).

## Privacy Reminder

Before committing screenshots, recordings, or logs, blur or redact your email address, one-time verification codes, API keys or tokens, organisation IDs, and personal file paths.

## Templates and Examples

- Copy [`BUG_REPORT_TEMPLATE.md`](BUG_REPORT_TEMPLATE.md) to `docs/bug_reports/BUG-001.md` (or `UX-001.md`, `FR-001.md`, `OBS-001.md`) when you find a real issue.
- See [`EXAMPLE_BUG_REPORT.md`](EXAMPLE_BUG_REPORT.md) for a sample format (clearly marked as an example, not a real bug).
