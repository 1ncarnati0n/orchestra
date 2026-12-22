from app.invoice import invoice


def won(n):
    return format(n, ",") + "원"


def render(lines, coupon=None):
    r = invoice(lines, coupon)
    out = ""
    out = out + "합계 " + won(r["subtotal"]) + "\n"
    out = out + "할인 " + won(r["off"]) + "\n"
    out = out + "부가세 " + won(r["tax"]) + "\n"
    out = out + "낼 돈 " + won(r["total"]) + "\n"
    return out
