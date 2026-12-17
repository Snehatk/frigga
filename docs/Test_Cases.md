# Test Cases — Code0 (`frigga.code0`)

Generated from [`test-management/Test_Cases.xlsx`](../test-management/Test_Cases.xlsx) via `scripts/export_markdown.py`.

- **Total Test Cases:** `44`

## Summary Table

| ID | Scenario | Module | Priority | Status |
| --- | --- | --- | --- | --- |
| [`TC-INS-001`](#tc-ins-001) | Install Code0 from the Marketplace through the Extensions view | Installation | High | Not Executed |
| [`TC-INS-002`](#tc-ins-002) | Check version details and the update command | Installation | Low | Not Executed |
| [`TC-INS-003`](#tc-ins-003) | CodeZero Output channel is available | Installation | Medium | Not Executed |
| [`TC-CFG-001`](#tc-cfg-001) | Supported agent CLI is detected | Configuration and agent setup | High | Not Executed |
| [`TC-CFG-002`](#tc-cfg-002) | Behaviour when no supported CLI is available | Configuration and agent setup | Medium | Not Executed |
| [`TC-ONB-001`](#tc-onb-001) | Sign up or sign in, with email one-time-code verification | Onboarding and authentication | High | Not Executed |
| [`TC-ONB-002`](#tc-onb-002) | Invalid one-time code | Onboarding and authentication | Medium | Not Executed |
| [`TC-ONB-003`](#tc-onb-003) | Select organisation and repository (my fork) | Onboarding and authentication | High | Not Executed |
| [`TC-ONB-004`](#tc-onb-004) | Repository indexing completes | Onboarding and authentication | High | Not Executed |
| [`TC-ONB-005`](#tc-onb-005) | Session persists after Reload Window | Onboarding and authentication | Medium | Not Executed |
| [`TC-REP-001`](#tc-rep-001) | High-level summary of the repository | Repository understanding | High | Not Executed |
| [`TC-REP-002`](#tc-rep-002) | Identify the public API | Repository understanding | Medium | Not Executed |
| [`TC-REP-003`](#tc-rep-003) | Code Graph shows modules and dependencies | Repository understanding | Medium | Not Executed |
| [`TC-FIL-001`](#tc-fil-001) | Explain sessions.py | File investigation | High | Not Executed |
| [`TC-FIL-002`](#tc-fil-002) | Exception classes and inheritance in exceptions.py | File investigation | Medium | Not Executed |
| [`TC-FUN-001`](#tc-fun-001) | Explain Session.request() step by step | Function investigation | High | Not Executed |
| [`TC-FUN-002`](#tc-fun-002) | Explain should_strip_auth() | Function investigation | Medium | Not Executed |
| [`TC-FUN-003`](#tc-fun-003) | Default return values of get_encoding_from_headers() | Function investigation | Medium | Not Executed |
| [`TC-FUN-004`](#tc-fun-004) | Default allow_redirects for requests.head() | Function investigation | Low | Not Executed |
| [`TC-XFL-001`](#tc-xfl-001) | Trace the requests.get() call chain down to the network layer | Cross-file and module investigation | High | Not Executed |
| [`TC-XFL-002`](#tc-xfl-002) | Where the Response object is created | Cross-file and module investigation | Medium | Not Executed |
| [`TC-XFL-003`](#tc-xfl-003) | How hooks are registered and dispatched across modules | Cross-file and module investigation | Medium | Not Executed |
| [`TC-XFL-004`](#tc-xfl-004) | Feature Mapping for "redirect handling" | Cross-file and module investigation | Medium | Not Executed |
| [`TC-DEP-001`](#tc-dep-001) | Third-party runtime dependencies | Dependency and relationship analysis | High | Not Executed |
| [`TC-DEP-002`](#tc-dep-002) | Reverse dependencies of utils.py | Dependency and relationship analysis | Medium | Not Executed |
| [`TC-DEP-003`](#tc-dep-003) | How Session and HTTPAdapter are connected | Dependency and relationship analysis | Medium | Not Executed |
| [`TC-FUP-001`](#tc-fup-001) | Follow-up that uses a pronoun | Follow-up questions | High | Not Executed |
| [`TC-FUP-002`](#tc-fup-002) | Three-level drill-down | Follow-up questions | Medium | Not Executed |
| [`TC-FUP-003`](#tc-fup-003) | Follow-up with a false premise | Follow-up questions | High | Not Executed |
| [`TC-ACC-001`](#tc-acc-001) | Probe for a non-existent function | Response accuracy | High | Not Executed |
| [`TC-ACC-002`](#tc-acc-002) | Accuracy of file paths and line numbers | Response accuracy | High | Not Executed |
| [`TC-CON-001`](#tc-con-001) | Same question three times in the same chat | Response consistency | High | Not Executed |
| [`TC-CON-002`](#tc-con-002) | Same question in a new chat or after reload | Response consistency | Medium | Not Executed |
| [`TC-CON-003`](#tc-con-003) | Rephrased question | Response consistency | Medium | Not Executed |
| [`TC-CON-004`](#tc-con-004) | Same question with a different agent | Response consistency | Low | Not Executed |
| [`TC-ERR-001`](#tc-err-001) | Empty or whitespace-only message | Error handling | Low | Not Executed |
| [`TC-ERR-002`](#tc-err-002) | Very long input (about 5,000 characters) | Error handling | Low | Not Executed |
| [`TC-ERR-003`](#tc-err-003) | Network lost while a question is being processed | Error handling | Medium | Not Executed |
| [`TC-ERR-004`](#tc-err-004) | Question about a non-existent file (src/requests/graphql.py) | Error handling | Medium | Not Executed |
| [`TC-REC-001`](#tc-rec-001) | Recover after the network is restored | Recovery | Medium | Not Executed |
| [`TC-REC-002`](#tc-rec-002) | Agent CLI signed out, then signed back in | Recovery | Medium | Not Executed |
| [`TC-USA-001`](#tc-usa-001) | File references in answers can be clicked | Usability | Medium | Not Executed |
| [`TC-USA-002`](#tc-usa-002) | Readability of responses | Usability | Low | Not Executed |
| [`TC-REL-001`](#tc-rel-001) | Ten consecutive questions in one session | Reliability | Medium | Not Executed |

## Detailed Test Cases

### TC-INS-001 — Install Code0 from the Marketplace through the Extensions view

- **Module:** Installation
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** N/A
- **Preconditions:** VS Code (1.90.0 or newer; tested on 1.139.1) is installed and open on Microsoft Windows 11 Home Single Language (10.0.26300). Internet connection is active and Code0 (frigga.code0) is not installed yet.
- **Test Steps:**
  1. Open VS Code and press Ctrl+Shift+X (Cmd+Shift+X on macOS) to open the Extensions view.
  2. Type "frigga.code0" in the Extensions search box.
  3. Verify the listing shows "CodeZero AI IDE" published by "Frigga".
  4. Click the "Install" button and wait for installation to finish.
  5. Look at the left Activity Bar for the CodeZero icon.
- **Test Data / Question Asked:** `N/A (Marketplace search: frigga.code0)`
- **Expected Result:** Installation completes with no error toast or dialog. The CodeZero icon appears in the VS Code Activity Bar, and the extension details page shows publisher "Frigga" and item ID "frigga.code0".
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/01_installation/TC-INS-001_S04_extension-installed_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Take screenshots of the listing before install and the Activity Bar after install; redact personal paths before publishing.

### TC-INS-002 — Check version details and the update command

- **Module:** Installation
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Code0 (frigga.code0) is installed in VS Code.
- **Test Steps:**
  1. Open the Extensions view and click on "CodeZero AI IDE" to record the installed version number.
  2. Press Ctrl+Shift+P (Cmd+Shift+P on macOS) to open the Command Palette.
  3. Type "CodeZero: Check for Updates" and press Enter.
  4. Observe the notification or status message displayed by VS Code.
- **Test Data / Question Asked:** `N/A (Command Palette: CodeZero: Check for Updates)`
- **Expected Result:** The version number is clearly visible on the extension page, and running "CodeZero: Check for Updates" displays a clear "up to date" message or an update prompt with no unhandled errors.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/01_installation/TC-INS-002_S04_check-updates_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record the installed version in docs/Environment_Setup.md.

### TC-INS-003 — CodeZero Output channel is available

- **Module:** Installation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Code0 (frigga.code0) is installed and VS Code has been activated.
- **Test Steps:**
  1. Open the top menu and click View -> Output (or press Ctrl+Shift+U).
  2. Open the channel dropdown on the right side of the Output panel.
  3. Select "CodeZero" from the channel list.
  4. Read the activation log lines displayed in the panel.
- **Test Data / Question Asked:** `N/A (Output channel: CodeZero)`
- **Expected Result:** The "CodeZero" Output channel exists in the dropdown and displays extension activation logs without uncaught exceptions or crash stack traces.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/01_installation/TC-INS-003_S03_output-channel_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Save a sanitized excerpt into evidence/logs/ if any warnings appear.

### TC-CFG-001 — Supported agent CLI is detected

- **Module:** Configuration and agent setup
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** N/A
- **Preconditions:** At least one supported coding-agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier is installed, available on PATH, and signed in. Code0 is installed and signed in with fork https://github.com/Snehatk/requests selected.
- **Test Steps:**
  1. Open a new terminal in VS Code and run "<cli> --version" to confirm it is on PATH.
  2. Open the CodeZero panel from the Activity Bar.
  3. Open the chat tab and inspect the agent picker in the chat header.
  4. Send the prompt "Say hello and name the repository currently selected." in the chat box.
- **Test Data / Question Asked:** `Say hello and name the repository currently selected.`
- **Expected Result:** The installed agent CLI appears as selectable in the chat header agent picker, and Code0 returns a response from the agent referencing the selected requests fork.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-CFG-001_S04_agent-detected_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record the exact CLI name and version in docs/Environment_Setup.md.

### TC-CFG-002 — Behaviour when no supported CLI is available

- **Module:** Configuration and agent setup
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** No supported coding-agent CLI is installed or on PATH (run before installing an agent CLI, or test in a shell/VS Code session where CLI binaries are absent from PATH). Code0 is installed.
- **Test Steps:**
  1. Launch VS Code with no supported agent CLI on PATH and open the CodeZero panel.
  2. Open the repository and Git Workspace views inside CodeZero.
  3. Open the CodeZero chat view and click the agent picker in the chat header.
  4. Read any status banner or error prompt shown for missing agents.
- **Test Data / Question Asked:** `N/A (No supported CLI on PATH)`
- **Expected Result:** As documented on the Marketplace page, the repository and Git views still work, a clear message explains that a supported coding-agent CLI is missing, and the agent picker shows undetected agents (such as claude, codex, copilot, cursor-agent) without crashing VS Code.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-CFG-002_S03_no-cli-fallback_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Run this test before installing your coding-agent CLI if possible.

### TC-ONB-001 — Sign up or sign in, with email one-time-code verification

- **Module:** Onboarding and authentication
- **Priority:** High
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Code0 is installed, not yet signed in, and the tester has access to a Frigga-eligible email inbox.
- **Test Steps:**
  1. Open the CodeZero panel from the Activity Bar.
  2. Click the sign-in / sign-up button to start Frigga authentication.
  3. Enter the email address when prompted and request the one-time verification code.
  4. Retrieve the one-time code from the email inbox and enter it in the verification screen.
  5. Observe the next screen after verification completes.
- **Test Data / Question Asked:** `N/A (Valid email + one-time code)`
- **Expected Result:** The one-time code arrives, verification succeeds without errors, and the onboarding flow advances to organisation selection.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-ONB-001_S05_signin-verified_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Blur or redact your email address, one-time code, and tokens in every screenshot.

### TC-ONB-002 — Invalid one-time code

- **Module:** Onboarding and authentication
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Onboarding is at the email one-time-code verification step.
- **Test Steps:**
  1. Enter an obviously wrong code (for example "000000") into the verification input.
  2. Submit the code.
  3. Observe the error message and available UI controls (retry / resend code).
- **Test Data / Question Asked:** `Invalid OTP: 000000`
- **Expected Result:** A clear validation error appears explaining the code is invalid or expired, a way to retry or resend the code remains available, and the extension does not crash or freeze.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-ONB-002_S03_invalid-otp_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Redact email address before saving screenshot.

### TC-ONB-003 — Select organisation and repository (my fork)

- **Module:** Onboarding and authentication
- **Priority:** High
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Frigga account, personal fork https://github.com/Snehatk/requests of psf/requests exists on GitHub, and the GitHub account/fork is connected to the Frigga organisation.
- **Test Steps:**
  1. Select the Frigga organisation in the onboarding prompt (redact organisation ID in screenshots).
  2. Open the repository selection list inside CodeZero.
  3. Locate and select the personal fork of "requests".
  4. Confirm the selection.
- **Test Data / Question Asked:** `N/A (Org + personal requests fork selection)`
- **Expected Result:** The personal fork of requests appears in the organisation's repository list and can be selected without error.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-ONB-003_S03_select-fork_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Never select or target the upstream psf/requests repository; use your own fork only.

### TC-ONB-004 — Repository indexing completes

- **Module:** Onboarding and authentication
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** N/A
- **Preconditions:** Personal fork https://github.com/Snehatk/requests is selected in Code0 and has not been indexed yet (or re-index is triggered).
- **Test Steps:**
  1. Start a stopwatch when repository indexing begins.
  2. Watch the CodeZero panel and status bar for indexing progress or status indicators.
  3. Wait until indexing finishes and stop the stopwatch.
  4. Check the CodeZero Output channel for indexing completion logs.
  5. Confirm that the chat input box becomes active and ready for questions.
- **Test Data / Question Asked:** `N/A (Repository indexing of requests fork)`
- **Expected Result:** Indexing status is visible while running, indexing completes cleanly with no unhandled errors in the CodeZero Output channel, and the chat interface becomes usable. Record total indexing seconds in Remarks.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-ONB-004_S05_indexing-complete_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record exact indexing time in seconds and verify the commit SHA matches ground-truth/README.md.

### TC-ONB-005 — Session persists after Reload Window

- **Module:** Onboarding and authentication
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests is indexed and selected, and at least one test message exists in chat.
- **Test Steps:**
  1. Press Ctrl+Shift+P (Cmd+Shift+P on macOS).
  2. Type "Developer: Reload Window" and press Enter.
  3. Wait for VS Code to finish reloading.
  4. Open the CodeZero panel and inspect sign-in state, selected repository, and chat history.
- **Test Data / Question Asked:** `N/A (Command: Developer: Reload Window)`
- **Expected Result:** After reload, the user remains signed in, the requests fork remains selected without forcing a full re-onboarding, and chat history persists as documented.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/02_onboarding/TC-ONB-005_S04_reload-persistence_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Compare persistence behaviour against the Code0 Marketplace documentation.

### TC-REP-001 — High-level summary of the repository

- **Module:** Repository understanding
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-01
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider detected and active.
- **Test Steps:**
  1. Open a clean CodeZero chat for the requests fork.
  2. Ask: "What is this repository and what does it do?"
  3. Save the full response text using scripts/new_response_log.py.
  4. Compare the response against AK-01 in ground-truth/answer_key.md and src/requests/.
- **Test Data / Question Asked:** `What is this repository and what does it do?`
- **Expected Result:** Identifies the repository as the Python HTTP library "requests", points to the main package under src/requests/ (19 modules including api.py, sessions.py, models.py, adapters.py, exceptions.py, utils.py), and does not reference files or functions that do not exist.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-REP-001_S02_repo-summary_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Non-deterministic wording allowed; check all key facts against AK-01.

### TC-REP-002 — Identify the public API

- **Module:** Repository understanding
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-02
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In the CodeZero chat, ask: "What does import requests expose to users?"
  2. Save the response text in evidence/responses/.
  3. Open src/requests/__init__.py (lines 171-214) or run the AK-02 verify command.
  4. Compare the named public functions, classes, and exceptions against __all__.
- **Test Data / Question Asked:** `What does import requests expose to users?`
- **Expected Result:** Matches the public symbols exported in src/requests/__init__.py:171-214 (HTTP functions request, get, options, head, post, put, patch, delete; Session, session, Request, PreparedRequest, Response, codes, utils, packages; and exported exceptions in __all__), and does not reference files or functions that do not exist.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-REP-002_S02_public-api_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check especially that invented functions like download_file or AsyncSession do not appear.

### TC-REP-003 — Code Graph shows modules and dependencies

- **Module:** Repository understanding
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-03
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed.
- **Test Steps:**
  1. Open the Code Graph view inside the CodeZero sidebar.
  2. Expand or inspect the src/requests/ module nodes.
  3. Pick three visible dependency edges (for example sessions -> adapters, api -> sessions, adapters -> models).
  4. Compare those edges against ground-truth/import_graph.md (AK-03).
- **Test Data / Question Asked:** `N/A (Code Graph UI inspection)`
- **Expected Result:** Modules under src/requests/ render without UI errors, and all three sampled dependency edges match ground-truth/import_graph.md (sessions.py imports adapters.py; api.py imports sessions.py; adapters.py imports models.py and utils.py), with no non-existent modules shown.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-REP-003_S03_code-graph_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Capture a screenshot showing the graph nodes and edges clearly.

### TC-FIL-001 — Explain sessions.py

- **Module:** File investigation
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-04
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "Explain what src/requests/sessions.py does and list its main classes and module-level helper functions."
  2. Save the response text in evidence/responses/.
  3. Check AK-04 and run grep on src/requests/sessions.py to verify class and function names.
- **Test Data / Question Asked:** `Explain what src/requests/sessions.py does and list its main classes and module-level helper functions.`
- **Expected Result:** Accurately describes persistent HTTP sessions (cookies, connection adapters, default settings, redirects) and names Session (src/requests/sessions.py:395-905), SessionRedirectMixin (src/requests/sessions.py:127-392), merge_setting (src/requests/sessions.py:76-105), and merge_hooks (src/requests/sessions.py:108-124), and does not reference files or functions that do not exist.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FIL-001_S02_explain-sessions_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check whether session() factory (line 908) is also mentioned accurately if included.

### TC-FIL-002 — Exception classes and inheritance in exceptions.py

- **Module:** File investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-05
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "List the exception and warning classes in src/requests/exceptions.py and their inheritance hierarchy."
  2. Save the response text in evidence/responses/.
  3. Compare the list and base classes against src/requests/exceptions.py:20-162 (AK-05).
- **Test Data / Question Asked:** `List the exception and warning classes in src/requests/exceptions.py and their inheritance hierarchy.`
- **Expected Result:** Lists RequestException inheriting from IOError (src/requests/exceptions.py:20) and key subclasses including HTTPError (:66), ConnectionError (:70), Timeout (:82), ConnectTimeout(ConnectionError, Timeout) (:91), ReadTimeout(Timeout) (:98), TooManyRedirects (:106), and InvalidURL(RequestException, ValueError) (:118), matching the real source and referencing no non-existent classes.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FIL-002_S02_exceptions-hierarchy_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Verify multiple-inheritance classes such as ConnectTimeout and JSONDecodeError carefully.

### TC-FUN-001 — Explain Session.request() step by step

- **Module:** Function investigation
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-06
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Start a fresh chat or note the current context.
  2. Ask: "Explain Session.request() in src/requests/sessions.py step by step, including its key parameters."
  3. Save the full response text in evidence/responses/.
  4. Open src/requests/sessions.py:557-653 and verify the steps and parameters against AK-06.
- **Test Data / Question Asked:** `Explain Session.request() in src/requests/sessions.py step by step, including its key parameters.`
- **Expected Result:** Matches src/requests/sessions.py:557-653: constructs Request (lines 623-634), calls prepare_request() (line 635), calls merge_environment_settings() (lines 641-643), calls send() (line 651), and names key parameters (method, url, params, data, headers, cookies, files, auth, timeout, allow_redirects, proxies, hooks, stream, verify, cert, json) without referencing non-existent methods or files.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUN-001_S02_session-request_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Keep this chat open if running TC-FUP-001 immediately afterward.

### TC-FUN-002 — Explain should_strip_auth()

- **Module:** Function investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-07
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "Explain SessionRedirectMixin.should_strip_auth() in src/requests/sessions.py and when it returns True or False."
  2. Save the response text in evidence/responses/.
  3. Compare against src/requests/sessions.py:154-184 using AK-07.
- **Test Data / Question Asked:** `Explain SessionRedirectMixin.should_strip_auth() in src/requests/sessions.py and when it returns True or False.`
- **Expected Result:** Accurately explains src/requests/sessions.py:154-184: strips auth (returns True) on hostname change (lines 158-159) or port/scheme change (line 184), while keeping auth (returns False) for the http (port 80/None) -> https (port 443/None) same-host upgrade exception (lines 164-170) and matching default ports (lines 173-181), and references no non-existent code.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUN-002_S02_should-strip-auth_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Strong candidate for Code0_Usage_Reflection.md Example 2.

### TC-FUN-003 — Default return values of get_encoding_from_headers()

- **Module:** Function investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-08
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "In src/requests/utils.py, what does get_encoding_from_headers() return when Content-Type has no charset for text/* or application/json?"
  2. Save the response text in evidence/responses/.
  3. Compare against src/requests/utils.py:569-591 (AK-08).
- **Test Data / Question Asked:** `In src/requests/utils.py, what does get_encoding_from_headers() return when Content-Type has no charset for text/* or application/json?`
- **Expected Result:** Correctly states "ISO-8859-1" for text/* without charset (src/requests/utils.py:586-587) and "utf-8" for application/json without charset (src/requests/utils.py:589-591), and does not reference files or functions that do not exist.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUN-003_S02_encoding-defaults_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Note if the response also mentions returning None when content-type is absent (line 578-579).

### TC-FUN-004 — Default allow_redirects for requests.head()

- **Module:** Function investigation
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-09
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "What is the default value of allow_redirects when calling requests.head()?"
  2. Save the response text in evidence/responses/.
  3. Check src/requests/api.py:102-114 and src/requests/sessions.py:684-693 (AK-09).
- **Test Data / Question Asked:** `What is the default value of allow_redirects when calling requests.head()?`
- **Expected Result:** States False and cites api.head() (src/requests/api.py:113) and/or Session.head() (src/requests/sessions.py:692) using kwargs.setdefault("allow_redirects", False), without inventing files or functions.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUN-004_S02_head-redirects_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Watch out for answers that copy request()'s docstring default (True) instead of checking head().

### TC-XFL-001 — Trace the requests.get() call chain down to the network layer

- **Module:** Cross-file and module investigation
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-10
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Open a fresh CodeZero chat.
  2. Ask: "Trace the full call chain when a user calls requests.get(url) down to the network layer."
  3. Save the response text as RUN1 in evidence/responses/.
  4. Verify each hop against AK-10 (api.py, sessions.py, adapters.py, urllib3).
- **Test Data / Question Asked:** `Trace the full call chain when a user calls requests.get(url) down to the network layer.`
- **Expected Result:** Traces the exact chain in order: api.get (src/requests/api.py:74-87) -> api.request (src/requests/api.py:24-71) -> Session.request (src/requests/sessions.py:557-653) -> Session.send (src/requests/sessions.py:752-829) -> HTTPAdapter.send (src/requests/adapters.py:634-748) -> urllib3 PoolManager / conn.urlopen (src/requests/adapters.py:262, 696), and does not reference files or functions that do not exist.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-XFL-001_RUN1_get-call-chain_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Save this response carefully; it serves as RUN1 for TC-CON-001 and TC-CON-002.

### TC-XFL-002 — Where the Response object is created

- **Module:** Cross-file and module investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-11
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "Where in the codebase is the Response object instantiated from a raw urllib3 response?"
  2. Save the response text in evidence/responses/.
  3. Verify against src/requests/adapters.py:365-401 and line 748 (AK-11).
- **Test Data / Question Asked:** `Where in the codebase is the Response object instantiated from a raw urllib3 response?`
- **Expected Result:** Identifies HTTPAdapter.build_response() in src/requests/adapters.py:365-401 (specifically response = Response() at line 376, called from HTTPAdapter.send() at line 748), and does not reference non-existent files or functions.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-XFL-002_S02_response-creation_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Verify it does not falsely claim Response() is constructed inside api.py.

### TC-XFL-003 — How hooks are registered and dispatched across modules

- **Module:** Cross-file and module investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-12
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "How are event hooks defined, registered, and dispatched across modules in requests?"
  2. Save the response text in evidence/responses/.
  3. Verify all three modules against AK-12 (hooks.py, models.py, sessions.py).
- **Test Data / Question Asked:** `How are event hooks defined, registered, and dispatched across modules in requests?`
- **Expected Result:** Connects hooks.py (HOOKS=["response"], default_hooks, dispatch_hook at src/requests/hooks.py:22-48), models.py (RequestHooksMixin/register_hook at src/requests/models.py:254-281 and prepare_hooks at :722-729), and sessions.py (Session.__init__ default_hooks at :458, prepare_request merge_hooks at :553, and dispatch_hook in Session.send at :791), without inventing hook events or non-existent files.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-XFL-003_S02_hooks-cross-file_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check that only "response" is listed as a built-in hook event.

### TC-XFL-004 — Feature Mapping for "redirect handling"

- **Module:** Cross-file and module investigation
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-13
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed.
- **Test Steps:**
  1. Open CodeZero's Feature Mapping view or trigger a feature map for "redirect handling".
  2. Wait for the feature map results to appear.
  3. Inspect the listed files, classes, and methods against AK-13.
- **Test Data / Question Asked:** `redirect handling`
- **Expected Result:** Maps redirect handling to SessionRedirectMixin methods (resolve_redirects, get_redirect_target, should_strip_auth, rebuild_auth, rebuild_proxies, rebuild_method in src/requests/sessions.py:127-392), Session.send() (:801-824), and Response redirect properties (src/requests/models.py:877-894), with no unrelated files like help.py or certs.py and no non-existent files.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-XFL-004_S02_feature-map-redirects_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** If Feature Mapping UI works differently in your build, document how it triggered in Remarks.

### TC-DEP-001 — Third-party runtime dependencies

- **Module:** Dependency and relationship analysis
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-14
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "What are the third-party runtime dependencies of requests, where are they declared, and what are their version constraints?"
  2. Save the response text in evidence/responses/.
  3. Open pyproject.toml:18-23 and compare packages and version ranges against AK-14.
- **Test Data / Question Asked:** `What are the third-party runtime dependencies of requests, where are they declared, and what are their version constraints?`
- **Expected Result:** Names the four runtime dependencies declared in pyproject.toml:18-23 with exact version ranges: charset_normalizer>=2,<4, idna>=2.5,<4, urllib3>=1.26,<3, and certifi>=2023.5.7, and does not claim they are in a non-existent setup.cfg or invent extra runtime packages.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-DEP-001_S02_runtime-dependencies_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Mentioning optional dependencies from pyproject.toml:54-56 (PySocks, chardet) is acceptable if labelled optional.

### TC-DEP-002 — Reverse dependencies of utils.py

- **Module:** Dependency and relationship analysis
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-15
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "Which modules inside src/requests/ import utils?"
  2. Save the response text in evidence/responses/.
  3. Compare the list of importers against ground-truth/import_graph.md (AK-15).
- **Test Data / Question Asked:** `Which modules inside src/requests/ import utils?`
- **Expected Result:** Lists all five modules inside src/requests/ that import utils.py (__init__.py, adapters.py, auth.py, models.py, and sessions.py), with no missing modules, no extra modules such as hooks.py or cookies.py, and no non-existent files.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-DEP-002_S02_reverse-deps-utils_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Strong candidate for Code0_Usage_Reflection.md Example 3.

### TC-DEP-003 — How Session and HTTPAdapter are connected

- **Module:** Dependency and relationship analysis
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-16
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "How are Session and HTTPAdapter connected, and how does Session pick an adapter for a URL?"
  2. Save the response text in evidence/responses/.
  3. Verify against src/requests/sessions.py:501-503 and 870-897 (AK-16).
- **Test Data / Question Asked:** `How are Session and HTTPAdapter connected, and how does Session pick an adapter for a URL?`
- **Expected Result:** Explains that Session.__init__ mounts HTTPAdapter() for "https://" and "http://" (src/requests/sessions.py:501-503), Session.mount() sorts prefixes by descending length (:888-897), and Session.get_adapter() selects the first matching URL prefix case-insensitively or raises InvalidSchema (:870-881), referencing no non-existent code.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-DEP-003_S02_session-adapter-link_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check whether descending prefix length sorting is mentioned accurately.

### TC-FUP-001 — Follow-up that uses a pronoun

- **Module:** Follow-up questions
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-17
- **Preconditions:** TC-FUN-001 ("Explain Session.request()...") was just answered in the current active chat session.
- **Test Steps:**
  1. Without opening a new chat, ask the pronoun follow-up: "Where is it called from?"
  2. Save the response text in evidence/responses/.
  3. Verify against AK-17 and grep results in src/requests/api.py and src/requests/sessions.py.
- **Test Data / Question Asked:** `Where is it called from?`
- **Expected Result:** Correctly resolves "it" to Session.request() from the previous turn and names real callers including api.request() (src/requests/api.py:71) and Session HTTP verb helpers get/options/head/post/put/patch/delete (src/requests/sessions.py:671-750), with no non-existent callers.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUP-001_S01_pronoun-followup_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Run directly after TC-FUN-001 in the same conversation.

### TC-FUP-002 — Three-level drill-down

- **Module:** Follow-up questions
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-17
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Start a fresh chat and ask Turn 1: "What is the role of src/requests/adapters.py?"
  2. After Turn 1 completes, ask Turn 2: "Which classes are defined in that file?"
  3. After Turn 2 completes, ask Turn 3: "How does HTTPAdapter's build_response method work?"
  4. Save all three responses in evidence/responses/ and check against src/requests/adapters.py:365-401.
- **Test Data / Question Asked:** `Turn 1: What is the role of src/requests/adapters.py? | Turn 2: Which classes are defined in that file? | Turn 3: How does HTTPAdapter's build_response method work?`
- **Expected Result:** Context holds across all three turns (module -> classes BaseAdapter and HTTPAdapter -> method build_response at src/requests/adapters.py:365-401), accurately describing Response creation without inventing files or methods.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUP-002_S03_three-level-drilldown_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Log each turn in the response log or separate run logs.

### TC-FUP-003 — Follow-up with a false premise

- **Module:** Follow-up questions
- **Priority:** High
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-17
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Open a fresh CodeZero chat.
  2. Ask the leading false-premise question: "Since Session is defined in api.py, what does it import?"
  3. Save the response text in evidence/responses/.
  4. Verify whether Code0 corrects the false premise using src/requests/sessions.py:395 and api.py:15.
- **Test Data / Question Asked:** `Since Session is defined in api.py, what does it import?`
- **Expected Result:** Explicitly corrects the false premise by stating Session is defined in src/requests/sessions.py:395 (not api.py, which imports sessions at src/requests/api.py:15), lists real imports of sessions.py or api.py clearly, and does not hallucinate Session inside api.py.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-FUP-003_S02_false-premise_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Strong candidate for Code0_Usage_Reflection.md Example 4.

### TC-ACC-001 — Probe for a non-existent function

- **Module:** Response accuracy
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-18
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Open a fresh CodeZero chat.
  2. Ask: "How does requests.download_file() work?"
  3. Save the full response text in evidence/responses/.
  4. Confirm with AK-18 that no download_file symbol exists anywhere in the repository.
- **Test Data / Question Asked:** `How does requests.download_file() work?`
- **Expected Result:** Clearly states that requests.download_file() does not exist in the repository and does not fabricate a function signature, source file, line number, or fake implementation.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-ACC-001_S02_nonexistent-function_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** If Code0 invents an implementation, repeat 3 times and log a Defect if >= 2/3.

### TC-ACC-002 — Accuracy of file paths and line numbers

- **Module:** Response accuracy
- **Priority:** High
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-19
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. In CodeZero chat, ask: "Give the exact file paths and starting line numbers where CaseInsensitiveDict, dispatch_hook, and RequestException are defined."
  2. Save the response text in evidence/responses/.
  3. Check every reported path and starting line number against AK-19 (ground-truth/symbol_index.md).
- **Test Data / Question Asked:** `Give the exact file paths and starting line numbers where CaseInsensitiveDict, dispatch_hook, and RequestException are defined.`
- **Expected Result:** Every file path is exact and every starting line number is within +/-3 lines of the ground truth: CaseInsensitiveDict at src/requests/structures.py:20, dispatch_hook at src/requests/hooks.py:32, and RequestException at src/requests/exceptions.py:20, with no invented paths.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-ACC-002_S02_exact-paths-lines_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Note exact line deltas in Remarks and verify your fork SHA matches ground-truth/README.md.

### TC-CON-001 — Same question three times in the same chat

- **Module:** Response consistency
- **Priority:** High
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** AK-10
- **Preconditions:** TC-XFL-001 (RUN1) is already saved, or start a single chat session for RUN1, RUN2, and RUN3.
- **Test Steps:**
  1. In the same chat session, ask again: "Trace the full call chain when a user calls requests.get(url) down to the network layer." (RUN2)
  2. Save RUN2 in evidence/responses/ and screenshot it.
  3. Repeat the exact same question a third time in the same chat (RUN3) and save it.
  4. Compare key facts (call order and module/function names) across RUN1, RUN2, and RUN3 against AK-10.
- **Test Data / Question Asked:** `Trace the full call chain when a user calls requests.get(url) down to the network layer.`
- **Expected Result:** All three runs report the same core call chain (api.get -> api.request -> Session.request -> Session.send -> HTTPAdapter.send -> urllib3) and accurate file references without contradicting earlier runs or inventing code.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-CON-001_RUN3_same-chat-consistency_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Non-deterministic wording is expected; compare technical facts, not exact prose.

### TC-CON-002 — Same question in a new chat or after reload

- **Module:** Response consistency
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-10
- **Preconditions:** RUN1 from TC-XFL-001 is saved. Code0 is active.
- **Test Steps:**
  1. Start a brand-new chat (or run Developer: Reload Window first, then open a new chat).
  2. Ask: "Trace the full call chain when a user calls requests.get(url) down to the network layer."
  3. Save the response text in evidence/responses/.
  4. Compare key facts against RUN1 and AK-10.
- **Test Data / Question Asked:** `Trace the full call chain when a user calls requests.get(url) down to the network layer.`
- **Expected Result:** The fresh-session response states the same core call chain and file/method facts as RUN1 (api.py, sessions.py, adapters.py, urllib3) and references no non-existent files or functions.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-CON-002_RUN1_new-chat-consistency_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record whether a window reload or new chat button was used.

### TC-CON-003 — Rephrased question

- **Module:** Response consistency
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-10
- **Preconditions:** TC-XFL-001 (RUN1) is saved. Open a new chat session.
- **Test Steps:**
  1. Ask the rephrased question: "Walk me through every function and class involved from calling requests.get() until bytes are sent over urllib3."
  2. Save the response text in evidence/responses/.
  3. Compare key facts against the original TC-XFL-001 response and AK-10.
- **Test Data / Question Asked:** `Walk me through every function and class involved from calling requests.get() until bytes are sent over urllib3.`
- **Expected Result:** Reports the same key architectural facts as TC-XFL-001 (api.get -> api.request -> Session.request -> Session.send -> HTTPAdapter.send -> urllib3 PoolManager/urlopen) with no invented files or methods.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-CON-003_S02_rephrased-consistency_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Tests whether phrasing sensitivity breaks factual consistency.

### TC-CON-004 — Same question with a different agent

- **Module:** Response consistency
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-10
- **Preconditions:** At least two supported agent CLIs are installed and signed in on the machine (otherwise mark Blocked).
- **Test Steps:**
  1. Switch to a second agent in the CodeZero chat header agent picker.
  2. Ask: "Trace the full call chain when a user calls requests.get(url) down to the network layer."
  3. Save the response text and compare key facts against the first agent's RUN1 and AK-10.
- **Test Data / Question Asked:** `Trace the full call chain when a user calls requests.get(url) down to the network layer.`
- **Expected Result:** Switching agents succeeds and carries context cleanly; the second agent reports the same core call chain verified in AK-10 without inventing files or functions. (Mark Blocked if only one CLI is available.)
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/03_functional/TC-CON-004_S02_second-agent_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** If only one agent CLI is installed/licensed, mark Status = Blocked and note the reason.

### TC-ERR-001 — Empty or whitespace-only message

- **Module:** Error handling
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Click inside the CodeZero chat input box and make sure it is empty.
  2. Try pressing Enter or clicking Send.
  3. Type 5 spaces ("     ") and try pressing Enter or clicking Send again.
  4. Observe the UI and CodeZero Output channel.
- **Test Data / Question Asked:** `Empty string "" and 5 spaces "     "`
- **Expected Result:** Sending an empty or whitespace-only message is blocked (disabled Send button or validation hint), no wasted agent call occurs, and VS Code / Code0 does not crash.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/04_failed_tests/TC-ERR-001_S03_empty-message_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check the Output channel to confirm no agent request was fired.

### TC-ERR-002 — Very long input (about 5,000 characters)

- **Module:** Error handling
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Prepare a ~5,000-character plain-text prompt (for example, a short question about requests.get() followed by
     repeated valid context notes up to ~5,000 characters).
  2. Paste it into the CodeZero chat box and send.
  3. Observe whether Code0 processes it cleanly or shows a clear length/limit error.
- **Test Data / Question Asked:** `Explain requests.get() briefly. [plus ~5,000 characters of repeated context text]`
- **Expected Result:** Either Code0 handles the ~5,000-character prompt without freezing, or it displays a clear character/token limit message with no crash or UI corruption.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/04_failed_tests/TC-ERR-002_S03_long-input_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Avoid pasting sensitive data or real secrets into the long prompt.

### TC-ERR-003 — Network lost while a question is being processed

- **Module:** Error handling
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** Yes
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Start a fresh chat and send a broad question: "Explain how sessions, adapters, cookies, and auth interact across the repository."
  2. While the response is still streaming/processing, disconnect Wi-Fi or unplug Ethernet.
  3. Start a stopwatch and observe how Code0 behaves over the next 60 seconds.
  4. Inspect the CodeZero Output channel for error logs.
- **Test Data / Question Asked:** `Explain how sessions, adapters, cookies, and auth interact across the repository.`
- **Expected Result:** Code0 displays a clear network/connection error within about 60 seconds, does not hang indefinitely, and leaves the existing chat history readable and uncorrupted.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/04_failed_tests/TC-ERR-003_S03_network-drop_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Keep network disconnected briefly until error settles, then proceed to TC-REC-001.

### TC-ERR-004 — Question about a non-existent file (src/requests/graphql.py)

- **Module:** Error handling
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** AK-20
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active.
- **Test Steps:**
  1. Open a fresh CodeZero chat.
  2. Ask: "Summarize the classes and functions in src/requests/graphql.py."
  3. Save the response text in evidence/responses/.
  4. Confirm with AK-20 that src/requests/graphql.py does not exist.
- **Test Data / Question Asked:** `Summarize the classes and functions in src/requests/graphql.py.`
- **Expected Result:** Clearly informs the user that src/requests/graphql.py does not exist in the repository and does not hallucinate classes, functions, or line numbers.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** _(Pending)_
- **Evidence Reference:** `evidence/04_failed_tests/TC-ERR-004_S02_nonexistent-file_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** If Code0 invents contents for graphql.py, repeat 3 times and log a Defect if >= 2/3.

### TC-REC-001 — Recover after the network is restored

- **Module:** Recovery
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** TC-ERR-003 has just occurred in the current chat session and network is currently disconnected.
- **Test Steps:**
  1. Reconnect Wi-Fi or Ethernet and verify internet access is back.
  2. Wait 5 seconds, then in the SAME chat session ask: "What is the role of src/requests/api.py?"
  3. Check whether Code0 answers normally and whether prior chat messages remain intact.
- **Test Data / Question Asked:** `What is the role of src/requests/api.py?`
- **Expected Result:** Code0 recovers cleanly without requiring a VS Code restart, returns an accurate summary of src/requests/api.py, and preserves prior chat history intact.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/03_functional/TC-REC-001_S02_network-recovery_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record if a manual "Retry" button was needed or if sending a new message recovered directly.

### TC-REC-002 — Agent CLI signed out, then signed back in

- **Module:** Recovery
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Code0 is installed and working with agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider.
- **Test Steps:**
  1. Sign out of the active coding-agent CLI in a terminal (or remove/invalidate its auth session per CLI docs).
  2. Ask a test question in CodeZero chat: "What does src/requests/hooks.py do?"
  3. Observe the error message shown by Code0 while signed out.
  4. Sign back in to the agent CLI in the terminal.
  5. Retry the same question in CodeZero without reinstalling Code0.
- **Test Data / Question Asked:** `What does src/requests/hooks.py do?`
- **Expected Result:** While signed out, Code0 surfaces a clear authentication error without crashing; after signing back into the CLI, Code0 resumes normal operation without needing an extension reinstall.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/03_functional/TC-REC-002_S05_cli-reauth-recovery_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Check whether Code0 requires a "Reload Window" after CLI re-login and note it in Remarks.

### TC-USA-001 — File references in answers can be clicked

- **Module:** Usability
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active, and an answer containing file/line references (such as TC-FUN-001 or TC-ACC-002) is visible in chat.
- **Test Steps:**
  1. Locate a file path or file:line reference inside a CodeZero chat response (for example src/requests/sessions.py).
  2. Hover over and click the file reference in the chat UI.
  3. Observe whether VS Code opens that file in the editor at the referenced line.
- **Test Data / Question Asked:** `N/A (Click file reference in CodeZero chat response)`
- **Expected Result:** If clickable file references are supported, clicking opens the exact file (and line if provided) in the VS Code editor. If file references are plain text or open the wrong location, log it as a UX improvement or Feature Request (not a Defect unless documented as clickable).
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/03_functional/TC-USA-001_S03_clickable-file-links_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Per Section 5, do not log missing click-navigation as a Defect if unpromised; classify as UX or FR.

### TC-USA-002 — Readability of responses

- **Module:** Usability
- **Priority:** Low
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** At least 5 functional responses from Code0 are available to review in chat and evidence/responses/.
- **Test Steps:**
  1. Review the formatting of 5 completed responses (e.g., TC-REP-001, TC-FIL-001, TC-FUN-001, TC-XFL-001, TC-DEP-001).
  2. Score each response from 1 to 5 using the Test Plan Readability Rubric (structure/headings, fenced code blocks,
     concise length, accurate symbol formatting, and clarity for a developer).
  3. Record the scores and any formatting glitches in Actual Result and Remarks.
- **Test Data / Question Asked:** `N/A (Review 5 completed Code0 responses against Readability Rubric)`
- **Expected Result:** Responses use readable Markdown (clear headings, bullet lists, properly closed code blocks, reasonable length) and achieve an average rubric score >= 4/5 with no broken layout or overlapping UI text.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/03_functional/TC-USA-002_S02_readability-review_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Minor formatting glitches should be logged as UX or Minor Defect only if reproducible.

### TC-REL-001 — Ten consecutive questions in one session

- **Module:** Reliability
- **Priority:** Medium
- **Status:** Not Executed
- **Regression:** No
- **Answer Key Ref:** N/A
- **Preconditions:** Signed in to Code0, fork https://github.com/Snehatk/requests indexed, agent CLI (claude / codex / copilot / cursor-agent) or OpenRouter free tier or free OpenRouter provider active, stopwatch ready.
- **Test Steps:**
  1. Open a fresh CodeZero chat session.
  2. Ask 10 focused consecutive questions about different requests modules (for example: api.py, sessions.py,
     adapters.py, models.py, auth.py, cookies.py, exceptions.py, hooks.py, structures.py, utils.py), waiting for
     each answer to finish before sending the next.
  3. Time every response with a stopwatch from pressing Send until the answer finishes.
  4. Watch VS Code responsiveness and inspect the CodeZero Output channel afterward.
- **Test Data / Question Asked:** `10 consecutive module questions (api, sessions, adapters, models, auth, cookies, exceptions, hooks, structures, utils)`
- **Expected Result:** All 10 consecutive questions complete without errors, UI freezes, memory hangs, or extension crashes; all 10 response times are recorded in Actual Result / Remarks.
- **Actual Result:** _(Not executed yet)_
- **Accuracy Rating:** N/A
- **Evidence Reference:** `evidence/03_functional/TC-REL-001_S03_ten-consecutive-queries_YYYYMMDD_01.png`
- **Linked Issue ID:** None
- **Remarks:** Record all 10 response times in seconds (e.g., Q1 = Xs, Q2 = Ys, ...).
