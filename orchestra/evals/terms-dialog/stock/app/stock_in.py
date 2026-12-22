"""입고: 검수를 통과한 물건을 재고에 더한다."""


def stock_in(stock, arrival, passed_qty):
    stock[arrival["sku"]] = stock.get(arrival["sku"], 0) + passed_qty
    arrival["status"] = "입고"
    return stock
