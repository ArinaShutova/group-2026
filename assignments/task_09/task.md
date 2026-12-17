# task_09 — Разбор оценки с собственной иерархией исключений

**Дедлайн:** 24 декабря 2026, 23:59 МСК (общий для задач курса).

**Файл решения:** `submissions/<фамилия>/task_09/task_09.py`

**Ветка:** `<фамилия>/task-09`

**Условие.** Создайте `AppError(Exception)`, `ValidationError(AppError)` и `DataFormatError(AppError)`, а затем реализуйте `parse_grade(value: object) -> int`. Функция преобразует целое число или строку с целым числом в оценку от 1 до 5 включительно. Нечисловые данные должны приводить к `DataFormatError`; если при преобразовании возник `ValueError` или `TypeError`, сохраните его как `__cause__` с помощью `raise ... from ...`. Значение вне диапазона должно приводить к `ValidationError`.

`bool` и дробные значения не считаются допустимыми оценками.

**Ожидаемый результат.** Обе специальные ошибки являются подклассами `AppError`. При неверном формате причина исключения доступна через `__cause__`.

```python
assert parse_grade("5") == 5
assert parse_grade(1) == 1
# parse_grade("x") -> DataFormatError; exc.__cause__ is ValueError
# parse_grade(7) -> ValidationError
# parse_grade(True) -> DataFormatError
```
