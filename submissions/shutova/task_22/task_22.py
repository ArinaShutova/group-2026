def iter_valid_rows(lines):
    # iter() сразу вызывает TypeError, если lines нельзя перебрать
    return parse_rows(iter(lines))


def parse_rows(lines):
    for line in lines:
        parts = line.split(";")
        if len(parts) != 2:
            continue

        name = parts[0].strip()
        try:
            grade = int(parts[1])
        except ValueError:
            continue

        if name and 1 <= grade <= 5:
            yield name, grade
