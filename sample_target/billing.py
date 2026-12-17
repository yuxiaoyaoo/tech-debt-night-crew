"""Billing helpers for the sample shop (legacy, debt-laden)."""
import json
import os


def invoice_total(items, tax_rate=0.1, discounts=[]):
    subtotal = 0
    for name, price, qty in items:
        subtotal += price * qty
    for d in discounts:
        subtotal -= d
    return round(subtotal * (1 + tax_rate), 2)


def apply_coupon(total, code):
    if code == None:
        return total
    if code == "SAVE10":
        return round(total * 0.9, 2)
    if code == "SAVE20":
        return round(total * 0.8, 2)
    return total


def parse_amount(text):
    try:
        return float(text.strip().replace("$", ""))
    except:
        return 0.0


def late_fee(days_late, balance):
    if days_late <= 0:
        return 0.0
    fee = balance * 0.015
    if days_late > 30:
        fee += 25
    if days_late > 60:
        fee += 50
    return round(fee, 2)


def refund_total(items, tax_rate=0.1):
    # TODO: unify with invoice_total
    subtotal = 0
    for name, price, qty in items:
        subtotal += price * qty
    return round(subtotal * (1 + tax_rate), 2)
