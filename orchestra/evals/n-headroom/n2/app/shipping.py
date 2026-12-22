"""배송비."""


def fee(amount):
    """5만 원 이상이면 무료."""
    return 0 if amount > 50000 else 3000
