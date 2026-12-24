class AppError(Exception):
    pass


class ValidationError(AppError):  # вне диапазона
    pass


class DataFormatError(AppError):  # не того формата
    pass


def parse_grade(value: object) -> int:
    try:
        if isinstance(value, (bool, float)):
            raise TypeError
        grade = int(value)
    except (ValueError, TypeError) as error:
        raise DataFormatError from error

    if grade < 1 or grade > 5:
        raise ValidationError
    return grade
