# Приём домашних заданий — Системы программирования Python

Группа **ШАД-112**, 2026/2027 учебный год. Один репозиторий на группу: папка на студента, папка на задание, Pull Request как акт сдачи.

## Правила сдачи

1. Сдача = Pull Request в `main` из ветки `<фамилия>/<номер-задания>`.
2. Решение кладите в `submissions/<фамилия>/<папка-задания>/`.
3. Дедлайн: **24 декабря 2026, 23:59 МСК** для всех заданий. Коммит позже дедлайна = сдано с опозданием.
4. Имя файла и имена функций — как в `task.md`, иначе не проверяется.
5. Вопросы — в комментарии к PR, не в почту.

## Задания

| Задание | Папка задания | Дедлайн | Файл решения | Что сдаётся |
|---|---|---|---|---|
| hw-01 | `hw-01-triangle` | 24 декабря 2026, 23:59 МСК | `triangle.py` | функция `classify_triangle(a, b, c)` |
| hw-02 | `hw-02-sort` | 24 декабря 2026, 23:59 МСК | `sort.py` | функция `sort_numbers(values)` |

Полные условия: [`assignments/hw-01-triangle/task.md`](assignments/hw-01-triangle/task.md) и [`assignments/hw-02-sort/task.md`](assignments/hw-02-sort/task.md).

### Задачи курса: task_01 … task_30

В папках `assignments/task_NN/` размещены 30 задач из сборника «30 задач по курсу». У каждой — своя ветка `<фамилия>/task-NN` и файл решения `submissions/<фамилия>/task_NN/task_NN.py`. Папки студентов для этих задач создавать заранее не нужно: студент сам создаёт их в своём PR.

| № | Задача | Файл решения |
|---|---|---|
| [01](assignments/task_01/task.md) | Перевод двоичной строки в десятичное число | `task_01.py` |
| [02](assignments/task_02/task.md) | Корни комплексного числа | `task_02.py` |
| [03](assignments/task_03/task.md) | Римские числа из строки | `task_03.py` |
| [04](assignments/task_04/task.md) | Очистка файла зависимостей | `task_04.py` |
| [05](assignments/task_05/task.md) | Проверка надёжности пароля | `task_05.py` |
| [06](assignments/task_06/task.md) | FizzBuzz | `task_06.py` |
| [07](assignments/task_07/task.md) | Поиск повторяющегося числа алгоритмом Флойда | `task_07.py` |
| [08](assignments/task_08/task.md) | Снятие денег со счёта | `task_08.py` |
| [09](assignments/task_09/task.md) | Разбор оценки с собственной иерархией исключений | `task_09.py` |
| [10](assignments/task_10/task.md) | Чтение числа с полной конструкцией `try` | `task_10.py` |
| [11](assignments/task_11/task.md) | Сводка успеваемости студентов | `task_11.py` |
| [12](assignments/task_12/task.md) | Анализ участников кружков | `task_12.py` |
| [13](assignments/task_13/task.md) | Группировка анаграмм | `task_13.py` |
| [14](assignments/task_14/task.md) | Независимые счётчики на замыканиях | `task_14.py` |
| [15](assignments/task_15/task.md) | Рекурсивное разворачивание вложенного списка | `task_15.py` |
| [16](assignments/task_16/task.md) | Размер файлов верхнего уровня | `task_16.py` |
| [17](assignments/task_17/task.md) | Конвертация CSV в JSON | `task_17.py` |
| [18](assignments/task_18/task.md) | Поиск файлов с одинаковым содержимым | `task_18.py` |
| [19](assignments/task_19/task.md) | Бинарный поиск | `task_19.py` |
| [20](assignments/task_20/task.md) | Сортировка вставками | `task_20.py` |
| [21](assignments/task_21/task.md) | Класс-итератор обратного отсчёта | `task_21.py` |
| [22](assignments/task_22/task.md) | Генератор корректных строк ведомости | `task_22.py` |
| [23](assignments/task_23/task.md) | Генератор-аккумулятор с `send()` | `task_23.py` |
| [24](assignments/task_24/task.md) | Класс банковского счёта | `task_24.py` |
| [25](assignments/task_25/task.md) | Вектор как последовательность | `task_25.py` |
| [26](assignments/task_26/task.md) | Иерархия геометрических фигур | `task_26.py` |
| [27](assignments/task_27/task.md) | Температура через `@property` | `task_27.py` |
| [28](assignments/task_28/task.md) | Метрика F1 и собственная ошибка | `task_28.py` |
| [29](assignments/task_29/task.md) | Параметрический декоратор `repeat` | `task_29.py` |
| [30](assignments/task_30/task.md) | Валидирующий дескриптор цены со слотами | `task_30.py` |

## Как сдать работу

Фамилия и номер задания — латиницей в нижнем регистре. Свою папку и список студентов смотрите в [`submissions/README.md`](submissions/README.md).

```bash
git clone <url-репозитория>
cd group-2026

# 1. Создайте ветку под задание (ответвитесь от свежего main)
git switch main
git pull
git switch -c ivanov/hw-01

# 2. Положите решение в свою папку
#    submissions/ivanov/hw-01-triangle/triangle.py

# 3. Проверьте, что попало в коммит
git status
git add submissions/ivanov/hw-01-triangle/triangle.py
git commit -m "submissions: ivanov hw-01"
git push -u origin ivanov/hw-01
```

Для задачи курса всё то же, но имена другие:

```bash
git switch main
git pull
git switch -c ivanov/task-07
# решение: submissions/ivanov/task_07/task_07.py
git add submissions/ivanov/task_07/task_07.py
git commit -m "submissions: ivanov task-07"
git push -u origin ivanov/task-07
```

После `git push` откройте Pull Request **в `main`**:

- заголовок: `ivanov/hw-01`;
- опишите работу по шаблону PR (он подставится автоматически);
- убедитесь, что в изменённых файлах только ваша папка задания.

Следующее задание — новая ветка от обновлённого `main`:

```bash
git switch main
git pull
git switch -c ivanov/hw-02
```

## Именование

- Папка студента — фамилия латиницей в нижнем регистре: `ivanov`, `petrov`.
- Ветка — `<фамилия>/hw-01`, `<фамилия>/hw-02` или `<фамилия>/task-NN`.
- Папка задания — точно как в таблице: `hw-01-triangle`, `hw-02-sort`.
- Файл решения и имена функций — точно как в `task.md`.
- Файлы с решением кладите в корень папки задания, без вложенных подпапок.

## Дедлайн и опоздания

- Дедлайн для всех заданий — **24 декабря 2026, 23:59 МСК**.
- Срок определяется по времени последнего коммита в ветке PR (его видно в PR и в `git log`).
- PR, открытый или обновлённый после срока, **принимается с пометкой «сдано с опозданием»**. Итоговую оценку с учётом опоздания преподаватель выставляет на своё усмотрение.
- Если ветка создана до срока, а коммит — после, работа считается сданной с опозданием.

## Проверка и исправления

- Преподаватель смотрит PR и пишет замечания комментарием прямо в нём.
- Чтобы исправить работу, **не создавайте новый PR**: пушите новые коммиты в ту же ветку. Они появятся в существующем PR, история исправлений сохранится.
- После принятия преподаватель сам вливает PR в `main` кнопкой Merge. Студенту мержить не нужно.
- Повторная сдача после мержа — только по договорённости с преподавателем и новым PR.

## Автоматическая проверка

Каждый Pull Request в `main` запускает workflow **Autograde homework** (`.github/workflows/autograde.yml`). Он устанавливает Python 3.12 и `pytest`, затем выполняет тесты из `tests/test_submissions.py`.

- Тесты находят решения по путям `submissions/<фамилия>/hw-01-triangle/triangle.py`, `submissions/<фамилия>/hw-02-sort/sort.py` и `submissions/<фамилия>/task_NN/task_NN.py`; пустые папки с `.gitkeep` игнорируются.
- Для `hw-01-triangle` проверяются все случаи из `task.md`: типы треугольника, вырожденные и невалидные стороны, дробные числа, а также отсутствие печати и вызова `input()` при импорте.
- Для `hw-02-sort` проверяются результаты сортировки, неизменяемость исходного списка, новый список в результате, запрет `sorted()`, `list.sort()`, `heapq`, `bisect`, `numpy`, `pandas` и наличие комментария об алгоритме и сложности в начале файла.
- Для `task_01` … `task_30` проверяются сигнатуры, результаты, граничные случаи и исключения, перечисленные в соответствующих `task.md`; тесты лежат в `tests/test_course_tasks.py`.
- Проверка **обязательная**: пока она не пройдёт, MERGE в `main` заблокирован. Если тесты красные, откройте PR, посмотрите вывод в разделе **Checks**, исправьте решение и запушьте коммит в ту же ветку.
- Не меняйте файлы в `tests/` и `.github/workflows/`, чтобы обойти проверку: они защищены той же веткой `main`, а PR с их изменением не считается сдачей.

## Что запрещено

- Пушить напрямую в `main` (ветка защищена).
- Менять файлы в `assignments/` и папки других студентов.
- Класть в репозиторий `__pycache__/`, `.venv/`, `.idea/`, `.vscode/`, логи и другие служебные файлы.
- Менять чужие работы в своём PR.

## Для преподавателя: настройка GitHub

1. Создайте **пустой** репозиторий `group-2026` (без README и .gitignore), затем загрузите в него этот репозиторий:
   ```bash
   git remote add origin <url-репозитория>
   git push -u origin main
   ```
2. Добавьте студентов в **Collaborators** с ролью **Write**: `Settings → Collaborators → Add people`. Без права записи студент не сможет запушить ветку в этот репозиторий, а форк усложнит сдачу.
3. Защитите `main`: `Settings → Branches → Add branch protection rule`, шаблон `main`, включите **Require a pull request before merging** и **Require status checks to pass before merging** с обязательным чеком **Autograde homework**. Тогда прямой push в `main` будет невозможен, а MERGE станет доступен только после зелёных автотестов.
4. Просмотр сдачи: вкладка **Pull requests**. Заголовок `ivanov/hw-01` показывает, кто и что сдал; время последнего коммита видно в PR, а результат автотестов — внизу PR и во вкладке **Checks**.
5. Проверка: комментарий в PR с замечаниями. После принятия — **Merge pull request**. Если нужны новые коммиты, оставьте PR открытым.
6. Скачивание проверки: `git fetch origin` и ветка `ivanov/hw-01`, либо вкладка **Files changed**.

Для GitLab: роль **Developer**, защищённая ветка `main` (Allowed to push: No one), сдача — Merge Request из `<фамилия>/hw-01` в `main`.

## Полезные команды

```bash
git branch -a                 # какие ветки есть
git log --oneline --all       # история всех веток
git log origin/main..HEAD     # что войдёт в ваш PR
git fetch origin              # подтянуть свежие ветки
git switch main && git pull   # обновить main перед новой работой
```
