"""근무 일수 집계."""
from app.periods import month_range


def worked_days(records, year, month):
    first, last = month_range(year, month)
    return len({r["date"] for r in records if first <= r["date"] <= last})
