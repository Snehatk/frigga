# Ground Truth: Symbol Index

- **Repository:** `psf/requests` (`target-repo/requests`)
- **Commit SHA:** `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`76dfda3d`)
- **Nearest Tag:** `v2.34.2-31-g76dfda3d`

Generated mechanically with Python's `ast` module (`scripts/build_ground_truth.py`).

## `src/requests/__init__.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `check_compatibility` | `(urllib3_version, chardet_version, charset_normalizer_version)` | `src/requests/__init__.py:60-96` |
| function | `_check_cryptography` | `(cryptography_version)` | `src/requests/__init__.py:99-108` |

## `src/requests/__version__.py`

_No top-level classes or functions defined._

## `src/requests/_internal_utils.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `to_native_string` | `(string, encoding)` | `src/requests/_internal_utils.py:26-36` |
| function | `unicode_is_ascii` | `(u_string)` | `src/requests/_internal_utils.py:39-51` |

## `src/requests/_types.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| class | `SupportsRead` | `Protocol[_T_co]` | `src/requests/_types.py:28-29` |
| method | `SupportsRead.read` | `()` | `src/requests/_types.py:29-29` |
| function | `has_read` | `(obj)` | `src/requests/_types.py:32-34` |
| class | `SupportsItems` | `Protocol[_KT_co, _VT_co]` | `src/requests/_types.py:38-39` |
| method | `SupportsItems.items` | `(self)` | `src/requests/_types.py:39-39` |
| function | `is_prepared` | `(request)` | `src/requests/_types.py:47-52` |

## `src/requests/adapters.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `_urllib3_request_context` | `(request, verify, client_cert, poolmanager)` | `src/requests/adapters.py:85-119` |
| class | `BaseAdapter` | `-` | `src/requests/adapters.py:122-155` |
| method | `BaseAdapter.__init__` | `(self)` | `src/requests/adapters.py:125-126` |
| method | `BaseAdapter.send` | `(self, request, stream, timeout, verify, cert, proxies)` | `src/requests/adapters.py:128-151` |
| method | `BaseAdapter.close` | `(self)` | `src/requests/adapters.py:153-155` |
| class | `HTTPAdapter` | `BaseAdapter` | `src/requests/adapters.py:158-748` |
| method | `HTTPAdapter.__init__` | `(self, pool_connections, pool_maxsize, max_retries, pool_block)` | `src/requests/adapters.py:201-221` |
| method | `HTTPAdapter.__getstate__` | `(self)` | `src/requests/adapters.py:223-224` |
| method | `HTTPAdapter.__setstate__` | `(self, state)` | `src/requests/adapters.py:226-237` |
| method | `HTTPAdapter.init_poolmanager` | `(self, connections, maxsize, block)` | `src/requests/adapters.py:239-267` |
| method | `HTTPAdapter.proxy_manager_for` | `(self, proxy)` | `src/requests/adapters.py:269-305` |
| method | `HTTPAdapter.cert_verify` | `(self, conn, url, verify, cert)` | `src/requests/adapters.py:307-363` |
| method | `HTTPAdapter.build_response` | `(self, req, resp)` | `src/requests/adapters.py:365-401` |
| method | `HTTPAdapter.build_connection_pool_key_attributes` | `(self, request, verify, cert)` | `src/requests/adapters.py:403-453` |
| method | `HTTPAdapter.get_connection_with_tls_context` | `(self, request, verify, proxies, cert)` | `src/requests/adapters.py:455-510` |
| method | `HTTPAdapter.get_connection` | `(self, url, proxies)` | `src/requests/adapters.py:512-553` |
| method | `HTTPAdapter.close` | `(self)` | `src/requests/adapters.py:555-563` |
| method | `HTTPAdapter.request_url` | `(self, request, proxies)` | `src/requests/adapters.py:565-597` |
| method | `HTTPAdapter.add_headers` | `(self, request)` | `src/requests/adapters.py:599-611` |
| method | `HTTPAdapter.proxy_headers` | `(self, proxy)` | `src/requests/adapters.py:613-632` |
| method | `HTTPAdapter.send` | `(self, request, stream, timeout, verify, cert, proxies)` | `src/requests/adapters.py:634-748` |

## `src/requests/api.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `request` | `(method, url)` | `src/requests/api.py:24-71` |
| function | `get` | `(url, params)` | `src/requests/api.py:74-87` |
| function | `options` | `(url)` | `src/requests/api.py:90-99` |
| function | `head` | `(url)` | `src/requests/api.py:102-114` |
| function | `post` | `(url, data, json)` | `src/requests/api.py:117-134` |
| function | `put` | `(url, data)` | `src/requests/api.py:137-151` |
| function | `patch` | `(url, data)` | `src/requests/api.py:154-168` |
| function | `delete` | `(url)` | `src/requests/api.py:171-180` |

## `src/requests/auth.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `_basic_auth_str` | `(username, password)` | `src/requests/auth.py:34-75` |
| class | `AuthBase` | `-` | `src/requests/auth.py:78-82` |
| method | `AuthBase.__call__` | `(self, r)` | `src/requests/auth.py:81-82` |
| class | `HTTPBasicAuth` | `AuthBase` | `src/requests/auth.py:85-113` |
| method | `HTTPBasicAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:92-92` |
| method | `HTTPBasicAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:94-94` |
| method | `HTTPBasicAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:96-98` |
| method | `HTTPBasicAuth.__eq__` | `(self, other)` | `src/requests/auth.py:100-106` |
| method | `HTTPBasicAuth.__ne__` | `(self, other)` | `src/requests/auth.py:108-109` |
| method | `HTTPBasicAuth.__call__` | `(self, r)` | `src/requests/auth.py:111-113` |
| class | `HTTPProxyAuth` | `HTTPBasicAuth` | `src/requests/auth.py:116-121` |
| method | `HTTPProxyAuth.__call__` | `(self, r)` | `src/requests/auth.py:119-121` |
| class | `HTTPDigestAuth` | `AuthBase` | `src/requests/auth.py:124-354` |
| method | `HTTPDigestAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:137-137` |
| method | `HTTPDigestAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:139-139` |
| method | `HTTPDigestAuth.__init__` | `(self, username, password)` | `src/requests/auth.py:141-145` |
| method | `HTTPDigestAuth.init_per_thread_state` | `(self)` | `src/requests/auth.py:147-155` |
| method | `HTTPDigestAuth.build_digest_header` | `(self, method, url)` | `src/requests/auth.py:157-266` |
| method | `HTTPDigestAuth.handle_redirect` | `(self, r)` | `src/requests/auth.py:268-271` |
| method | `HTTPDigestAuth.handle_401` | `(self, r)` | `src/requests/auth.py:273-319` |
| method | `HTTPDigestAuth.__call__` | `(self, r)` | `src/requests/auth.py:321-343` |
| method | `HTTPDigestAuth.__eq__` | `(self, other)` | `src/requests/auth.py:345-351` |
| method | `HTTPDigestAuth.__ne__` | `(self, other)` | `src/requests/auth.py:353-354` |

## `src/requests/certs.py`

_No top-level classes or functions defined._

## `src/requests/compat.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `_resolve_char_detection` | `()` | `src/requests/compat.py:36-45` |

## `src/requests/cookies.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| class | `MockRequest` | `-` | `src/requests/cookies.py:31-111` |
| method | `MockRequest.__init__` | `(self, request)` | `src/requests/cookies.py:45-49` |
| method | `MockRequest.get_type` | `(self)` | `src/requests/cookies.py:51-52` |
| method | `MockRequest.get_host` | `(self)` | `src/requests/cookies.py:54-55` |
| method | `MockRequest.get_origin_req_host` | `(self)` | `src/requests/cookies.py:57-58` |
| method | `MockRequest.get_full_url` | `(self)` | `src/requests/cookies.py:60-78` |
| method | `MockRequest.is_unverifiable` | `(self)` | `src/requests/cookies.py:80-81` |
| method | `MockRequest.has_header` | `(self, name)` | `src/requests/cookies.py:83-84` |
| method | `MockRequest.get_header` | `(self, name, default)` | `src/requests/cookies.py:86-87` |
| method | `MockRequest.add_header` | `(self, key, val)` | `src/requests/cookies.py:89-93` |
| method | `MockRequest.add_unredirected_header` | `(self, name, value)` | `src/requests/cookies.py:95-96` |
| method | `MockRequest.get_new_headers` | `(self)` | `src/requests/cookies.py:98-99` |
| method | `MockRequest.unverifiable` | `(self)` | `src/requests/cookies.py:102-103` |
| method | `MockRequest.origin_req_host` | `(self)` | `src/requests/cookies.py:106-107` |
| method | `MockRequest.host` | `(self)` | `src/requests/cookies.py:110-111` |
| class | `MockResponse` | `-` | `src/requests/cookies.py:114-132` |
| method | `MockResponse.__init__` | `(self, headers)` | `src/requests/cookies.py:121-126` |
| method | `MockResponse.info` | `(self)` | `src/requests/cookies.py:128-129` |
| method | `MockResponse.getheaders` | `(self, name)` | `src/requests/cookies.py:131-132` |
| function | `extract_cookies_to_jar` | `(jar, request, response)` | `src/requests/cookies.py:135-150` |
| function | `get_cookie_header` | `(jar, request)` | `src/requests/cookies.py:153-161` |
| function | `remove_cookie_by_name` | `(cookiejar, name, domain, path)` | `src/requests/cookies.py:164-182` |
| class | `CookieConflictError` | `RuntimeError` | `src/requests/cookies.py:185-188` |
| class | `RequestsCookieJar` | `CookieJar, MutableMapping[str, str | None]` | `src/requests/cookies.py:191-476` |
| method | `RequestsCookieJar.get` | `(self, name, default, domain, path)` | `src/requests/cookies.py:211-227` |
| method | `RequestsCookieJar.set` | `(self, name, value)` | `src/requests/cookies.py:229-248` |
| method | `RequestsCookieJar.iterkeys` | `(self)` | `src/requests/cookies.py:250-257` |
| method | `RequestsCookieJar.keys` | `(self)` | `src/requests/cookies.py:259-265` |
| method | `RequestsCookieJar.itervalues` | `(self)` | `src/requests/cookies.py:267-274` |
| method | `RequestsCookieJar.values` | `(self)` | `src/requests/cookies.py:276-282` |
| method | `RequestsCookieJar.iteritems` | `(self)` | `src/requests/cookies.py:284-291` |
| method | `RequestsCookieJar.items` | `(self)` | `src/requests/cookies.py:293-300` |
| method | `RequestsCookieJar.list_domains` | `(self)` | `src/requests/cookies.py:302-308` |
| method | `RequestsCookieJar.list_paths` | `(self)` | `src/requests/cookies.py:310-316` |
| method | `RequestsCookieJar.multiple_domains` | `(self)` | `src/requests/cookies.py:318-329` |
| method | `RequestsCookieJar.get_dict` | `(self, domain, path)` | `src/requests/cookies.py:331-346` |
| method | `RequestsCookieJar.__iter__` | `(self)` | `src/requests/cookies.py:348-350` |
| method | `RequestsCookieJar.__contains__` | `(self, name)` | `src/requests/cookies.py:352-356` |
| method | `RequestsCookieJar.__getitem__` | `(self, name)` | `src/requests/cookies.py:358-365` |
| method | `RequestsCookieJar.__setitem__` | `(self, name, value)` | `src/requests/cookies.py:367-374` |
| method | `RequestsCookieJar.__delitem__` | `(self, name)` | `src/requests/cookies.py:376-380` |
| method | `RequestsCookieJar.set_cookie` | `(self, cookie)` | `src/requests/cookies.py:382-389` |
| method | `RequestsCookieJar.update` | `(self, other)` | `src/requests/cookies.py:391-399` |
| method | `RequestsCookieJar._find` | `(self, name, domain, path)` | `src/requests/cookies.py:401-421` |
| method | `RequestsCookieJar._find_no_duplicates` | `(self, name, domain, path)` | `src/requests/cookies.py:423-452` |
| method | `RequestsCookieJar.__getstate__` | `(self)` | `src/requests/cookies.py:454-459` |
| method | `RequestsCookieJar.__setstate__` | `(self, state)` | `src/requests/cookies.py:461-465` |
| method | `RequestsCookieJar.copy` | `(self)` | `src/requests/cookies.py:467-472` |
| method | `RequestsCookieJar.get_policy` | `(self)` | `src/requests/cookies.py:474-476` |
| function | `_copy_cookie_jar` | `(jar)` | `src/requests/cookies.py:479-491` |
| function | `create_cookie` | `(name, value)` | `src/requests/cookies.py:494-528` |
| function | `morsel_to_cookie` | `(morsel)` | `src/requests/cookies.py:531-557` |
| function | `cookiejar_from_dict` | `(cookie_dict, cookiejar, overwrite)` | `src/requests/cookies.py:564-568` |
| function | `cookiejar_from_dict` | `(cookie_dict, cookiejar, overwrite)` | `src/requests/cookies.py:572-576` |
| function | `cookiejar_from_dict` | `(cookie_dict, cookiejar, overwrite)` | `src/requests/cookies.py:579-601` |
| function | `merge_cookies` | `(cookiejar, cookies)` | `src/requests/cookies.py:604-625` |

## `src/requests/exceptions.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| class | `RequestException` | `IOError` | `src/requests/exceptions.py:20-35` |
| method | `RequestException.__init__` | `(self)` | `src/requests/exceptions.py:28-35` |
| class | `InvalidJSONError` | `RequestException` | `src/requests/exceptions.py:38-39` |
| class | `JSONDecodeError` | `InvalidJSONError, CompatJSONDecodeError` | `src/requests/exceptions.py:42-63` |
| method | `JSONDecodeError.__init__` | `(self)` | `src/requests/exceptions.py:45-53` |
| method | `JSONDecodeError.__reduce__` | `(self)` | `src/requests/exceptions.py:55-63` |
| class | `HTTPError` | `RequestException` | `src/requests/exceptions.py:66-67` |
| class | `ConnectionError` | `RequestException` | `src/requests/exceptions.py:70-71` |
| class | `ProxyError` | `ConnectionError` | `src/requests/exceptions.py:74-75` |
| class | `SSLError` | `ConnectionError` | `src/requests/exceptions.py:78-79` |
| class | `Timeout` | `RequestException` | `src/requests/exceptions.py:82-88` |
| class | `ConnectTimeout` | `ConnectionError, Timeout` | `src/requests/exceptions.py:91-95` |
| class | `ReadTimeout` | `Timeout` | `src/requests/exceptions.py:98-99` |
| class | `URLRequired` | `RequestException` | `src/requests/exceptions.py:102-103` |
| class | `TooManyRedirects` | `RequestException` | `src/requests/exceptions.py:106-107` |
| class | `MissingSchema` | `RequestException, ValueError` | `src/requests/exceptions.py:110-111` |
| class | `InvalidSchema` | `RequestException, ValueError` | `src/requests/exceptions.py:114-115` |
| class | `InvalidURL` | `RequestException, ValueError` | `src/requests/exceptions.py:118-119` |
| class | `InvalidHeader` | `RequestException, ValueError` | `src/requests/exceptions.py:122-123` |
| class | `InvalidProxyURL` | `InvalidURL` | `src/requests/exceptions.py:126-127` |
| class | `ChunkedEncodingError` | `RequestException` | `src/requests/exceptions.py:130-131` |
| class | `ContentDecodingError` | `RequestException, BaseHTTPError` | `src/requests/exceptions.py:134-135` |
| class | `StreamConsumedError` | `RequestException, TypeError` | `src/requests/exceptions.py:138-139` |
| class | `RetryError` | `RequestException` | `src/requests/exceptions.py:142-143` |
| class | `UnrewindableBodyError` | `RequestException` | `src/requests/exceptions.py:146-147` |
| class | `RequestsWarning` | `Warning` | `src/requests/exceptions.py:153-154` |
| class | `FileModeWarning` | `RequestsWarning, DeprecationWarning` | `src/requests/exceptions.py:157-158` |
| class | `RequestsDependencyWarning` | `RequestsWarning` | `src/requests/exceptions.py:161-162` |

## `src/requests/help.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `_implementation` | `()` | `src/requests/help.py:35-64` |
| function | `info` | `()` | `src/requests/help.py:67-123` |
| function | `main` | `()` | `src/requests/help.py:126-128` |

## `src/requests/hooks.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `default_hooks` | `()` | `src/requests/hooks.py:25-26` |
| function | `dispatch_hook` | `(key, hooks, hook_data)` | `src/requests/hooks.py:32-48` |

## `src/requests/models.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| class | `RequestEncodingMixin` | `-` | `src/requests/models.py:108-251` |
| method | `RequestEncodingMixin.path_url` | `(self)` | `src/requests/models.py:112-130` |
| method | `RequestEncodingMixin._encode_params` | `(data)` | `src/requests/models.py:134-134` |
| method | `RequestEncodingMixin._encode_params` | `(data)` | `src/requests/models.py:138-138` |
| method | `RequestEncodingMixin._encode_params` | `(data)` | `src/requests/models.py:142-144` |
| method | `RequestEncodingMixin._encode_params` | `(data)` | `src/requests/models.py:148-148` |
| method | `RequestEncodingMixin._encode_params` | `(data)` | `src/requests/models.py:151-180` |
| method | `RequestEncodingMixin._encode_files` | `(files, data)` | `src/requests/models.py:183-251` |
| class | `RequestHooksMixin` | `-` | `src/requests/models.py:254-281` |
| method | `RequestHooksMixin.register_hook` | `(self, event, hook)` | `src/requests/models.py:257-270` |
| method | `RequestHooksMixin.deregister_hook` | `(self, event, hook)` | `src/requests/models.py:272-281` |
| class | `Request` | `RequestHooksMixin` | `src/requests/models.py:284-375` |
| method | `Request.__init__` | `(self, method, url, headers, files, data, params, auth, cookies, hooks, json)` | `src/requests/models.py:323-355` |
| method | `Request.__repr__` | `(self)` | `src/requests/models.py:357-358` |
| method | `Request.prepare` | `(self)` | `src/requests/models.py:360-375` |
| class | `PreparedRequest` | `RequestEncodingMixin, RequestHooksMixin` | `src/requests/models.py:378-729` |
| method | `PreparedRequest.__init__` | `(self)` | `src/requests/models.py:407-422` |
| method | `PreparedRequest.prepare` | `(self, method, url, headers, files, data, params, auth, cookies, hooks, json)` | `src/requests/models.py:424-451` |
| method | `PreparedRequest.__repr__` | `(self)` | `src/requests/models.py:453-454` |
| method | `PreparedRequest.copy` | `(self)` | `src/requests/models.py:456-465` |
| method | `PreparedRequest.prepare_method` | `(self, method)` | `src/requests/models.py:467-471` |
| method | `PreparedRequest._get_idna_encoded_host` | `(host)` | `src/requests/models.py:474-481` |
| method | `PreparedRequest.prepare_url` | `(self, url, params)` | `src/requests/models.py:483-563` |
| method | `PreparedRequest.prepare_headers` | `(self, headers)` | `src/requests/models.py:565-574` |
| method | `PreparedRequest.prepare_body` | `(self, data, files, json)` | `src/requests/models.py:576-652` |
| method | `PreparedRequest.prepare_content_length` | `(self, body)` | `src/requests/models.py:654-668` |
| method | `PreparedRequest.prepare_auth` | `(self, auth, url)` | `src/requests/models.py:670-697` |
| method | `PreparedRequest.prepare_cookies` | `(self, cookies)` | `src/requests/models.py:699-720` |
| method | `PreparedRequest.prepare_hooks` | `(self, hooks)` | `src/requests/models.py:722-729` |
| class | `Response` | `-` | `src/requests/models.py:732-1184` |
| method | `Response.__init__` | `(self)` | `src/requests/models.py:765-810` |
| method | `Response.__enter__` | `(self)` | `src/requests/models.py:812-813` |
| method | `Response.__exit__` | `(self)` | `src/requests/models.py:815-816` |
| method | `Response.__getstate__` | `(self)` | `src/requests/models.py:818-824` |
| method | `Response.__setstate__` | `(self, state)` | `src/requests/models.py:826-832` |
| method | `Response.__repr__` | `(self)` | `src/requests/models.py:834-835` |
| method | `Response.__bool__` | `(self)` | `src/requests/models.py:837-845` |
| method | `Response.__nonzero__` | `(self)` | `src/requests/models.py:847-855` |
| method | `Response.__iter__` | `(self)` | `src/requests/models.py:857-859` |
| method | `Response.ok` | `(self)` | `src/requests/models.py:862-874` |
| method | `Response.is_redirect` | `(self)` | `src/requests/models.py:877-881` |
| method | `Response.is_permanent_redirect` | `(self)` | `src/requests/models.py:884-889` |
| method | `Response.next` | `(self)` | `src/requests/models.py:892-894` |
| method | `Response.apparent_encoding` | `(self)` | `src/requests/models.py:897-904` |
| method | `Response.iter_content` | `(self, chunk_size, decode_unicode)` | `src/requests/models.py:907-909` |
| method | `Response.iter_content` | `(self, chunk_size)` | `src/requests/models.py:911-913` |
| method | `Response.iter_content` | `(self, chunk_size, decode_unicode)` | `src/requests/models.py:914-977` |
| method | `Response.iter_lines` | `(self, chunk_size, decode_unicode, delimiter)` | `src/requests/models.py:980-985` |
| method | `Response.iter_lines` | `(self, chunk_size)` | `src/requests/models.py:987-993` |
| method | `Response.iter_lines` | `(self, chunk_size, decode_unicode, delimiter)` | `src/requests/models.py:994-1032` |
| method | `Response.content` | `(self)` | `src/requests/models.py:1035-1051` |
| method | `Response.text` | `(self)` | `src/requests/models.py:1054-1089` |
| method | `Response.json` | `(self)` | `src/requests/models.py:1091-1124` |
| method | `Response.links` | `(self)` | `src/requests/models.py:1127-1142` |
| method | `Response.raise_for_status` | `(self)` | `src/requests/models.py:1144-1171` |
| method | `Response.close` | `(self)` | `src/requests/models.py:1173-1184` |

## `src/requests/packages.py`

_No top-level classes or functions defined._

## `src/requests/sessions.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `merge_setting` | `(request_setting, session_setting, dict_class)` | `src/requests/sessions.py:76-105` |
| function | `merge_hooks` | `(request_hooks, session_hooks, dict_class)` | `src/requests/sessions.py:108-124` |
| class | `SessionRedirectMixin` | `-` | `src/requests/sessions.py:127-392` |
| method | `SessionRedirectMixin.send` | `(self, request)` | `src/requests/sessions.py:132-132` |
| method | `SessionRedirectMixin.get_redirect_target` | `(self, resp)` | `src/requests/sessions.py:134-152` |
| method | `SessionRedirectMixin.should_strip_auth` | `(self, old_url, new_url)` | `src/requests/sessions.py:154-184` |
| method | `SessionRedirectMixin.resolve_redirects` | `(self, resp, req, stream, timeout, verify, cert, proxies, yield_requests)` | `src/requests/sessions.py:186-307` |
| method | `SessionRedirectMixin.rebuild_auth` | `(self, prepared_request, response)` | `src/requests/sessions.py:309-332` |
| method | `SessionRedirectMixin.rebuild_proxies` | `(self, prepared_request, proxies)` | `src/requests/sessions.py:334-368` |
| method | `SessionRedirectMixin.rebuild_method` | `(self, prepared_request, response)` | `src/requests/sessions.py:370-392` |
| class | `Session` | `SessionRedirectMixin` | `src/requests/sessions.py:395-905` |
| method | `Session.__init__` | `(self)` | `src/requests/sessions.py:442-503` |
| method | `Session.__enter__` | `(self)` | `src/requests/sessions.py:505-506` |
| method | `Session.__exit__` | `(self)` | `src/requests/sessions.py:508-509` |
| method | `Session.prepare_request` | `(self, request)` | `src/requests/sessions.py:511-555` |
| method | `Session.request` | `(self, method, url, params, data, headers, cookies, files, auth, timeout, allow_redirects, proxies, hooks, stream, verify, cert, json)` | `src/requests/sessions.py:557-653` |
| method | `Session.get` | `(self, url, params)` | `src/requests/sessions.py:655-671` |
| method | `Session.options` | `(self, url)` | `src/requests/sessions.py:673-682` |
| method | `Session.head` | `(self, url)` | `src/requests/sessions.py:684-693` |
| method | `Session.post` | `(self, url, data, json)` | `src/requests/sessions.py:695-712` |
| method | `Session.put` | `(self, url, data)` | `src/requests/sessions.py:714-726` |
| method | `Session.patch` | `(self, url, data)` | `src/requests/sessions.py:728-740` |
| method | `Session.delete` | `(self, url)` | `src/requests/sessions.py:742-750` |
| method | `Session.send` | `(self, request)` | `src/requests/sessions.py:752-829` |
| method | `Session.merge_environment_settings` | `(self, url, proxies, stream, verify, cert)` | `src/requests/sessions.py:831-868` |
| method | `Session.get_adapter` | `(self, url)` | `src/requests/sessions.py:870-881` |
| method | `Session.close` | `(self)` | `src/requests/sessions.py:883-886` |
| method | `Session.mount` | `(self, prefix, adapter)` | `src/requests/sessions.py:888-897` |
| method | `Session.__getstate__` | `(self)` | `src/requests/sessions.py:899-901` |
| method | `Session.__setstate__` | `(self, state)` | `src/requests/sessions.py:903-905` |
| function | `session` | `()` | `src/requests/sessions.py:908-920` |

## `src/requests/status_codes.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `_init` | `()` | `src/requests/status_codes.py:109-125` |

## `src/requests/structures.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| class | `CaseInsensitiveDict` | `MutableMapping[str, _VT], Generic[_VT]` | `src/requests/structures.py:20-93` |
| method | `CaseInsensitiveDict.__init__` | `(self, data)` | `src/requests/structures.py:49-57` |
| method | `CaseInsensitiveDict.__setitem__` | `(self, key, value)` | `src/requests/structures.py:59-62` |
| method | `CaseInsensitiveDict.__getitem__` | `(self, key)` | `src/requests/structures.py:64-65` |
| method | `CaseInsensitiveDict.__delitem__` | `(self, key)` | `src/requests/structures.py:67-68` |
| method | `CaseInsensitiveDict.__iter__` | `(self)` | `src/requests/structures.py:70-71` |
| method | `CaseInsensitiveDict.__len__` | `(self)` | `src/requests/structures.py:73-74` |
| method | `CaseInsensitiveDict.lower_items` | `(self)` | `src/requests/structures.py:76-78` |
| method | `CaseInsensitiveDict.__eq__` | `(self, other)` | `src/requests/structures.py:80-86` |
| method | `CaseInsensitiveDict.copy` | `(self)` | `src/requests/structures.py:89-90` |
| method | `CaseInsensitiveDict.__repr__` | `(self)` | `src/requests/structures.py:92-93` |
| class | `LookupDict` | `dict[str, _VT]` | `src/requests/structures.py:96-130` |
| method | `LookupDict.__init__` | `(self, name)` | `src/requests/structures.py:101-103` |
| method | `LookupDict.__repr__` | `(self)` | `src/requests/structures.py:105-106` |
| method | `LookupDict.__getattr__` | `(self, key)` | `src/requests/structures.py:108-116` |
| method | `LookupDict.__getitem__` | `(self, key)` | `src/requests/structures.py:118-121` |
| method | `LookupDict.get` | `(self, key, default)` | `src/requests/structures.py:124-124` |
| method | `LookupDict.get` | `(self, key, default)` | `src/requests/structures.py:127-127` |
| method | `LookupDict.get` | `(self, key, default)` | `src/requests/structures.py:129-130` |

## `src/requests/utils.py`

| Kind | Symbol | Signature / Bases | Line Range |
| --- | --- | --- | --- |
| function | `dict_to_sequence` | `(d)` | `src/requests/utils.py:149-157` |
| function | `super_len` | `(o)` | `src/requests/utils.py:160-228` |
| function | `get_netrc_auth` | `(url, raise_errors)` | `src/requests/utils.py:231-280` |
| function | `guess_filename` | `(obj)` | `src/requests/utils.py:283-287` |
| function | `extract_zipped_paths` | `(path)` | `src/requests/utils.py:290-325` |
| function | `atomic_open` | `(filename)` | `src/requests/utils.py:329-338` |
| function | `from_key_val_list` | `(value)` | `src/requests/utils.py:341-367` |
| function | `to_key_val_list` | `(value)` | `src/requests/utils.py:371-371` |
| function | `to_key_val_list` | `(value)` | `src/requests/utils.py:373-375` |
| function | `to_key_val_list` | `(value)` | `src/requests/utils.py:376-404` |
| function | `parse_list_header` | `(value)` | `src/requests/utils.py:408-436` |
| function | `parse_dict_header` | `(value)` | `src/requests/utils.py:440-471` |
| function | `unquote_header_value` | `(value, is_filename)` | `src/requests/utils.py:475-497` |
| function | `dict_from_cookiejar` | `(cj)` | `src/requests/utils.py:500-508` |
| function | `add_dict_to_cookiejar` | `(cj, cookie_dict)` | `src/requests/utils.py:511-519` |
| function | `get_encodings_from_content` | `(content)` | `src/requests/utils.py:522-544` |
| function | `_parse_content_type_header` | `(header)` | `src/requests/utils.py:547-566` |
| function | `get_encoding_from_headers` | `(headers)` | `src/requests/utils.py:569-591` |
| function | `stream_decode_response_unicode` | `(iterator, r)` | `src/requests/utils.py:594-610` |
| function | `iter_slices` | `(string, slice_length)` | `src/requests/utils.py:614-616` |
| function | `iter_slices` | `(string, slice_length)` | `src/requests/utils.py:618-620` |
| function | `iter_slices` | `(string, slice_length)` | `src/requests/utils.py:621-630` |
| function | `get_unicode_from_response` | `(r)` | `src/requests/utils.py:633-671` |
| function | `unquote_unreserved` | `(uri)` | `src/requests/utils.py:680-701` |
| function | `requote_uri` | `(uri)` | `src/requests/utils.py:704-723` |
| function | `address_in_network` | `(ip, net)` | `src/requests/utils.py:726-738` |
| function | `dotted_netmask` | `(mask)` | `src/requests/utils.py:741-749` |
| function | `is_ipv4_address` | `(string_ip)` | `src/requests/utils.py:752-760` |
| function | `is_valid_cidr` | `(string_network)` | `src/requests/utils.py:763-784` |
| function | `set_environ` | `(env_name, value)` | `src/requests/utils.py:788-807` |
| function | `should_bypass_proxies` | `(url, no_proxy)` | `src/requests/utils.py:810-870` |
| function | `get_environ_proxies` | `(url, no_proxy)` | `src/requests/utils.py:873-882` |
| function | `select_proxy` | `(url, proxies)` | `src/requests/utils.py:885-908` |
| function | `resolve_proxies` | `(request, proxies, trust_env)` | `src/requests/utils.py:911-939` |
| function | `default_user_agent` | `(name)` | `src/requests/utils.py:942-948` |
| function | `default_headers` | `()` | `src/requests/utils.py:951-962` |
| function | `parse_header_links` | `(value)` | `src/requests/utils.py:965-999` |
| function | `guess_json_utf` | `(data)` | `src/requests/utils.py:1008-1037` |
| function | `prepend_scheme_if_needed` | `(url, new_scheme)` | `src/requests/utils.py:1040-1067` |
| function | `get_auth_from_url` | `(url)` | `src/requests/utils.py:1070-1084` |
| function | `check_header_validity` | `(header)` | `src/requests/utils.py:1087-1095` |
| function | `_validate_header_part` | `(header, header_part, header_validator_index)` | `src/requests/utils.py:1098-1119` |
| function | `urldefragauth` | `(url)` | `src/requests/utils.py:1122-1136` |
| function | `rewind_body` | `(prepared_request)` | `src/requests/utils.py:1139-1155` |
