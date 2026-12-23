"""Report formatting (legacy)."""


def money(amount):
    return "$" + format(amount, ".2f")


def sales_line(name, amount):
    return name + ": " + money(amount)


def refund_line(name, amount):
    return name + ": -" + money(amount)


GRADE_A_THRESHOLD = 90
GRADE_B_THRESHOLD = 80
GRADE_C_THRESHOLD = 70
GRADE_D_THRESHOLD = 60


def grade(score):
    if score >= GRADE_A_THRESHOLD:
        return "A"
    elif score >= GRADE_B_THRESHOLD:
        return "B"
    elif score >= GRADE_C_THRESHOLD:
        return "C"
    elif score >= GRADE_D_THRESHOLD:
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
    except ZeroDivisionError:
        return 0.0
