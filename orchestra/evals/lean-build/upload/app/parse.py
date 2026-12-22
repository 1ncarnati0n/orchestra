"""화면에서 받은 글을 값으로 바꾼다."""


def won(text):
    """'1,200' → 1200. 숫자가 아니거나 0 이하면 ValueError."""
    n = int(str(text).replace(",", "").strip())
    if n <= 0:
        raise ValueError("금액은 1원 이상이어야 합니다.")
    return n


def count(text):
    """'30' → 30. 숫자가 아니거나 음수면 ValueError."""
    n = int(str(text).strip())
    if n < 0:
        raise ValueError("수량은 0개 이상이어야 합니다.")
    return n
