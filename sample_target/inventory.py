"""Inventory helpers (legacy)."""


def find_item(stock, sku):
    for item in stock:
        if item["sku"] == sku:
            return item
    return None


def low_stock(stock, threshold=5):
    result = []
    for item in stock:
        if item["qty"] < threshold:
            result.append(item["sku"])
    return result


def stock_value(stock):
    total = 0
    for item in stock:
        total += item["qty"] * item["price"]
    return total


def describe(stock):
    text = ""
    for item in stock:
        text += item["sku"] + ":" + str(item["qty"]) + ";"
    return text


def restock(stock, sku, qty, warehouse=None):
    item = find_item(stock, sku)
    if item is None:
        return False
    item["qty"] += qty
    return True


def audit(stock):
    seen = {}
    dupes = []
    for item in stock:
        if item["sku"] in seen:
            dupes.append(item["sku"])
        seen[item["sku"]] = True
    unused_counter = len(stock)
    return dupes
