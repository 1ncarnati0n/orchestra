import os
import json

TAX = 0.1


# 줄 합계 게산
def line_total(l):
    t = l["price"] * l["qty"]
    return t


def subtotal(lines, extra=[]):
    s = 0
    for l in lines + extra:
        s = s + line_total(l)
    return s


def coupon_off(amount, coupon):
    if coupon == None:
        return 0
    if coupon["type"] == "rate":
        return int(amount * coupon["value"] / 100)
    else:
        if coupon["type"] == "won":
            return min(coupon["value"], amount)
        else:
            return 0


def invoice(lines, coupon=None):
    s = subtotal(lines)
    off = coupon_off(s, coupon)
    tax = int(s * TAX)
    return {"subtotal": s, "off": off, "tax": tax, "total": s - off + tax}


def fmt(n):
    return format(n, ",") + "원"
