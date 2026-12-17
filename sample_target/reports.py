"""Report formatting (legacy)."""


def money(amount):
    return "$" + format(amount, ".2f")


def sales_line(name, amount):
    return name + ": $" + format(amount, ".2f")


def refund_line(name, amount):
    return name + ": -$" + format(amount, ".2f")


def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def truncate(text, limit=20):
    if len(text) > limit:
        return text[:limit] + "..."
    return text


def percent(part, whole):
    try:
        return round(part / whole * 100, 1)
    except Exception:
        return 0.0
