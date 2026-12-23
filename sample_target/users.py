"""User account helpers (legacy)."""
import hashlib
import secrets


def valid_email(email):
    if email is None:
        return False
    if "@" not in email:
        return False
    if "." not in email.split("@")[-1]:
        return False
    return True


def valid_username(name):
    if name is None:
        return False
    if len(name) < 3:
        return False
    return True


def is_admin(user):
    return bool(user.get("admin"))


def display_name(user):
    name = user.get("name", "").strip()
    if name:
        return name
    return user.get("email", "unknown")


# scrypt cost parameters (N=2**14, r=8, p=1 ~ 16 MiB per derivation).
_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1


def hash_password(password, salt=None):
    if not isinstance(password, str):
        raise TypeError("password must be str")
    if salt is None:
        # Unpredictable per-password salt (Sonar python:S2053).
        salt_bytes = secrets.token_bytes(16)
    elif isinstance(salt, str):
        salt_bytes = salt.encode()
    else:
        raise TypeError("salt must be str or None")
    return hashlib.scrypt(
        password.encode(),
        salt=salt_bytes,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=32,
    ).hex()


AGE_BRACKETS = (
    (13, "child"),
    (20, "teen"),
    (65, "adult"),
)


def age_group(age):
    for upper, label in AGE_BRACKETS:
        if age < upper:
            return label
    return "senior"
