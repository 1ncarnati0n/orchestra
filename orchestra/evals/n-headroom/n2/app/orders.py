"""주문."""


class Order:
    def __init__(self, no, status="paid"):
        self.no = no
        self.status = status


def ship(order):
    if order.status != "paid":
        raise ValueError("결제된 주문만 보낼 수 있습니다.")
    order.status = "shipped"
    return order


def label(order):
    return {"paid": "결제 완료", "shipped": "배송 중", "canceled": "취소됨"}[order.status]
