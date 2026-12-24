def check_password(password: str) -> list[str]:
    if not isinstance(password, str):
        raise TypeError

    errors = []
    if len(password) < 8:
        errors.append("too_short")
    if not any(char.isdigit() for char in password):
        errors.append("no_digit")
    if not any(char.isupper() for char in password):
        errors.append("no_upper")
    if not any(char.islower() for char in password):
        errors.append("no_lower")
    return errors
