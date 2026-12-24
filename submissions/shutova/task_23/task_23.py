def accumulator():
    total = 0
    while True:
        number = yield total  # выдает total  и дже продолжения цикла через send()
        if number is None:
            return total
        total += number
