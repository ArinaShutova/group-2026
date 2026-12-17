# task_26 — Иерархия геометрических фигур

**Дедлайн:** 24 декабря 2026, 23:59 МСК (общий для задач курса).

**Файл решения:** `submissions/<фамилия>/task_26/task_26.py`

**Ветка:** `<фамилия>/task-26`

**Условие.** Создайте базовый класс `Shape` с методом `area()`, возбуждающим `NotImplementedError`, и два наследника: `Circle(radius)` и `Rectangle(width, height)`. `Circle.area()` возвращает `math.pi * radius ** 2`, `Rectangle.area()` — `width * height`. Функция `total_area(shapes)` суммирует площади переданных фигур.

**Ожидаемый результат и ошибки.** Радиус и стороны прямоугольника должны быть положительными; иначе конструктор возбуждает `ValueError`. Для пустого списка `total_area` возвращает `0.0`. Вызов `Shape().area()` возбуждает `NotImplementedError`.

```python
assert round(Circle(2).area(), 2) == 12.57
assert Rectangle(2, 3).area() == 6
assert round(total_area([Circle(2), Rectangle(2, 3)]), 2) == 18.57
assert total_area([]) == 0.0
```
