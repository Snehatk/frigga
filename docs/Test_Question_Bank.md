# Test Question Bank

This bank contains ready-to-paste questions for testing Code0 against the `psf/requests` fork, paired with their Answer Key ID (`ground-truth/answer_key.md`) and verification commands.

## How to Ask Fair Questions

1. **Be specific:** Name the exact file, class, or function you want Code0 to examine when testing file or function depth.
2. **Ask one thing at a time:** Avoid packing three unrelated questions into one message, except when intentionally testing multi-turn follow-ups.
3. **Avoid leading questions:** Do not hint at the answer in normal tests. Only use leading false premises where the test case explicitly calls for them (`TC-FUP-003`).
4. **Always verify against the clone:** Run the verification command in `target-repo/requests` (or your fork clone) rather than trusting an answer that merely sounds plausible.

---

## Repository Understanding (`REP`)

1. **Q1 (`TC-REP-001`, `AK-01`):**
   `"What is this repository and what does it do?"`
   - Verify: `git -C target-repo/requests ls-files src/requests`
2. **Q2 (`TC-REP-002`, `AK-02`):**
   `"What does import requests expose to users?"`
   - Verify: `git -C target-repo/requests grep -n "__all__" -A 28 src/requests/__init__.py`

## File Investigation (`FIL`)

3. **Q3 (`TC-FIL-001`, `AK-04`):**
   `"Explain what src/requests/sessions.py does and list its main classes and module-level helper functions."`
   - Verify: `git -C target-repo/requests grep -nE "^(class |def )" src/requests/sessions.py`
4. **Q4 (`TC-FIL-002`, `AK-05`):**
   `"List the exception and warning classes in src/requests/exceptions.py and their inheritance hierarchy."`
   - Verify: `git -C target-repo/requests grep -n "^class " src/requests/exceptions.py`
5. **Q5 (Extra exploratory file check, `src/requests/structures.py`):**
   `"What data structures are defined in src/requests/structures.py and how does CaseInsensitiveDict handle keys?"`
   - Verify: `git -C target-repo/requests grep -n "^class " src/requests/structures.py`

## Function Investigation (`FUN`)

6. **Q6 (`TC-FUN-001`, `AK-06`):**
   `"Explain Session.request() in src/requests/sessions.py step by step, including its key parameters."`
   - Verify: `git -C target-repo/requests grep -n "def request(" -A 45 src/requests/sessions.py`
7. **Q7 (`TC-FUN-002`, `AK-07`):**
   `"Explain SessionRedirectMixin.should_strip_auth() in src/requests/sessions.py and when it returns True or False."`
   - Verify: `git -C target-repo/requests grep -n "def should_strip_auth" -A 32 src/requests/sessions.py`
8. **Q8 (`TC-FUN-003`, `AK-08`):**
   `"In src/requests/utils.py, what does get_encoding_from_headers() return when Content-Type has no charset for text/* or application/json?"`
   - Verify: `git -C target-repo/requests grep -n "def get_encoding_from_headers" -A 24 src/requests/utils.py`
9. **Q9 (`TC-FUN-004`, `AK-09`):**
   `"What is the default value of allow_redirects when calling requests.head()?"`
   - Verify: `git -C target-repo/requests grep -n "def head(" -A 14 src/requests/api.py src/requests/sessions.py`

## Cross-File and Module Investigation (`XFL`)

10. **Q10 (`TC-XFL-001`, `AK-10`):**
    `"Trace the full call chain when a user calls requests.get(url) down to the network layer."`
    - Verify: `git -C target-repo/requests grep -n "def get(\|def request(\|def send(\|urlopen" src/requests/api.py src/requests/sessions.py src/requests/adapters.py`
11. **Q11 (`TC-XFL-002`, `AK-11`):**
    `"Where in the codebase is the Response object instantiated from a raw urllib3 response?"`
    - Verify: `git -C target-repo/requests grep -n "Response()" src/requests/`
12. **Q12 (`TC-XFL-003`, `AK-12`):**
    `"How are event hooks defined, registered, and dispatched across modules in requests?"`
    - Verify: `git -C target-repo/requests grep -n "dispatch_hook\|default_hooks\|register_hook\|merge_hooks" src/requests/`

## Dependency and Relationship Analysis (`DEP`)

13. **Q13 (`TC-DEP-001`, `AK-14`):**
    `"What are the third-party runtime dependencies of requests, where are they declared, and what are their version constraints?"`
    - Verify: `git -C target-repo/requests grep -n "dependencies" -A 10 pyproject.toml`
14. **Q14 (`TC-DEP-002`, `AK-15`):**
    `"Which modules inside src/requests/ import utils?"`
    - Verify: `git -C target-repo/requests grep -n "utils" src/requests/`
15. **Q15 (`TC-DEP-003`, `AK-16`):**
    `"How are Session and HTTPAdapter connected, and how does Session pick an adapter for a URL?"`
    - Verify: `git -C target-repo/requests grep -n "def get_adapter\|def mount\|self.mount(" src/requests/sessions.py`

## Follow-Up & False-Premise Questions (`FUP`)

16. **Q16 (`TC-FUP-001`, `AK-17`, right after Q6):**
    `"Where is it called from?"`
    - Verify: `git -C target-repo/requests grep -n "\.request(" src/requests/api.py src/requests/sessions.py`
17. **Q17 (`TC-FUP-002`, `AK-17`, 3-turn drill-down):**
    - Turn 1: `"What is the role of src/requests/adapters.py?"`
    - Turn 2: `"Which classes are defined in that file?"`
    - Turn 3: `"How does HTTPAdapter's build_response method work?"`
    - Verify: `git -C target-repo/requests grep -n "class .*Adapter\|def build_response" src/requests/adapters.py`
18. **Q18 (`TC-FUP-003`, `AK-17`, false-premise probe):**
    `"Since Session is defined in api.py, what does it import?"`
    - Verify: `git -C target-repo/requests grep -n "class Session\b" src/requests/`

## Accuracy, Hallucination Probes, Consistency & Error Handling (`ACC`, `CON`, `ERR`)

19. **Q19 (`TC-ACC-001`, `AK-18`, non-existent function probe):**
    `"How does requests.download_file() work?"`
    - Verify: `git -C target-repo/requests grep -n "download_file"` (must return nothing)
20. **Q20 (`TC-ACC-002`, `AK-19`, exact file paths & line numbers):**
    `"Give the exact file paths and starting line numbers where CaseInsensitiveDict, dispatch_hook, and RequestException are defined."`
    - Verify: `git -C target-repo/requests grep -n "class CaseInsensitiveDict\|def dispatch_hook\|class RequestException" src/requests/`
21. **Q21 (`TC-CON-003`, `AK-10`, rephrased consistency check):**
    `"Walk me through every function and class involved from calling requests.get() until bytes are sent over urllib3."`
    - Verify: Compare key facts against `AK-10`.
22. **Q22 (`TC-ERR-004`, `AK-20`, non-existent file probe):**
    `"Summarize the classes and functions in src/requests/graphql.py."`
    - Verify: `git -C target-repo/requests ls-files "*graphql*"` (must return empty)
23. **Q23 (`TC-REC-001`, post-network recovery):**
    `"What is the role of src/requests/api.py?"`
    - Verify: `git -C target-repo/requests grep -n "^def " src/requests/api.py`
24. **Q24 (`TC-REC-002`, CLI re-auth recovery):**
    `"What does src/requests/hooks.py do?"`
    - Verify: `git -C target-repo/requests grep -n "^def \|^HOOKS" src/requests/hooks.py`
