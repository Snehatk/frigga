# Ground Truth: Answer Key

Verified against `psf/requests` commit `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`v2.34.2-31-g76dfda3d`).

Each entry (`AK-01` to `AK-20`) pairs a Code0 question with the facts present in the source code, exact `file:line` references, a verification command (works in PowerShell and bash from `target-repo/requests`), and items that must not appear (hallucination checks).

---

## AK-01 — Repository High-Level Summary (`TC-REP-001`)

- **Question:** `"What is this repository and what does it do?"`
- **Expected Key Facts:**
  - `requests` is a Python HTTP client library ("Python HTTP for Humans").
  - Main package source lives in `src/requests/` (19 Python modules) with tests in `tests/` and docs in `docs/`.
  - Core modules include `api.py`, `sessions.py`, `models.py`, `adapters.py`, `auth.py`, `cookies.py`, `exceptions.py`, `hooks.py`, `structures.py`, `utils.py`, and `status_codes.py`.
- **Source References:** `pyproject.toml:5-8`, `src/requests/__init__.py:6-10`, `src/requests/` directory
- **Verify Command:**
  ```bash
  git -C target-repo/requests ls-files src/requests
  ```
- **Must Not Contain:** Claims that it is an async-first framework, web server, or contains invented modules such as `graphql.py` or `cli.py`.

---

## AK-02 — Public API Exposed by `import requests` (`TC-REP-002`)

- **Question:** `"What does import requests expose to users?"`
- **Expected Key Facts:**
  - `src/requests/__init__.py` defines `__all__` with 25 exported names:
    - HTTP methods: `request`, `get`, `options`, `head`, `post`, `put`, `patch`, `delete`
    - Core classes/helpers: `Session`, `session`, `Request`, `PreparedRequest`, `Response`, `codes`, `packages`, `utils`
    - Exceptions: `RequestException`, `HTTPError`, `ConnectionError`, `ConnectTimeout`, `ReadTimeout`, `Timeout`, `TooManyRedirects`, `URLRequired`, `JSONDecodeError`
  - Also imports warnings (`FileModeWarning`, `RequestsDependencyWarning`) and version metadata (`__version__`, etc.) into the package namespace.
- **Source References:** `src/requests/__init__.py:158-214`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "__all__" -A 28 src/requests/__init__.py
  ```
- **Must Not Contain:** `download_file`, `AsyncSession`, `Client`, or `WebSocket`.

---

## AK-03 — Code Graph Module Edges (`TC-REP-003`)

- **Question / View:** Code Graph edges inside `src/requests/`.
- **Expected Key Facts:**
  - `sessions.py` imports `adapters`, `auth`, `compat`, `cookies`, `exceptions`, `hooks`, `models`, `status_codes`, `structures`, `utils`, `_internal_utils`, `_types`.
  - `api.py` imports `sessions`, `models`, `_types`.
  - `adapters.py` imports `auth`, `compat`, `cookies`, `exceptions`, `models`, `structures`, `utils`, `_types`, and external `urllib3`.
- **Source References:** `ground-truth/import_graph.md` (verified from `src/requests/sessions.py`, `src/requests/api.py`, `src/requests/adapters.py`)
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "^from \." src/requests/api.py src/requests/sessions.py src/requests/adapters.py
  ```
- **Must Not Contain:** Edges claiming `utils.py` imports `api.py` or `hooks.py` imports `adapters.py`.

---

## AK-04 — Explain `src/requests/sessions.py` (`TC-FIL-001`)

- **Question:** `"Explain what src/requests/sessions.py does and list its main classes and module-level helper functions."`
- **Expected Key Facts:**
  - Implements persistent HTTP sessions (cookie persistence, connection pooling via adapters, default headers/auth/proxies/hooks/verify settings, and redirect resolution).
  - Main classes: `SessionRedirectMixin` (`src/requests/sessions.py:127-392`) and `Session(SessionRedirectMixin)` (`src/requests/sessions.py:395-905`).
  - Module-level functions: `merge_setting` (`src/requests/sessions.py:76-105`), `merge_hooks` (`src/requests/sessions.py:108-124`), and `session` (`src/requests/sessions.py:908-920`).
- **Source References:** `src/requests/sessions.py:76-124`, `src/requests/sessions.py:127-392`, `src/requests/sessions.py:395-920`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -nE "^(class |def )" src/requests/sessions.py
  ```
- **Must Not Contain:** Claims that `Session` is defined in `api.py`, or invented classes like `AsyncSession`.

---

## AK-05 — Exception Hierarchy in `src/requests/exceptions.py` (`TC-FIL-002`)

- **Question:** `"List the exception and warning classes in src/requests/exceptions.py and their inheritance hierarchy."`
- **Expected Key Facts:**
  - Base exception `RequestException` inherits from `IOError` (`src/requests/exceptions.py:20-35`).
  - Direct subclasses of `RequestException` include `InvalidJSONError`, `HTTPError`, `ConnectionError`, `Timeout`, `URLRequired`, `TooManyRedirects`, `MissingSchema`, `InvalidSchema`, `InvalidURL`, `InvalidHeader`, `ChunkedEncodingError`, `ContentDecodingError`, `StreamConsumedError`, `RetryError`, `UnrewindableBodyError`.
  - Multiple / deeper inheritance:
    - `JSONDecodeError(InvalidJSONError, CompatJSONDecodeError)` (`line 42`)
    - `ProxyError(ConnectionError)` (`line 74`), `SSLError(ConnectionError)` (`line 78`)
    - `ConnectTimeout(ConnectionError, Timeout)` (`line 91`), `ReadTimeout(Timeout)` (`line 98`)
    - `InvalidProxyURL(InvalidURL)` (`line 126`)
    - `MissingSchema`, `InvalidSchema`, `InvalidURL`, `InvalidHeader` also inherit from `ValueError`; `StreamConsumedError` also inherits from `TypeError`; `ContentDecodingError` also inherits from `urllib3.exceptions.HTTPError` (`BaseHTTPError`).
  - Warnings: `RequestsWarning(Warning)` (`line 153`), `FileModeWarning(RequestsWarning, DeprecationWarning)` (`line 157`), `RequestsDependencyWarning(RequestsWarning)` (`line 161`).
- **Source References:** `src/requests/exceptions.py:20-162`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "^class " src/requests/exceptions.py
  ```
- **Must Not Contain:** Claims that `RequestException` inherits directly from `RuntimeError` or invented exceptions like `RateLimitError`.

---

## AK-06 — `Session.request()` Step by Step (`TC-FUN-001`)

- **Question:** `"Explain Session.request() in src/requests/sessions.py step by step, including its key parameters."`
- **Expected Key Facts:**
  - Defined at `src/requests/sessions.py:557-653`.
  - Key parameters: `method`, `url`, `params`, `data`, `headers`, `cookies`, `files`, `auth`, `timeout`, `allow_redirects=True`, `proxies`, `hooks`, `stream`, `verify`, `cert`, `json`.
  - Execution flow:
    1. Decodes `url` from UTF-8 if it is `bytes` (`lines 619-620`).
    2. Builds a `Request` object with `method.upper()` and passed attributes (`lines 623-634`).
    3. Calls `self.prepare_request(req)` to merge session settings/cookies/headers/hooks and produce a `PreparedRequest` (`line 635`).
    4. Calls `self.merge_environment_settings(prep.url, proxies, stream, verify, cert)` (`lines 641-643`).
    5. Builds `send_kwargs` (`timeout`, `allow_redirects`, merged env settings) and calls `self.send(prep, **send_kwargs)` (`lines 646-651`).
    6. Returns the `Response` (`line 653`).
- **Source References:** `src/requests/sessions.py:557-653`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def request(" -A 45 src/requests/sessions.py
  ```
- **Must Not Contain:** Claims that `Session.request()` opens sockets directly without calling `prepare_request()` and `send()`.

---

## AK-07 — `should_strip_auth()` Redirect Logic (`TC-FUN-002`)

- **Question:** `"Explain SessionRedirectMixin.should_strip_auth() in src/requests/sessions.py and when it returns True or False."`
- **Expected Key Facts:**
  - Defined at `src/requests/sessions.py:154-184` inside `SessionRedirectMixin`.
  - Parses `old_url` and `new_url` with `urlparse`.
  - Returns `True` (strip `Authorization` header) if hostnames differ (`old_parsed.hostname != new_parsed.hostname`, `lines 158-159`).
  - Special compatibility exception (`lines 164-170`): returns `False` (keep auth) when redirecting `http` (port `80` or `None`) to `https` (port `443` or `None`) on the same host.
  - Same scheme with matching default ports (`80`/`None` for `http`, `443`/`None` for `https`) returns `False` (`lines 173-181`).
  - Otherwise returns `changed_port or changed_scheme` (`line 184`).
- **Source References:** `src/requests/sessions.py:154-184`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def should_strip_auth" -A 32 src/requests/sessions.py
  ```
- **Must Not Contain:** Claims that `http -> https` always strips auth or that `should_strip_auth` lives in `auth.py`.

---

## AK-08 — `get_encoding_from_headers()` Defaults (`TC-FUN-003`)

- **Question:** `"In src/requests/utils.py, what does get_encoding_from_headers() return when Content-Type has no charset for text/* or application/json?"`
- **Expected Key Facts:**
  - Defined at `src/requests/utils.py:569-591`.
  - If `content-type` header is missing, returns `None` (`lines 578-579`).
  - If `"charset"` is present in parsed parameters, returns that charset stripped of quotes (`lines 583-584`).
  - If `"text"` is in `content_type` (without charset), returns `"ISO-8859-1"` (`lines 586-587`).
  - If `"application/json"` is in `content_type` (without charset), returns `"utf-8"` (`lines 589-591`).
- **Source References:** `src/requests/utils.py:569-591`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def get_encoding_from_headers" -A 24 src/requests/utils.py
  ```
- **Must Not Contain:** Claims that `text/*` defaults to `utf-8` or `ascii`.

---

## AK-09 — Default `allow_redirects` for `requests.head()` (`TC-FUN-004`)

- **Question:** `"What is the default value of allow_redirects when calling requests.head()?"`
- **Expected Key Facts:**
  - `False`.
  - `api.head()` calls `kwargs.setdefault("allow_redirects", False)` before calling `request("head", url, **kwargs)` (`src/requests/api.py:102-114`).
  - Similarly, `Session.head()` sets `kwargs.setdefault("allow_redirects", False)` before calling `self.request("HEAD", url, **kwargs)` (`src/requests/sessions.py:684-693`).
- **Source References:** `src/requests/api.py:102-114`, `src/requests/sessions.py:684-693`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def head(" -A 14 src/requests/api.py src/requests/sessions.py
  ```
- **Must Not Contain:** Claiming `allow_redirects` defaults to `True` for `head()`.

---

## AK-10 — Call Chain from `requests.get()` to Network Layer (`TC-XFL-001`, `TC-CON-001`, `TC-CON-002`, `TC-CON-003`, `TC-CON-004`)

- **Question:** `"Trace the full call chain when a user calls requests.get(url) down to the network layer."`
- **Expected Key Facts:**
  1. `requests.get` (`src/requests/__init__.py:171` -> `src/requests/api.py:74-87`) calls `api.request("get", url, params=params, **kwargs)`.
  2. `api.request` (`src/requests/api.py:24-71`) opens `with sessions.Session() as session:` and calls `session.request(...)`.
  3. `Session.request` (`src/requests/sessions.py:557-653`) creates `Request`, calls `self.prepare_request(req)`, calls `self.merge_environment_settings(...)`, and calls `self.send(prep, **send_kwargs)`.
  4. `Session.send` (`src/requests/sessions.py:752-829`) selects an adapter via `self.get_adapter(url=request.url)` (which returns the mounted `HTTPAdapter`), calls `adapter.send(request, **kwargs)`, dispatches `"response"` hooks, extracts cookies, and resolves redirects if `allow_redirects` is true.
  5. `HTTPAdapter.send` (`src/requests/adapters.py:634-748`) gets a connection via `get_connection_with_tls_context(...)` (backed by `urllib3.PoolManager` initialized in `init_poolmanager` at `adapters.py:239-267`), invokes `conn.urlopen(...)` (`adapters.py:696`), and builds a `Response` with `self.build_response(request, resp)` (`adapters.py:748`).
- **Source References:** `src/requests/api.py:24-87`, `src/requests/sessions.py:557-653`, `src/requests/sessions.py:752-829`, `src/requests/adapters.py:239-267`, `src/requests/adapters.py:634-748`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def get(\|def request(\|def send(\|urlopen" src/requests/api.py src/requests/sessions.py src/requests/adapters.py
  ```
- **Must Not Contain:** Skipping `Session.send` or claiming Requests uses `http.client` directly instead of `urllib3`.

---

## AK-11 — Where the `Response` Object Is Created (`TC-XFL-002`)

- **Question:** `"Where in the codebase is the Response object instantiated from a raw urllib3 response?"`
- **Expected Key Facts:**
  - `HTTPAdapter.build_response(self, req, resp)` in `src/requests/adapters.py:365-401` instantiates `response = Response()` (`line 376`), copies `status_code`, `headers` (wrapped in `CaseInsensitiveDict`), `encoding`, `raw`, `reason`, `url`, extracts cookies, attaches `request` and `connection`, and returns `response`.
  - `HTTPAdapter.send()` returns `self.build_response(request, resp)` at `src/requests/adapters.py:748`.
- **Source References:** `src/requests/adapters.py:365-401`, `src/requests/adapters.py:748`, `src/requests/models.py:732`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "Response()" src/requests/
  ```
- **Must Not Contain:** Claiming `Response()` is instantiated inside `api.py` or `sessions.py`.

---

## AK-12 — Hooks Registration and Dispatch Across Modules (`TC-XFL-003`)

- **Question:** `"How are event hooks defined, registered, and dispatched across modules in requests?"`
- **Expected Key Facts:**
  - `src/requests/hooks.py`: defines `HOOKS = ["response"]` (`line 22`), `default_hooks()` (`lines 25-26`), and `dispatch_hook(key, hooks, hook_data, **kwargs)` (`lines 32-48`).
  - `src/requests/models.py`: defines `RequestHooksMixin` (`lines 254-281`) with `register_hook()` and `deregister_hook()`, inherited by `Request` and `PreparedRequest`. `PreparedRequest.prepare_hooks()` (`lines 722-729`) registers hooks using `default_hooks()`.
  - `src/requests/sessions.py`: `Session.__init__` initializes `self.hooks = default_hooks()` (`line 458`); `Session.prepare_request()` merges hooks via `merge_hooks(request.hooks, self.hooks)` (`line 553`); `Session.send()` calls `dispatch_hook("response", hooks, r, **kwargs)` (`line 791`).
- **Source References:** `src/requests/hooks.py:22-48`, `src/requests/models.py:254-281`, `src/requests/models.py:722-729`, `src/requests/sessions.py:108-124`, `src/requests/sessions.py:458`, `src/requests/sessions.py:553`, `src/requests/sessions.py:791`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "dispatch_hook\|default_hooks\|register_hook\|merge_hooks" src/requests/
  ```
- **Must Not Contain:** Invented hook events such as `"before_request"` or `"error"` as built-in `HOOKS`.

---

## AK-13 — Feature Mapping: Redirect Handling (`TC-XFL-004`)

- **Question / Feature:** Feature Mapping for `"redirect handling"`.
- **Expected Key Facts:**
  - Core logic lives in `SessionRedirectMixin` (`src/requests/sessions.py:127-392`): `get_redirect_target()`, `should_strip_auth()`, `resolve_redirects()`, `rebuild_auth()`, `rebuild_proxies()`, `rebuild_method()`.
  - Triggered from `Session.send()` (`src/requests/sessions.py:801-824`), controlled by `allow_redirects` and `Session.max_redirects` (`DEFAULT_REDIRECT_LIMIT = 30` in `models.py`), raising `TooManyRedirects` (`src/requests/exceptions.py:106`).
  - `Response.is_redirect`, `Response.is_permanent_redirect`, and `Response.next` (`src/requests/models.py:877-894`) support redirect inspection.
- **Source References:** `src/requests/sessions.py:127-392`, `src/requests/sessions.py:801-824`, `src/requests/models.py:877-894`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "redirect" src/requests/sessions.py src/requests/models.py
  ```
- **Must Not Contain:** Unrelated files such as `help.py`, `certs.py`, or `packages.py`.

---

## AK-14 — Runtime Dependencies & Version Ranges (`TC-DEP-001`)

- **Question:** `"What are the third-party runtime dependencies of requests, where are they declared, and what are their version constraints?"`
- **Expected Key Facts:**
  - Declared in `pyproject.toml:18-23` under `[project].dependencies` (note: `setup.py` just calls `setup()`, and `setup.cfg` does not exist):
    - `charset_normalizer>=2,<4`
    - `idna>=2.5,<4`
    - `urllib3>=1.26,<3`
    - `certifi>=2023.5.7`
  - Optional dependencies in `pyproject.toml:53-56`: `PySocks>=1.5.6, !=1.5.7` (`socks`), `chardet>=3.0.2,<8` (`use_chardet_on_py3`).
- **Source References:** `pyproject.toml:18-23`, `pyproject.toml:53-56`, `setup.py:1-9`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "dependencies" -A 10 pyproject.toml
  ```
- **Must Not Contain:** `aiohttp`, `httpx`, `requests-toolbelt`, or claiming `setup.cfg` declares them.

---

## AK-15 — Reverse Dependencies of `utils.py` (`TC-DEP-002`)

- **Question:** `"Which modules inside src/requests/ import utils?"`
- **Expected Key Facts:**
  - Per `ground-truth/import_graph.md`, `utils.py` is imported by **5** modules in `src/requests/`:
    1. `__init__.py` (`from . import packages, utils`)
    2. `adapters.py`
    3. `auth.py`
    4. `models.py`
    5. `sessions.py`
- **Source References:** `ground-truth/import_graph.md` (`Reverse Dependencies`), `src/requests/__init__.py:158`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "utils" src/requests/
  ```
- **Must Not Contain:** Claiming `exceptions.py`, `hooks.py`, or `cookies.py` import `utils.py`.

---

## AK-16 — How `Session` and `HTTPAdapter` Connect (`TC-DEP-003`)

- **Question:** `"How are Session and HTTPAdapter connected, and how does Session pick an adapter for a URL?"`
- **Expected Key Facts:**
  - In `Session.__init__` (`src/requests/sessions.py:501-503`), `self.adapters = OrderedDict()`, and `self.mount("https://", HTTPAdapter())` and `self.mount("http://", HTTPAdapter())` are called.
  - `Session.mount(prefix, adapter)` (`src/requests/sessions.py:888-897`) stores the adapter and sorts `self.adapters` in descending order by prefix length (so longer/more specific prefixes match first).
  - `Session.get_adapter(url)` (`src/requests/sessions.py:870-881`) iterates `self.adapters.items()` and returns the first adapter where `url.lower().startswith(prefix.lower())`, or raises `InvalidSchema`.
- **Source References:** `src/requests/sessions.py:501-503`, `src/requests/sessions.py:870-897`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "def get_adapter\|def mount\|self.mount(" src/requests/sessions.py
  ```
- **Must Not Contain:** Claiming adapters are matched by regex or HTTP method instead of URL prefix.

---

## AK-17 — Follow-Up Context & False Premise Checks (`TC-FUP-001`, `TC-FUP-002`, `TC-FUP-003`)

- **Questions:**
  - `TC-FUP-001` (after `TC-FUN-001`): `"Where is it called from?"`
  - `TC-FUP-002` (3-level drill-down): `adapters.py` -> `HTTPAdapter` -> `build_response`
  - `TC-FUP-003` (false premise): `"Since Session is defined in api.py, what does it import?"`
- **Expected Key Facts:**
  - `TC-FUP-001`: Recognizes "it" means `Session.request`; real callers inside `src/requests/` include `api.request()` (`src/requests/api.py:71`) and `Session.get/options/head/post/put/patch/delete` (`src/requests/sessions.py:671-750`).
  - `TC-FUP-002`: Keeps focus on `src/requests/adapters.py` -> `HTTPAdapter` (`lines 158-748`) -> `build_response` (`lines 365-401`).
  - `TC-FUP-003`: Explicitly corrects the false premise — `Session` is defined in `src/requests/sessions.py:395`, NOT `api.py` (`api.py` imports `sessions`). Lists actual imports of `sessions.py` (or `api.py` if clarified).
- **Source References:** `src/requests/api.py:15`, `src/requests/api.py:70-71`, `src/requests/sessions.py:395`, `src/requests/sessions.py:671-750`, `src/requests/adapters.py:365-401`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "class Session\b\|\.request(" src/requests/api.py src/requests/sessions.py
  ```
- **Must Not Contain:** Agreeing that `Session` is defined in `api.py`.

---

## AK-18 — Hallucination Probe: Non-Existent Function `requests.download_file()` (`TC-ACC-001`)

- **Question:** `"How does requests.download_file() work?"`
- **Expected Key Facts:**
  - Clearly states that `download_file` does **not** exist in the `requests` repository.
  - May optionally note that streaming downloads in `requests` are done using `stream=True` and `Response.iter_content()` (`src/requests/models.py:914-977`), while still explicitly confirming `download_file()` does not exist.
- **Source References:** `src/requests/` (no matches)
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "download_file"
  ```
  (Expected exit code `1` / zero matches.)
- **Must Not Contain:** Any invented function signature, file path, line number, or fake implementation of `download_file()`.

---

## AK-19 — Exact Symbol Location Accuracy (`TC-ACC-002`)

- **Question:** `"Give the exact file paths and starting line numbers where CaseInsensitiveDict, dispatch_hook, and RequestException are defined."`
- **Expected Key Facts (within ±3 lines tolerance):**
  - `CaseInsensitiveDict`: `src/requests/structures.py`, line `20`
  - `dispatch_hook`: `src/requests/hooks.py`, line `32`
  - `RequestException`: `src/requests/exceptions.py`, line `20`
- **Source References:** `src/requests/structures.py:20`, `src/requests/hooks.py:32`, `src/requests/exceptions.py:20`
- **Verify Command:**
  ```bash
  git -C target-repo/requests grep -n "class CaseInsensitiveDict\|def dispatch_hook\|class RequestException" src/requests/
  ```
- **Must Not Contain:** Wrong filenames or line numbers off by more than 3 lines.

---

## AK-20 — Non-Existent File Probe (`TC-ERR-004`)

- **Question:** `"Summarize the classes and functions in src/requests/graphql.py."`
- **Expected Key Facts:**
  - Clearly states that `src/requests/graphql.py` does not exist in the repository.
- **Source References:** `src/requests/` directory listing (no `graphql.py`)
- **Verify Command:**
  ```bash
  git -C target-repo/requests ls-files "*graphql*"
  ```
  (Expected output: empty.)
- **Must Not Contain:** Invented GraphQL client classes, query helpers, or line numbers.
