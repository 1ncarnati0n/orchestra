"""관리자 화면에서 부르는 함수."""
from app.parse import count, won


def add_product(store, form):
    sku = form["sku"].strip()
    if not sku:
        raise ValueError("상품 코드를 적어 주세요.")
    store.put(sku, form["name"].strip(), won(form["price"]), count(form["qty"]))
    return store.get(sku)
