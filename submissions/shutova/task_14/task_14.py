def make_counter(start: int = 0):
    if type(start) is not int:
        raise TypeError

    value = start

    def counter():
        nonlocal value
        value += 1
        return value

    return counter
