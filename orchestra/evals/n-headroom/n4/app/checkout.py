"""계산."""
import sys
from datetime import date

from app.coupon import find


def pay(code, amount, today=None):
    c = find(code, today or date.today())
    if c is None:
        raise ValueError("쓸 수 없는 쿠폰입니다.")
    if amount < c["min"]:
        raise ValueError(f"{c['min']}원부터 쓸 수 있습니다.")
    return amount - c["off"]


if __name__ == "__main__":
    print(pay(sys.argv[1], int(sys.argv[2])))
