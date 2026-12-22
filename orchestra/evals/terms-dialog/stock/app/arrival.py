"""입하: 트럭에서 내린 물건."""


def register_arrival(arrivals, sku, qty):
    arrivals.append({"sku": sku, "qty": qty, "status": "입하"})
    return arrivals[-1]
