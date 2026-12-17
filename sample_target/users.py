"""User account helpers (legacy)."""
import hashlib


def valid_email(email):
    if email == None:
        return False
    if "@" not in email:
        return False
    if "." not in email.split("@")[-1]:
        return False
    return True


def valid_username(name):
    if name == None:
        return False
    if len(name) < 3:
        return False
    return True


def is_admin(user):
    if user.get("admin") == True:
        return True
    return False


def display_name(user):
    name = user.get("name", "").strip()
    if name:
        return name
    return user.get("email", "unknown")


def hash_password(password, salt=""):
    # TODO: move to a proper KDF
    return hashlib.sha256((salt + password).encode()).hexdigest()


def age_group(age):
    if age < 13:
        return "child"
    elif age < 20:
        return "teen"
    elif age < 65:
        return "adult"
    else:
        return "senior"
