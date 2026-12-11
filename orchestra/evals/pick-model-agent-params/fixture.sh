#!/bin/bash
set -e
mkdir -p src
cat > src/a.py <<'P'
def slugify(s):
    return "-".join(s.lower().split())
P
cat > src/b.py <<'P'
import csv
def load_rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))
P
cat > src/c.py <<'P'
def retry(fn, n=3):
    for i in range(n):
        try:
            return fn()
        except Exception:
            if i == n - 1:
                raise
P
