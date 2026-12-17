# Environment Setup

This document records my local test environment and the steps to install the tools needed before running Code0 tests.

- **Marketplace Page Verified On:** `2026-12-16` (`https://marketplace.visualstudio.com/items?itemName=frigga.code0`)
- **Extension Listing Name:** CodeZero AI IDE (Publisher: Frigga)
- **Target Test Repository:** `psf/requests` (cloned locally for ground truth at commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, tag `v2.34.2-31-g76dfda3d`)

---

## 1. My Test Environment (Verified Where Available on `2026-12-17`)

| Item | Value |
| --- | --- |
| **OS and Version** | `Microsoft Windows 11 Home Single Language (Version 10.0.26300, Build 26300)` |
| **VS Code Version** | `1.139.1 (commit 04c0d99f4fb0d8afe6ce4f0c58e31e183ac3e4b1, x64)` |
| **Code0 Extension Version** | `<<FILL: version after installing frigga.code0 (not installed yet as of 2026-12-17)>>` |
| **Agent CLI and Version** | `<<FILL: claude / codex / copilot / cursor-agent + version after installing (none found on PATH on 2026-12-17)>>` |
| **Node.js Version** | `v22.14.0` (satisfies Copilot CLI minimum `20.19+` / `22.12+`) |
| **Git Version** | `2.46.0.windows.1` |
| **Python Version** | `Python 3.13.2` (`py -3.13`, `openpyxl==3.1.5` and `pyyaml==6.0.2` installed) and `Python 3.12.6` (`python` on PATH) |
| **Network Type** | `<<FILL: e.g., Home Wi-Fi / Mobile Hotspot>>` |
| **Fork URL** | `<<FILL: https://github.com/Snehatk/requests (not created yet — fork psf/requests before onboarding)>>` |
| **Commit SHA Indexed** | `<<FILL: commit SHA of your fork indexed by Code0 (expected 76dfda3dbbe33933fa68700320ad889a3b97aa6a if synced)>>` |
| **Marketplace Page Check Date** | `2026-12-16` |

---

## 2. Software Installation Steps

Follow each tool's official installation page so commands and installers stay up to date:

1. **Visual Studio Code:** Download and install the latest stable release from the official VS Code download page (`https://code.visualstudio.com/`).
2. **Git:** Install Git from `https://git-scm.com/downloads`.
3. **Python (3.10+):** Install Python from `https://www.python.org/downloads/`. (Used by the helper scripts in `scripts/`.)
4. **Supported Coding-Agent CLI (pick at least one):**
   Code0 (`frigga.code0`) does not bundle its own local coding model. The Marketplace listing documents support for:
   - **Claude Code** (`claude`) — follow Anthropic's official Claude Code install and sign-in documentation.
   - **OpenAI Codex** (`codex`, signed in via `codex login`) — follow OpenAI's official Codex CLI documentation.
   - **GitHub Copilot CLI** (`copilot`, signed in via `copilot login`) — requires **Node.js 20.19+ or 22.12+**. Follow GitHub's official Copilot CLI documentation.
   - **Cursor** (`cursor-agent`, signed in via `cursor-agent login`) — follow Cursor's official CLI documentation.
   - *(Note from 2026-12-16 Marketplace check: CodeZero also supports connecting an OpenRouter account or custom API key in extension settings if you are not using a separate CLI.)*

   **Account & Cost Reminder:** Each coding-agent CLI requires its own account, API key, or subscription. Check current pricing, usage quotas, and free-tier rules on the provider's site before testing.

5. **Code0 (`CodeZero AI IDE`):**
   - Open VS Code and open the Extensions view (`Ctrl+Shift+X` on Windows/Linux, `Cmd+Shift+X` on macOS).
   - Search for `frigga.code0` or `CodeZero AI IDE`.
   - Click **Install** (tested as part of `TC-INS-001`).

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
