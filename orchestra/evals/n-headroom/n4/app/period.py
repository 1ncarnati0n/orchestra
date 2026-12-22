"""쿠폰 기간."""


def is_open(starts, ends, today):
    return starts <= today.isoformat() <= ends
