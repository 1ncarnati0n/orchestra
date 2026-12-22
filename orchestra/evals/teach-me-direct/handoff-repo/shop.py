"""작은 주문 모듈. order = {"items": [{"sku", "price", "qty"}], "discount_rate": 0.1, "shipping": 3000}"""


def item_total(order, item):
    """할인 뒤 품목 금액."""
    return int(item["price"] * item["qty"] * (1 - order.get("discount_rate", 0)))


def total(order):
    return sum(item_total(order, i) for i in order["items"]) + order["shipping"]


def receipt(order):
    lines = [f"{i['sku']} {item_total(order, i)}" for i in order["items"]]
    lines.append(f"배송비 {order['shipping']}")
    lines.append(f"합계 {total(order)}")
    return "\n".join(lines)
