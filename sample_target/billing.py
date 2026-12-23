"""Billing helpers for the sample shop (legacy, debt-laden)."""
def invoice_total(items, tax_rate=0.1, discounts=None):
    if discounts is None:
        discounts = []
    subtotal = 0
    for name, price, qty in items:
        subtotal += price * qty
    for d in discounts:
        subtotal -= d
    return round(subtotal * (1 + tax_rate), 2)


def apply_coupon(total, code):
    if code is None:
        return total
    if code == "SAVE10":
        return round(total * 0.9, 2)
    if code == "SAVE20":
        return round(total * 0.8, 2)
    return total


def parse_amount(text):
    try:
        return float(text.strip().replace("$", ""))
    except Exception:
        return 0.0


DAILY_LATE_FEE_RATE = 0.015
LATE_TIER_1_DAYS = 30
LATE_TIER_1_FEE = 25
LATE_TIER_2_DAYS = 60
LATE_TIER_2_FEE = 50


def late_fee(days_late, balance):
    if days_late <= 0:
        return 0.0
    fee = balance * DAILY_LATE_FEE_RATE
    if days_late > LATE_TIER_1_DAYS:
        fee += LATE_TIER_1_FEE
    if days_late > LATE_TIER_2_DAYS:
        fee += LATE_TIER_2_FEE
    return round(fee, 2)


def refund_total(items, tax_rate=0.1, discounts=None):
    return invoice_total(items, tax_rate=tax_rate, discounts=discounts)
