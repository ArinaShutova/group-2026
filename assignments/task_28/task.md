# task_28 — Метрика F1 и собственная ошибка

**Дедлайн:** 24 декабря 2026, 23:59 МСК (общий для задач курса).

**Файл решения:** `submissions/<фамилия>/task_28/task_28.py`

**Ветка:** `<фамилия>/task-28`

**Условие.** Реализуйте исключения `AppError(Exception)` и `MetricError(AppError)`, базовый класс `Metric` с методом `compute(data)`, возбуждающим `NotImplementedError`, и наследника `F1`. Метод `F1.compute(data)` принимает пару `(precision, recall)` и возвращает гармоническое среднее `2 * precision * recall / (precision + recall)`. Метод `F1.report(data)` возвращает строку `f"f1 = {value:.3f}"`.

**Ожидаемый результат и ошибки.** Пара должна содержать два неотрицательных числа типа `int` или `float` (но не `bool`). Неверный формат данных, отрицательные значения или нулевой знаменатель приводят к `MetricError`, а не к `ZeroDivisionError`. `F1` не принимает аргументов конструктора.

```python
assert F1().compute((0.8, 0.5)) == 0.6153846153846154
assert F1().report((0.8, 0.5)) == "f1 = 0.615"
assert issubclass(MetricError, AppError)
# F1().compute((0, 0)) -> MetricError
```
