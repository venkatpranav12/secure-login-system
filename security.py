import bcrypt


def hash_password(password):
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")


def verify_password(password, stored_hash):
    password_bytes = password.encode("utf-8")
    hash_bytes = stored_hash.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hash_bytes)


def validate_password(password):
    if len(password) < 12:
        return False, "Password must contain at least 12 characters."

    if not any(char.isupper() for char in password):
        return False, "Include at least one uppercase letter."

    if not any(char.islower() for char in password):
        return False, "Include at least one lowercase letter."

    if not any(char.isdigit() for char in password):
        return False, "Include at least one number."

    return True, "Password meets the basic requirements."
