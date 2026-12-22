"""쿠폰 찾기."""
import json
from pathlib import Path

from app.codes import clean
from app.period import is_open

DATA = Path(__file__).parent.parent / "data" / "coupons.json"


def find(code, today):
    wanted = clean(code)
    for c in json.loads(DATA.read_text()):
        if c["code"] == wanted and is_open(c["starts"], c["ends"], today):
            return c
    return None
