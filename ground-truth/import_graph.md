# Ground Truth: Import Graph

- **Repository:** `psf/requests`
- **Commit SHA:** `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`76dfda3d`)
- **Nearest Tag:** `v2.34.2-31-g76dfda3d`

Generated mechanically with Python's `ast` module (`scripts/build_ground_truth.py`).

## Module Imports

| Module (`src/requests/`) | Internal Imports | External / Stdlib Imports |
| --- | --- | --- |
| `__init__.py` | `__version__`, `api`, `exceptions`, `models`, `packages`, `sessions`, `status_codes`, `utils` | `__future__`, `chardet`, `charset_normalizer`, `cryptography`, `logging`, `ssl`, `urllib3`, `warnings` |
| `__version__.py` | - | - |
| `_internal_utils.py` | `compat` | `re` |
| `_types.py` | `auth`, `cookies`, `models`, `structures` | `__future__`, `collections`, `http`, `typing`, `typing_extensions` |
| `adapters.py` | `_types`, `auth`, `compat`, `cookies`, `exceptions`, `models`, `structures`, `utils` | `__future__`, `os`, `socket`, `typing`, `urllib3`, `warnings` |
| `api.py` | `_types`, `models`, `sessions` | `__future__`, `typing`, `typing_extensions` |
| `auth.py` | `_internal_utils`, `compat`, `cookies`, `models`, `utils` | `__future__`, `base64`, `hashlib`, `http`, `os`, `re`, `threading`, `time`, `typing`, `warnings` |
| `certs.py` | - | `certifi` |
| `compat.py` | - | `__future__`, `chardet`, `collections`, `http`, `importlib`, `io`, `json`, `simplejson`, `sys`, `types`, `typing`, `urllib`, `urllib3` |
| `cookies.py` | `_internal_utils`, `_types`, `compat`, `models` | `__future__`, `_typeshed`, `calendar`, `collections`, `copy`, `http`, `threading`, `time`, `typing` |
| `exceptions.py` | `compat`, `models` | `__future__`, `typing`, `urllib3` |
| `help.py` | `__version__` | `OpenSSL`, `chardet`, `charset_normalizer`, `cryptography`, `idna`, `json`, `platform`, `ssl`, `sys`, `typing`, `urllib3` |
| `hooks.py` | `_types`, `models` | `__future__`, `collections`, `typing` |
| `models.py` | `_internal_utils`, `_types`, `adapters`, `auth`, `compat`, `cookies`, `exceptions`, `hooks`, `status_codes`, `structures`, `utils` | `__future__`, `collections`, `datetime`, `encodings`, `http`, `idna`, `io`, `typing`, `typing_extensions`, `urllib3` |
| `packages.py` | `compat` | `sys` |
| `sessions.py` | `_internal_utils`, `_types`, `adapters`, `auth`, `compat`, `cookies`, `exceptions`, `hooks`, `models`, `status_codes`, `structures`, `utils` | `__future__`, `collections`, `datetime`, `http`, `os`, `sys`, `time`, `typing`, `typing_extensions` |
| `status_codes.py` | `structures` | - |
| `structures.py` | `compat` | `__future__`, `collections`, `typing` |
| `utils.py` | `__version__`, `_internal_utils`, `_types`, `certs`, `compat`, `cookies`, `exceptions`, `models`, `structures` | `__future__`, `codecs`, `collections`, `contextlib`, `http`, `io`, `netrc`, `os`, `re`, `socket`, `struct`, `sys`, `tempfile`, `typing`, `urllib3`, `warnings`, `winreg`, `zipfile` |

## Reverse Dependencies (Who Imports This Module)

| Target Module | Imported By (`src/requests/`) |
| --- | --- |
| `__init__.py` | - |
| `__version__.py` | `__init__.py`, `help.py`, `utils.py` |
| `_internal_utils.py` | `auth.py`, `cookies.py`, `models.py`, `sessions.py`, `utils.py` |
| `_types.py` | `adapters.py`, `api.py`, `cookies.py`, `hooks.py`, `models.py`, `sessions.py`, `utils.py` |
| `adapters.py` | `models.py`, `sessions.py` |
| `api.py` | `__init__.py` |
| `auth.py` | `_types.py`, `adapters.py`, `models.py`, `sessions.py` |
| `certs.py` | `utils.py` |
| `compat.py` | `_internal_utils.py`, `adapters.py`, `auth.py`, `cookies.py`, `exceptions.py`, `models.py`, `packages.py`, `sessions.py`, `structures.py`, `utils.py` |
| `cookies.py` | `_types.py`, `adapters.py`, `auth.py`, `models.py`, `sessions.py`, `utils.py` |
| `exceptions.py` | `__init__.py`, `adapters.py`, `models.py`, `sessions.py`, `utils.py` |
| `help.py` | - |
| `hooks.py` | `models.py`, `sessions.py` |
| `models.py` | `__init__.py`, `_types.py`, `adapters.py`, `api.py`, `auth.py`, `cookies.py`, `exceptions.py`, `hooks.py`, `sessions.py`, `utils.py` |
| `packages.py` | `__init__.py` |
| `sessions.py` | `__init__.py`, `api.py` |
| `status_codes.py` | `__init__.py`, `models.py`, `sessions.py` |
| `structures.py` | `_types.py`, `adapters.py`, `models.py`, `sessions.py`, `status_codes.py`, `utils.py` |
| `utils.py` | `__init__.py`, `adapters.py`, `auth.py`, `models.py`, `sessions.py` |
