def student_report(students: list[tuple[str, list[int]]]) -> dict[str, object]:
    averages = {}
    with_two = []
    best = None
    best_average = 0

    for name, grades in students:
        if not isinstance(name, str):
            raise TypeError
        if name == "" or len(grades) == 0:
            raise ValueError
        for grade in grades:
            if type(grade) is not int:
                raise TypeError
            if grade < 2 or grade > 5:
                raise ValueError

        average = sum(grades) / len(grades)
        averages[name] = round(average, 2)
        if average > best_average:
            best = name
            best_average = average
        if 2 in grades:
            with_two.append(name)

    return {"averages": averages, "best": best, "with_two": with_two}
