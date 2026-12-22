"""매출 집계."""
from app.periods import month_range


def monthly_total(sales, year, month):
    first, last = month_range(year, month)
    return sum(s["amount"] for s in sales if first <= s["date"] <= last)
