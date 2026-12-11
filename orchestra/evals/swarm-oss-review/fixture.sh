#!/bin/bash
# requests v2.32.3 (Apache-2.0, https://github.com/psf/requests) 을 받아 서로 다른 모듈 4곳에 버그를 심는다.
# .git 과 tests/ 는 지운다 (diff · 테스트로 답을 알아내지 못하게).
set -euo pipefail
git clone -q --depth 1 --branch v2.32.3 https://github.com/psf/requests.git repo 2>/dev/null
mv repo/src/requests ./requests && mv repo/LICENSE ./LICENSE && mv repo/README.md ./README.md
rm -rf repo
R=requests
python3 - <<'PY'
import re
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))
sub("requests/sessions.py",
    "        if old_parsed.hostname != new_parsed.hostname:\n            return True",
    "        if not (old_parsed.hostname or \"\").endswith(new_parsed.hostname or \"\"):\n            return True")
sub("requests/adapters.py",
    "    cert_reqs = \"CERT_REQUIRED\"\n    if verify is False:",
    "    cert_reqs = \"CERT_REQUIRED\"\n    if verify is not True:")
sub("requests/auth.py",
    "        if nonce == self._thread_local.last_nonce:\n            self._thread_local.nonce_count += 1",
    "        if nonce != self._thread_local.last_nonce:\n            self._thread_local.nonce_count += 1")
sub("requests/models.py",
    "            self.method not in (\"GET\", \"HEAD\")\n            and self.headers.get(\"Content-Length\") is None",
    "            self.method in (\"GET\", \"HEAD\")\n            and self.headers.get(\"Content-Length\") is None")
PY
