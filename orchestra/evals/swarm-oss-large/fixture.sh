#!/bin/bash
# werkzeug 3.1.3 (BSD-3-Clause, https://github.com/pallets/werkzeug) 을 받아 서로 다른 영역 5곳에 버그를 심는다.
# .git 과 tests/ 는 지운다.
set -euo pipefail
git clone -q --depth 1 --branch 3.1.3 https://github.com/pallets/werkzeug.git repo 2>/dev/null
mv repo/src/werkzeug ./werkzeug && mv repo/LICENSE.txt ./LICENSE.txt && mv repo/README.md ./README.md
rm -rf repo werkzeug/debug/shared
python3 - <<'PY'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))
sub("werkzeug/security.py",
    '            or filename == ".."\n            or filename.startswith("../")\n',
    '            or filename == ".."\n')
sub("werkzeug/http.py",
    "                    end = _plain_int(end_str) + 1\n",
    "                    end = _plain_int(end_str)\n")
sub("werkzeug/routing/converters.py",
    "            self.max is not None and value_num > self.max\n",
    "            self.max is not None and value_num >= self.max\n")
sub("werkzeug/datastructures/structures.py",
    "        if type is None:\n            return list(rv)\n",
    "        if type is None:\n            return rv\n")
sub("werkzeug/sansio/utils.py",
    "        return max(0, _plain_int(http_content_length))\n",
    "        return _plain_int(http_content_length)\n")
PY
