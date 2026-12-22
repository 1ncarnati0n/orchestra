"""상품 저장소."""


class Store:
    def __init__(self):
        self.items = {}

    def put(self, sku, name, price, qty):
        self.items[sku] = {"name": name, "price": price, "qty": qty}

    def get(self, sku):
        return self.items.get(sku)
