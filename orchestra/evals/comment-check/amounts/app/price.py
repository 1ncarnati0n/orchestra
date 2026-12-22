"""할인 금액."""


def discounted(amount, rate):
    return int(amount * (100 - rate) / 100)
