def flatten(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError

    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))  # добавляет не список
        else:
            result.append(item)
    return result
