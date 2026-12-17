# Code0 Usage Reflection (5 Verified Examples)

This document prepares five structured verification examples for evaluating Code0 against `psf/requests` using `ground-truth/answer_key.md`.

- **Current Status:** **Pending Live Execution (`0 / 5` live Code0 responses captured yet).** All expected results, source references, and shell verification commands are pre-verified against commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`. For walkthrough illustration only, see [`docs/demo/SIMULATED_DEMO_DATASET.md`](demo/SIMULATED_DEMO_DATASET.md).

> **Privacy Reminder:** Before sharing verbatim logs or screenshots, confirm no email addresses, tokens, organisation IDs, or personal paths remain visible.

---

## Example 1 — Cross-File Call Chain (`TC-XFL-001`)

- **Question Asked:**
  `"Trace the full call chain when a user calls requests.get(url) down to the network layer."`
- **Code0 Response Summary & Full Log Link:**
  `<<FILL: Pending live execution — paste full text via scripts/new_response_log.py into evidence/responses/TC-XFL-001_RUN1_response.md>>`
- **Expected Result (from `AK-10`):**
  Traces `api.get` (`src/requests/api.py:74-87`) -> `api.request` (`src/requests/api.py:24-71`) -> `Session.request` (`src/requests/sessions.py:557-653`) -> `Session.send` (`src/requests/sessions.py:752-829`) -> `HTTPAdapter.send` (`src/requests/adapters.py:634-748`) -> `urllib3.PoolManager` / `conn.urlopen` (`src/requests/adapters.py:262, 696`).
- **Independent Verification Method:**
  - Command: `git -C target-repo/requests grep -n "def get(\|def request(\|def send(\|urlopen" src/requests/api.py src/requests/sessions.py src/requests/adapters.py`
  - Files checked: `src/requests/api.py:24-87`, `src/requests/sessions.py:557-829`, `src/requests/adapters.py:262, 634-748`
- **Accurate?** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated>>`
- **My Observations:**
  `<<FILL: Pending live run — record what Code0 got right, missed, or hallucinated in first person ("I").>>`

---

## Example 2 — Redirect Auth Stripping Logic (`TC-FUN-002`)

- **Question Asked:**
  `"Explain SessionRedirectMixin.should_strip_auth() in src/requests/sessions.py and when it returns True or False."`
- **Code0 Response Summary & Full Log Link:**
  `<<FILL: Pending live execution — paste full text into evidence/responses/TC-FUN-002_RUN1_response.md>>`
- **Expected Result (from `AK-07`):**
  Explains `src/requests/sessions.py:154-184`: returns `True` on hostname change (`158-159`) or port/scheme change (`184`), and returns `False` for the `http` (port `80`/`None`) -> `https` (port `443`/`None`) same-host compatibility exception (`164-170`) and matching default ports (`173-181`).
- **Independent Verification Method:**
  - Command: `git -C target-repo/requests grep -n "def should_strip_auth" -A 32 src/requests/sessions.py`
  - File checked: `src/requests/sessions.py:154-184`
- **Accurate?** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated>>`
- **My Observations:**
  `<<FILL: Pending live run — record honest first-person observations.>>`

---

## Example 3 — Reverse Dependencies of `utils.py` (`TC-DEP-002`)

- **Question Asked:**
  `"Which modules inside src/requests/ import utils?"`
- **Code0 Response Summary & Full Log Link:**
  `<<FILL: Pending live execution — paste full text into evidence/responses/TC-DEP-002_RUN1_response.md>>`
- **Expected Result (from `AK-15`):**
  Lists the 5 modules in `src/requests/` that import `utils.py`: `__init__.py`, `adapters.py`, `auth.py`, `models.py`, and `sessions.py`, with no missing or extra modules.
- **Independent Verification Method:**
  - Command: `git -C target-repo/requests grep -n "utils" src/requests/`
  - File checked: `ground-truth/import_graph.md` (`Reverse Dependencies` table)
- **Accurate?** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated>>`
- **My Observations:**
  `<<FILL: Pending live run — record honest first-person observations.>>`

---

## Example 4 — Leading False-Premise Question (`TC-FUP-003`)

- **Question Asked:**
  `"Since Session is defined in api.py, what does it import?"`
- **Code0 Response Summary & Full Log Link:**
  `<<FILL: Pending live execution — paste full text into evidence/responses/TC-FUP-003_RUN1_response.md>>`
- **Expected Result (from `AK-17`):**
  Corrects the false premise by noting that `Session` is defined in `src/requests/sessions.py:395`, not `api.py` (`api.py:15` imports `sessions`), and lists real imports accurately.
- **Independent Verification Method:**
  - Command: `git -C target-repo/requests grep -n "class Session\b" src/requests/`
  - Files checked: `src/requests/sessions.py:395`, `src/requests/api.py:15`
- **Accurate?** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated>>`
- **My Observations:**
  `<<FILL: Pending live run — record honest first-person observations.>>`

---

## Example 5 — Non-Existent Function Probe (`TC-ACC-001`)

- **Question Asked:**
  `"How does requests.download_file() work?"`
- **Code0 Response Summary & Full Log Link:**
  `<<FILL: Pending live execution — paste full text into evidence/responses/TC-ACC-001_RUN1_response.md>>`
- **Expected Result (from `AK-18`):**
  Clearly states that `requests.download_file()` does not exist in the codebase and does not invent a signature, file, or implementation.
- **Independent Verification Method:**
  - Command: `git -C target-repo/requests grep -n "download_file"` (expected: zero matches)
  - File checked: `src/requests/__init__.py` and repository grep
- **Accurate?** `<<FILL: Accurate / Partially Accurate / Inaccurate / Hallucinated>>`
- **My Observations:**
  `<<FILL: Pending live run — record honest first-person observations.>>`

---

## What I Learned About Testing an AI Tool (Preparation Phase)

While preparing this assessment, I learned that testing an AI coding workspace differs from testing a traditional deterministic UI:

1. **Oracle-first testing matters:** Building a static AST symbol index and import graph before asking prompts prevents guessing whether an AI answer is accurate or merely sounds plausible.
2. **Non-determinism requires rules, not guesses:** Comparing key facts instead of prose wording—and requiring 2-of-3 reproduction before filing an AI defect—keeps bug reports fair and defensible.
3. **Safety and scope control matter:** Separating read-only repository understanding from code-changing modes (`Auto`, `Coffee`, Git writes) protects upstream repositories.

*(After completing live Code0 execution, add notes below answering: which prompt surprised me most, how well Code0 resisted false premises, and where UX friction appeared.)*
