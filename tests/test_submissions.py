# -*- coding: utf-8 -*-
"""Автоматическая проверка работ, сданных через Pull Request.

Тесты ищут решения по шаблонам:

* submissions/<студент>/hw-01-triangle/triangle.py
* submissions/<студент>/hw-02-sort/sort.py

Пустые папки с .gitkeep не создают тестов. Если в PR нет ни одного решения,
выполняется тест test_at_least_one_submission и PR получает красный статус.
"""

import ast
import builtins
import contextlib
import importlib.util
import io
from functools import lru_cache
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

TRIANGLE_FILES = sorted(ROOT.glob("submissions/*/hw-01-triangle/triangle.py"))
SORT_FILES = sorted(ROOT.glob("submissions/*/hw-02-sort/sort.py"))
COURSE_TASK_FILES = [
    path
    for number in range(1, 31)
    for path in sorted(ROOT.glob(f"submissions/*/task_{number:02}/task_{number:02}.py"))
]


def _test_id(path):
    return path.relative_to(ROOT).as_posix()


@lru_cache(maxsize=None)
def load_solution(path):
    """Импортирует решение, запрещая вывод и input() на этапе импорта."""
    path = Path(path)
    module_name = f"submission_{abs(hash(str(path)))}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)

    original_input = builtins.input

    def forbidden_input(*args, **kwargs):
        raise AssertionError("input() вызывается при импорте решения")

    builtins.input = forbidden_input
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            spec.loader.exec_module(module)
    finally:
        builtins.input = original_input

    assert output.getvalue() == "", (
        "решение печатает текст при импорте; уберите print() из верхнего уровня"
    )
    return module


def test_at_least_one_submission():
    assert TRIANGLE_FILES or SORT_FILES or COURSE_TASK_FILES, (
        "PR должен содержать решение в submissions/<фамилия>/<задание>/. "
        "Сейчас не найдено ни triangle.py, ни sort.py, ни task_NN.py."
    )


TRIANGLE_CASES = [
    (3, 4, 5, "разносторонний"),
    (5, 5, 5, "равносторонний"),
    (5, 5, 8, "равнобедренный"),
    (1, 2, 3, "не треугольник"),
    (0, 5, 5, "не треугольник"),
    (-1, 5, 5, "не треугольник"),
    (1, 1, 1, "равносторонний"),
    (1, 1, 2, "не треугольник"),
    (2, 2, 3, "равнобедренный"),
    (10, 7, 4, "разносторонний"),
    (100, 100, 199, "равнобедренный"),
    (2.5, 2.5, 3.0, "равнобедренный"),
]


@pytest.mark.parametrize("path", TRIANGLE_FILES, ids=_test_id)
def test_triangle_has_function(path, capsys):
    module = load_solution(path)
    assert callable(getattr(module, "classify_triangle", None)), (
        "нужна функция classify_triangle(a, b, c)"
    )
    capsys.readouterr()


@pytest.mark.parametrize("path", TRIANGLE_FILES, ids=_test_id)
@pytest.mark.parametrize("a,b,c,expected", TRIANGLE_CASES,
                         ids=lambda value: str(value))
def test_triangle_cases(path, a, b, c, expected, capsys):
    module = load_solution(path)
    result = module.classify_triangle(a, b, c)
    captured = capsys.readouterr()
    assert captured.out == "", "функция не должна печатать результат"
    assert result == expected, (
        f"classify_triangle({a}, {b}, {c}) вернула {result!r}, ожидалось {expected!r}"
    )


SORT_CASES = [
    ([3, 1, 4, 1, 5], [1, 1, 3, 4, 5]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([1, 2, 3], [1, 2, 3]),
    ([], []),
    ([7], [7]),
    ([2, 2], [2, 2]),
    ([-1, 0, -5], [-5, -1, 0]),
    ([5, 1, 4, 2, 2], [1, 2, 2, 4, 5]),
    ([3.5, 1.2, 3.5], [1.2, 3.5, 3.5]),
]

BANNED_MODULES = {"heapq", "bisect", "numpy", "pandas"}
ALGORITHM_HINTS = (
    "пузыр", "вставк", "выбор", "слиян", "быстр",
    "o(n", "o(log", "сложн",
)


def _header_text(path):
    text = path.read_text(encoding="utf-8")
    marker = text.find("\ndef ")
    if marker == -1:
        marker = text.find("\nclass ")
    return text[:marker if marker != -1 else len(text)].lower()


def test_sort_header_describes_algorithm(path=None):
    for path in SORT_FILES:
        header = _header_text(path)
        assert any(hint in header for hint in ALGORITHM_HINTS), (
            f"{_test_id(path)}: в начале файла нужен комментарий "
            "с названием алгоритма и сложностью"
        )


@pytest.mark.parametrize("path", SORT_FILES, ids=_test_id)
def test_sort_has_function(path, capsys):
    module = load_solution(path)
    assert callable(getattr(module, "sort_numbers", None)), (
        "нужна функция sort_numbers(values)"
    )
    capsys.readouterr()


@pytest.mark.parametrize("path", SORT_FILES, ids=_test_id)
def test_sort_no_builtin_helpers(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "sorted":
                pytest.fail("sorted() использовать нельзя")
            if isinstance(node.func, ast.Attribute) and node.func.attr == "sort":
                pytest.fail("list.sort() использовать нельзя")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in BANNED_MODULES:
                    pytest.fail(f"импорт {alias.name} запрещён")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in BANNED_MODULES:
                pytest.fail(f"импорт {node.module} запрещён")


@pytest.mark.parametrize("path", SORT_FILES, ids=_test_id)
@pytest.mark.parametrize("values,expected", SORT_CASES,
                         ids=lambda value: repr(value))
def test_sort_cases(path, values, expected, capsys):
    module = load_solution(path)
    original = list(values)
    result = module.sort_numbers(values)
    captured = capsys.readouterr()
    assert captured.out == "", "функция не должна печатать результат"
    assert result == expected, (
        f"sort_numbers({values!r}) вернула {result!r}, ожидалось {expected!r}"
    )
    assert values == original, "исходный список менять нельзя"
    assert result is not values, "нужен новый список, а не сортировка на месте"
