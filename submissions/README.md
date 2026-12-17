# submissions — папки студентов

В этом каталоге лежит по папке на каждого студента группы ШАД-112. Внутри папки студента — по папке на каждое задание.

| Студент | Папка | Ветка hw-01 | Ветка hw-02 |
|---|---|---|---|
| Алимов Егор Андреевич | `alimov` | `alimov/hw-01` | `alimov/hw-02` |
| Ахадов Юсиф Рафиг оглы | `akhadov` | `akhadov/hw-01` | `akhadov/hw-02` |
| Борисов Тимофей Алексеевич | `borisov` | `borisov/hw-01` | `borisov/hw-02` |
| Бушкова Ксения Эдуардовна | `bushkova` | `bushkova/hw-01` | `bushkova/hw-02` |
| Галыш Кирилл Олегович | `galysh` | `galysh/hw-01` | `galysh/hw-02` |
| Голота Гордей Владимирович | `golota` | `golota/hw-01` | `golota/hw-02` |
| Грунин Кирилл Сергеевич | `grunin` | `grunin/hw-01` | `grunin/hw-02` |
| Донской Александр Евгеньевич | `donskoy` | `donskoy/hw-01` | `donskoy/hw-02` |
| Желнов Андрей Сергеевич | `zhelnov` | `zhelnov/hw-01` | `zhelnov/hw-02` |
| Лозовой Данил Русланович | `lozovoy` | `lozovoy/hw-01` | `lozovoy/hw-02` |
| Мачкалян Борис Михайлович | `machkalyan` | `machkalyan/hw-01` | `machkalyan/hw-02` |
| Медведев Андрей Олегович | `medvedev` | `medvedev/hw-01` | `medvedev/hw-02` |
| Мистякимова Камилла Ильдаровна | `mistyakimova` | `mistyakimova/hw-01` | `mistyakimova/hw-02` |
| Митрохин Кирилл Викторович | `mitrokhin` | `mitrokhin/hw-01` | `mitrokhin/hw-02` |
| Николаева Надежда Антоновна | `nikolaeva` | `nikolaeva/hw-01` | `nikolaeva/hw-02` |
| Новиков Степан Константинович | `novikov` | `novikov/hw-01` | `novikov/hw-02` |
| Оншин Александр Николаевич | `onshin` | `onshin/hw-01` | `onshin/hw-02` |
| Сорокин Андрей Алексеевич | `sorokin` | `sorokin/hw-01` | `sorokin/hw-02` |
| Тараш Владислав Денисович | `tarash` | `tarash/hw-01` | `tarash/hw-02` |
| Шутова Арина Сергеевна | `shutova` | `shutova/hw-01` | `shutova/hw-02` |

## Что куда класть

| Задание | Папка | Файл | Функция |
|---|---|---|---|
| hw-01 | `hw-01-triangle` | `triangle.py` | `classify_triangle(a, b, c)` |
| hw-02 | `hw-02-sort` | `sort.py` | `sort_numbers(values)` |

Пример для студента Алимов:

```text
submissions/alimov/
├── hw-01-triangle/
│   └── triangle.py
└── hw-02-sort/
    └── sort.py
```

## Правила

- Меняйте только свою папку. Чужие папки и `assignments/` трогать нельзя.
- На каждое задание — своя ветка от свежего `main`: `<фамилия>/hw-01` или `<фамилия>/hw-02`.
- Ветка называется по фамилии латиницей в нижнем регистре, как в таблице.
- Файлы с решением кладите в корень папки задания, без вложенных подпапок.
- Файлы `.gitkeep` в папках нужны только для того, чтобы пустые папки попали в репозиторий: удалять их не нужно, но и решение рядом с ними ничему не мешает.
- Не коммитьте `__pycache__/`, `.venv/`, `.idea/`, `.vscode/` и логи.
- Подробные правила сдачи, дедлайны и команды git — в корневом [`README.md`](../README.md).
