# Environment Setup

This document records my local test environment and the steps to install the tools needed before running Code0 tests.

- **Marketplace Page Verified On:** `2026-12-16` (`https://marketplace.visualstudio.com/items?itemName=frigga.code0`)
- **Installed Extension Manifest Checked On:** `2026-12-17` (`frigga.code0@2.3.4`, build `52`, built `2026-12-16`)
- **Extension Listing Name:** CodeZero AI IDE (Publisher: Frigga / Frigga Labs)
- **Target Test Repository:** `psf/requests` (fork: `https://github.com/Snehatk/requests`; local ground-truth snapshot at commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, tag `v2.34.2-31-g76dfda3d`)

---

## 1. My Test Environment (Verified on `2026-12-17`)

| Item | Value |
| --- | --- |
| **OS and Version** | `Microsoft Windows 11 Home Single Language (Version 10.0.26300, Build 26300)` |
| **VS Code Version** | `1.139.1 (commit 04c0d99f4fb0d8afe6ce4f0c58e31e183ac3e4b1, x64)` |
| **Code0 Extension Version** | `2.3.4 (build 52, commit 9cb6095ab30b5277419255a7867a5611bd610d8f, enabled in VS Code)` |
| **Agent CLI and Version** | `<<FILL: claude / codex / copilot / cursor-agent + version, or OpenRouter (free) — none of the 4 CLIs found on PATH on 2026-12-17>>` |
| **Node.js Version** | `v22.14.0` (satisfies Copilot CLI minimum `20.19+` / `22.12+`) |
| **Git Version** | `2.46.0.windows.1` |
| **Python Version** | `Python 3.13.2` (`py -3.13`, `openpyxl==3.1.5` and `pyyaml==6.0.2` installed) and `Python 3.12.6` (`python` on PATH) |
| **Network Type** | `<<FILL: e.g., Home Wi-Fi / Mobile Hotspot>>` |
| **Fork URL** | `https://github.com/Snehatk/requests` |
| **Commit SHA Indexed** | `<<FILL: commit SHA of your local fork checkout indexed by Code0 (expected 76dfda3dbbe33933fa68700320ad889a3b97aa6a if synced)>>` |
| **Marketplace Page Check Date** | `2026-12-16` |

---

## 2. Software Installation Steps

Follow each tool's official installation page so commands and installers stay up to date:

1. **Visual Studio Code:** Download and install the latest stable release from the official VS Code download page (`https://code.visualstudio.com/`).
2. **Git:** Install Git from `https://git-scm.com/downloads`.
3. **Python (3.10+):** Install Python from `https://www.python.org/downloads/`. (Used by the helper scripts in `scripts/`.)
4. **Free Chat Provider or Supported Coding-Agent CLI (verified in `frigga.code0@2.3.4`):**
   Code0 (`frigga.code0` v2.3.4) does not bundle its own local coding model. You have two ways to chat:
   - **Free Option 1 — OpenRouter (Zero CLI Install Required):** Connect a free OpenRouter account directly inside CodeZero Settings (`CodeZero: Connect OpenRouter`, or paste a key from `openrouter.ai/keys` via `CodeZero: Paste an OpenRouter Key`). `code0.openrouter.showPaidModels` is `false` by default, so it uses free models only with no card required.
   - **Free Option 2 — GitHub Copilot CLI (`copilot`, free tier available on GitHub):** Install globally with `npm install -g @github/copilot` (requires Node.js `20.19+` or `22.12+`; this machine has `v22.14.0`) and sign in with `copilot login`. Requires GitHub Copilot CLI `1.0.113` or newer. *(Tip: Run `TC-CFG-002` before installing a CLI so you can observe the missing-CLI state directly.)*
   - **Other Supported CLIs:**
     - **Claude Code** (`claude`) — Anthropic subscription or API key required.
     - **OpenAI Codex** (`codex`, signed in via `codex login`) — ChatGPT/OpenAI account required.
     - **Cursor** (`cursor-agent`, signed in via `cursor-agent login`) — Cursor account required.
   - If CodeZero cannot auto-detect an installed CLI on Windows, use **Locate a CLI…** in the chat header provider menu (which writes `code0.providerPaths`). Note from `package.json`: `claude` and `copilot` require a native `.exe` or `.js` entry point rather than `.cmd`.

   **Account & Cost Reminder:** Check current pricing, free daily limits (OpenRouter free accounts have a daily request cap), and quota rules before testing. Do not start paid subscriptions.

5. **Code0 (`CodeZero AI IDE`):**
   - Installed and enabled on this machine at version **`2.3.4`** (`build 52`, item ID `frigga.code0`).
   - Open it from the **CodeZero** icon in the VS Code Activity Bar (left sidebar).

---

## 3. Version Verification Commands

Run these commands in a new terminal after installing the tools and paste the outputs into Section 1:

```bash
code --version
git --version
python --version
node --version
<cli> --version
```

Replace `<cli>` with `claude`, `codex`, `copilot`, or `cursor-agent`.

---

## 4. Opening the CodeZero Output Channel (Logs)

Whenever you troubleshoot indexing, authentication, or failed responses:

1. In VS Code, click **View -> Output** (or press `Ctrl+Shift+U`).
2. Open the dropdown at the top-right of the Output panel.
3. Select **CodeZero**.
4. Save sanitized log excerpts into `evidence/logs/` when reporting bugs or contacting `hello@frigga.cloud`.

---

## 5. Safety & Privacy Reminders

- **Test Scope Safety:** Features such as **Plans & Tasks**, **Auto Mode**, **Coffee Mode**, and Git write operations (`push`, `merge`, `rebase`, `reset`) can modify files or remote branches. Keep code-changing actions out of scope (only reviewing a generated plan without approving or executing it is permitted), and never run write actions against the upstream `psf/requests` repository.
- **Screenshot Redaction:** Before committing or sharing screenshots and logs, blur or redact your email address, one-time codes, API tokens, Frigga organisation IDs, and personal local folder paths.
