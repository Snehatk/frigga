# Changes From Prompt

This file records every difference found between statements in the prompt and the verified source code or live VS Code Marketplace listing.

## 1. Runtime Dependencies Declaration File (`psf/requests`)

- **Prompt note:** Mentioned finding where runtime dependencies are declared (`setup.py`, `setup.cfg`, or `pyproject.toml`).
- **Verified reality (commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`):**
  - `pyproject.toml:18-23` declares the four runtime dependencies under `[project].dependencies`: `charset_normalizer>=2,<4`, `idna>=2.5,<4`, `urllib3>=1.26,<3`, and `certifi>=2023.5.7`.
  - `setup.py:1-9` only checks `sys.version_info < (3, 10)` and calls `setuptools.setup()`.
  - `setup.cfg` does not exist in this commit of `psf/requests`.

## 2. Number of Modules in `src/requests/`

- **Prompt note:** Mentioned "around 18 modules in `src/requests/`".
- **Verified reality:** `src/requests/` contains **19** `.py` files (`__init__.py`, `__version__.py`, `_internal_utils.py`, `_types.py`, `adapters.py`, `api.py`, `auth.py`, `certs.py`, `compat.py`, `cookies.py`, `exceptions.py`, `help.py`, `hooks.py`, `models.py`, `packages.py`, `sessions.py`, `status_codes.py`, `structures.py`, `utils.py`).

## 3. `get_encoding_from_headers()` Return Behaviour

- **Prompt note:** Stated `get_encoding_from_headers()` returns `"ISO-8859-1"` for `text/*` without a charset and `"utf-8"` for `application/json`.
- **Verified reality (`src/requests/utils.py:569-591`):** Confirmed, with two useful details from the code:
  - It checks `"text" in content_type` (line 586) and `"application/json" in content_type` (line 589).
  - If the `content-type` header is missing, or if it matches neither `"charset"`, `"text"`, nor `"application/json"`, the function returns `None`.

## 4. Extension Manifest Verification (`frigga.code0@2.3.4`, checked `2026-12-17`)

- **Prompt note:** Listed Marketplace details from ~v1.1.9 and four supported CLIs (`claude`, `codex`, `copilot`, `cursor-agent`).
- **Verified reality (installed `frigga.code0-2.3.4/package.json` and `README.md`):**
  - Installed version is **`2.3.4`** (build `52`, built `2026-12-16`, publisher `Frigga Labs`).
  - Supports **OpenRouter free models** out of the box (`CodeZero: Connect OpenRouter`, `code0.openrouter.showPaidModels` defaults to `false`) with no card or CLI installation required, in addition to the four coding-agent CLIs (`claude`, `codex`, `copilot` >= 1.0.113, `cursor-agent`) configurable via `code0.providerPaths`.
  - CodeZero indexes **local Git checkouts on disk** (added via `+` / `Code Zero: Add a Repository to Your Team's Graph`); it does not clone or pull from GitHub itself.
  - Exposes views (`Files`, `Settings`, `Session Usage`), commands (`CodeZero: Chat`, `Graph`, `Functions`, `Git Tree`, `Tasks`, `Sign In`/`Sign Out`, `Check for Updates`, OpenRouter commands), and four chat modes (`Normal`, `Auto`, `Planned`, `Coffee`).
  - Exact version details are recorded in `docs/Environment_Setup.md`.

## 5. Test Case Count in Section 5

- **Prompt note:** Section 5 says "build all of the ones below" and then says "That is 42 test cases."
- **Verified count:** The table in Section 5 contains **44** distinct test cases (`TC-INS-001` through `TC-REL-001` across all 15 modules). All **44** test cases were built in `test-management/Test_Cases.xlsx` and mapped in `test-management/Scenario_Coverage.xlsx`.

