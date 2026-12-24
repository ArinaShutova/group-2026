def bin_to_dec(bin_str: str) -> int:
    if not isinstance(bin_str, str):
        raise TypeError
    if bin_str == "":
        raise ValueError

    value = 0
    for char in bin_str:
        if char not in ("0", "1"):
            raise ValueError
        value = value * 2 + int(char)
    return value
