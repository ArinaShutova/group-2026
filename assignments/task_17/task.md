# task_17 — Конвертация CSV в JSON

**Дедлайн:** 24 декабря 2026, 23:59 МСК (общий для задач курса).

**Файл решения:** `submissions/<фамилия>/task_17/task_17.py`

**Ветка:** `<фамилия>/task-17`

**Условие.** Реализуйте `csv_to_json(csv_path: str | pathlib.Path, json_path: str | pathlib.Path) -> list[dict]`. Прочитайте CSV с колонками `name,age,grade` через `csv.DictReader`. Поля `age` и `grade` преобразуйте в `int`, `name` оставьте строкой. Запишите список записей в JSON-кодировке UTF-8 с `ensure_ascii=False` и `indent=2`. Функция также возвращает записанный список.

**Ожидаемый результат и ошибки.** Заголовок без строк данных даёт `[]`. Отсутствующий входной файл приводит к `FileNotFoundError`, некорректное числовое поле — к `ValueError`. JSON должен повторно читаться через `json.load`, числовые поля должны быть числами, кириллица — сохранена.

```python
# CSV: name,age,grade\nАня,20,5\nБоря,21,4
# assert csv_to_json(src, dst) == [
#     {"name": "Аня", "age": 20, "grade": 5},
#     {"name": "Боря", "age": 21, "grade": 4},
# ]
```
