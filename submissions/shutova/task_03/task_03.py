VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_list(text: str) -> list[int]:
    if not isinstance(text, str):
        raise TypeError

    result = []
    total = 0  # накопитель
    previous = 0  # значение предыдущей римской цифры
    for char in text + "!":
        if char == "!":
            if total > 0:
                result.append(total)
            total = 0
            previous = 0
        elif char in VALUES:
            current = VALUES[char]
            total += current
            if previous < current:
                # previous уже прибавлено, поэтому вычитаем его дважды
                total -= 2 * previous
            previous = current
        else:
            raise ValueError
    return result


