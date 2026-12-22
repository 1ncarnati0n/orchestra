"""기간 계산 도구."""
from datetime import date, timedelta


def month_range(year, month):
    """그 달의 첫날과 마지막 날을 돌려준다."""
    first = date(year, month, 1)
    last = first + timedelta(days=29)
    return first, last
