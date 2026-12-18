# -*- coding: utf-8 -*-
"""Автопроверка 30 задач курса из assignments/task_NN.

Решение ищется по пути submissions/<фамилия>/task_NN/task_NN.py.
"""

import ast
import builtins
import contextlib
import importlib.util
import inspect
import io
import math
import tempfile
from functools import lru_cache
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

SOLUTIONS = []
for number in range(1, 31):
    for path in sorted(ROOT.glob(f"submissions/*/task_{number:02}/task_{number:02}.py")):
        SOLUTIONS.append((number, path))


def _solution_id(item):
    number, path = item
    return f"task_{number:02}:{path.relative_to(ROOT).as_posix()}"


@lru_cache(maxsize=None)
def load_solution(path):
    path = Path(path)
    module_name = f"course_task_{abs(hash(str(path)))}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)

    original_input = builtins.input

    def forbidden_input(*args, **kwargs):
        raise AssertionError("input() при импорте решения")

    builtins.input = forbidden_input
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            spec.loader.exec_module(module)
    finally:
        builtins.input = original_input
    assert output.getvalue() == "", "решение печатает текст при импорте"
    return module


def raises(exc, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc:
        return
    raise AssertionError(f"expected {exc.__name__}")


def ast_tree(path):
    return ast.parse(Path(path).read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Проверки по задачам
# ---------------------------------------------------------------------------

def check_01(m, path):
    assert m.bin_to_dec("0") == 0
    assert m.bin_to_dec("00010101") == 21
    assert m.bin_to_dec("11111111") == 255
    raises(TypeError, m.bin_to_dec, None)
    raises(ValueError, m.bin_to_dec, "")
    raises(ValueError, m.bin_to_dec, "102")
    tree = ast_tree(path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("bin", "int") and len(node.args) >= 2:
                pytest.fail("нельзя использовать int(s, 2) или bin()")


def check_02(m, path):
    roots = m.complex_roots(1 + 0j, 4)
    assert len(roots) == 4
    assert all(abs(root ** 4 - 1) < 1e-9 for root in roots)
    assert m.complex_roots(0j, 3) == [0j, 0j, 0j]
    raises(ValueError, m.complex_roots, 1 + 0j, 0)
    raises(TypeError, m.complex_roots, 1 + 0j, True)
    raises(TypeError, m.complex_roots, 1 + 0j, 2.0)
    for node in ast.walk(ast_tree(path)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "cmath":
                    pytest.fail("cmath использовать нельзя")
        if isinstance(node, ast.ImportFrom) and node.module == "cmath":
            pytest.fail("cmath использовать нельзя")


def check_03(m, path):
    assert m.roman_list("XIII!II!MCMXCIV") == [13, 2, 1994]
    assert m.roman_list("X!!V") == [10, 5]
    assert m.roman_list("") == []
    assert m.roman_list("!!!") == []
    raises(ValueError, m.roman_list, "XQ")
    raises(TypeError, m.roman_list, None)
    for node in ast.walk(ast_tree(path)):
        if isinstance(node, ast.Attribute) and node.attr in ("split", "partition"):
            pytest.fail("str.split()/partition() использовать нельзя")
        if isinstance(node, ast.Import) and any(a.name == "re" for a in node.names):
            pytest.fail("re использовать нельзя")


def check_04(m):
    lines = [
        "Requests==2.25.1", "# comment", "requests==2.31.0",
        "flask>=2.0", "pytest==8.3.2", "",
    ]
    assert m.clean_requirements(lines) == [
        "pytest==8.3.2", "requests==2.31.0",
    ]
    assert m.clean_requirements([]) == []
    assert lines[0] == "Requests==2.25.1"
    raises(TypeError, m.clean_requirements, ["pytest==8.0", 5])


def check_05(m):
    assert m.check_password("Abc12345") == []
    assert m.check_password("abc") == [
        "too_short", "no_digit", "no_upper",
    ]
    assert m.check_password("") == [
        "too_short", "no_digit", "no_upper", "no_lower",
    ]
    raises(TypeError, m.check_password, None)


def check_06(m):
    assert m.fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert m.fizzbuzz(15)[-2:] == ["14", "FizzBuzz"]
    assert m.fizzbuzz(0) == []
    raises(TypeError, m.fizzbuzz, True)
    raises(ValueError, m.fizzbuzz, -1)


def check_07(m):
    assert m.find_duplicate([1, 3, 4, 2, 2]) == 2
    assert m.find_duplicate([3, 1, 3, 2]) == 3
    assert m.find_duplicate([2, 2, 2, 2]) == 2
    raises(ValueError, m.find_duplicate, [1, 2, 3])
    raises(ValueError, m.find_duplicate, [0, 1, 2])


def check_08(m):
    assert m.withdraw(1000, 300) == 700
    assert m.withdraw(1000, 1000) == 0
    raises(TypeError, m.withdraw, 100, True)
    try:
        m.withdraw(100, 0)
    except ValueError as exc:
        assert str(exc) == "Сумма должна быть положительной"
    else:
        pytest.fail("ожидалась ValueError")
    raises(ValueError, m.withdraw, 100, 101)


def check_09(m):
    assert m.parse_grade("5") == 5
    assert m.parse_grade(1) == 1
    raises(m.DataFormatError, m.parse_grade, "x")
    raises(m.DataFormatError, m.parse_grade, True)
    raises(m.ValidationError, m.parse_grade, 7)
    assert issubclass(m.ValidationError, m.AppError)
    assert issubclass(m.DataFormatError, m.AppError)
    try:
        m.parse_grade("x")
    except m.DataFormatError as exc:
        assert isinstance(exc.__cause__, ValueError)


def check_10(m):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        assert m.read_number("12") == 12
    assert output.getvalue().splitlines() == ["успех", "готово"]
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        assert m.read_number("abc") is None
    assert output.getvalue().splitlines() == ["ошибка", "готово"]


def check_11(m):
    students = [("Света", [5, 4, 5]), ("Вася", [3, 4, 2]), ("Миша", [5, 5, 5])]
    assert m.student_report(students) == {
        "averages": {"Света": 4.67, "Вася": 3.0, "Миша": 5.0},
        "best": "Миша",
        "with_two": ["Вася"],
    }
    assert m.student_report([]) == {
        "averages": {}, "best": None, "with_two": [],
    }
    raises(TypeError, m.student_report, [("Аня", [True])])
    raises(ValueError, m.student_report, [("Аня", [6])])
    raises(ValueError, m.student_report, [("", [5])])
    raises(ValueError, m.student_report, [("Аня", [])])


def check_12(m):
    result = m.analyze_clubs(
        ["Аня", "Боря", "Аня"], ["Боря", "Вера"], ["Аня", "Боря", "Вера", "Глеб"]
    )
    assert result == {
        "any": {"Аня", "Боря", "Вера"},
        "both": {"Боря"},
        "only_first": {"Аня"},
        "none": {"Глеб"},
    }
    assert m.analyze_clubs([], [], []) == {
        "any": set(), "both": set(), "only_first": set(), "none": set(),
    }


def check_13(m):
    groups = m.group_anagrams(["Кот", "ток", "сок", "кто"])
    normalized = sorted([sorted(word.lower() for word in g) for g in groups])
    assert normalized == [["кот", "кто", "ток"], ["сок"]]
    assert m.group_anagrams([]) == []
    raises(TypeError, m.group_anagrams, "abc")
    raises(TypeError, m.group_anagrams, ["a", 2])


def check_14(m):
    c1 = m.make_counter()
    c2 = m.make_counter(10)
    assert (c1(), c1(), c2(), c1(), c2()) == (1, 2, 11, 3, 12)
    assert m.make_counter(-1)() == 0
    raises(TypeError, m.make_counter, True)


def check_15(m):
    assert m.flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
    assert m.flatten([1, ["ab", (2, 3), []]]) == [1, "ab", (2, 3)]
    assert m.flatten([]) == []
    raises(TypeError, m.flatten, "abc")


def check_16(m):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        (base / "a.txt").write_bytes(b"12345")
        (base / "b.csv").write_bytes(b"0123456789")
        (base / "sub").mkdir()
        (base / "sub" / "c.txt").write_bytes(b"x" * 100)
        assert m.folder_size(base) == (2, 15)
        (base / "empty").mkdir()
        assert m.folder_size(base / "empty") == (0, 0)
        raises(NotADirectoryError, m.folder_size, base / "a.txt")
    raises(FileNotFoundError, m.folder_size, Path(tempfile.gettempdir()) / "missing_14670118")


def check_17(m):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        src = base / "students.csv"
        dst = base / "students.json"
        src.write_text("name,age,grade\nАня,20,5\nБоря,21,4\n", encoding="utf-8")
        assert m.csv_to_json(src, dst) == [
            {"name": "Аня", "age": 20, "grade": 5},
            {"name": "Боря", "age": 21, "grade": 4},
        ]
        assert "Аня" in dst.read_text(encoding="utf-8")
        src.write_text("name,age,grade\nАня,x,5\n", encoding="utf-8")
        raises(ValueError, m.csv_to_json, src, dst)
        raises(FileNotFoundError, m.csv_to_json, base / "missing.csv", dst)


def check_18(m):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        assert m.find_duplicate_files(base) == []
        (base / "a").mkdir()
        (base / "b").mkdir()
        (base / "c").mkdir()
        (base / "a" / "x.txt").write_text("same", encoding="utf-8")
        (base / "b" / "y.txt").write_text("same", encoding="utf-8")
        (base / "c" / "z.txt").write_text("other", encoding="utf-8")
        assert m.find_duplicate_files(base) == [["a/x.txt", "b/y.txt"]]
        raises(FileNotFoundError, m.find_duplicate_files, base / "missing")


def check_19(m):
    assert m.binary_search([1, 3, 5, 7, 9], 7) == 3
    assert m.binary_search([1, 3, 5, 7, 9], 2) == -1
    assert m.binary_search([], 1) == -1
    raises(TypeError, m.binary_search, "123", 1)


def check_20(m, path):
    values = [5, 2, 4, 2, -1]
    result = m.insertion_sort(values)
    assert result == [-1, 2, 2, 4, 5]
    assert values == [5, 2, 4, 2, -1]
    assert m.insertion_sort([]) == []
    for node in ast.walk(ast_tree(path)):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "sorted":
                pytest.fail("sorted() использовать нельзя")
            if isinstance(node.func, ast.Attribute) and node.func.attr == "sort":
                pytest.fail("list.sort() использовать нельзя")
        if isinstance(node, ast.Import) and any(
            a.name.split(".")[0] in ("bisect", "heapq", "numpy", "pandas")
            for a in node.names
        ):
            pytest.fail("готовые сортировки использовать нельзя")


def check_21(m):
    countdown = m.CountDown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]
    assert list(m.CountDown(0)) == []
    raises(TypeError, m.CountDown, True)


def check_22(m):
    rows = [" Аня ; 5 ", "битая", "Петя;x", "Оля;7", "Вася;4"]
    assert list(m.iter_valid_rows(rows)) == [("Аня", 5), ("Вася", 4)]
    assert list(m.iter_valid_rows([])) == []
    raises(TypeError, m.iter_valid_rows, 123)


def check_23(m):
    gen = m.accumulator()
    raises(TypeError, gen.send, 5)
    gen = m.accumulator()
    assert next(gen) == 0
    assert gen.send(10) == 10
    assert gen.send(5) == 15
    try:
        gen.send(None)
    except StopIteration as exc:
        assert exc.value == 15
    else:
        pytest.fail("ожидалась StopIteration")


def check_24(m):
    account = m.BankAccount("Аня", 100)
    assert account.deposit(50) == 150
    assert account.withdraw(30) == 120
    assert repr(account) == "BankAccount('Аня', 120)"
    assert m.BankAccount.bank_name == "МИИТ-Банк"
    raises(ValueError, m.BankAccount, "  ", 0)
    raises(TypeError, m.BankAccount, 5, 0)
    raises(ValueError, m.BankAccount, "Аня", -1)
    raises(ValueError, account.deposit, 0)
    raises(ValueError, account.withdraw, 121)


def check_25(m):
    v = m.Vector(1, 2, 3)
    assert repr(v) == "Vector(1, 2, 3)"
    assert repr(m.Vector()) == "Vector()"
    assert len(v) == 3 and list(v) == [1, 2, 3]
    assert v[1:] == [2, 3]
    assert (v + m.Vector(4, 5, 6)).coords == [5, 7, 9]
    assert v.__add__(10) is NotImplemented
    raises(TypeError, m.Vector, "x")
    raises(ValueError, m.Vector(1).__add__, m.Vector(1, 2))


def check_26(m):
    assert round(m.Circle(2).area(), 2) == 12.57
    assert m.Rectangle(2, 3).area() == 6
    assert round(m.total_area([m.Circle(2), m.Rectangle(2, 3)]), 2) == 18.57
    assert m.total_area([]) == 0.0
    raises(ValueError, m.Circle, 0)
    raises(NotImplementedError, m.Shape().area)


def check_27(m):
    t = m.Temperature(20)
    assert (t.celsius, t.fahrenheit) == (20, 68.0)
    t.celsius = 25
    assert (t.celsius, t.fahrenheit) == (25, 77.0)
    raises(ValueError, setattr, t, "celsius", -300)
    assert t.celsius == 25
    raises(TypeError, m.Temperature, "20")
    raises(AttributeError, setattr, t, "fahrenheit", 100)


def check_28(m):
    assert m.F1().compute((0.8, 0.5)) == pytest.approx(0.6153846153846154)
    assert m.F1().report((0.8, 0.5)) == "f1 = 0.615"
    assert issubclass(m.MetricError, m.AppError)
    raises(m.MetricError, m.F1().compute, (0, 0))
    raises(m.MetricError, m.F1().compute, (1, -1))
    raises(m.MetricError, m.F1().compute, (True, 1))
    raises(NotImplementedError, m.Metric().compute, [])


def check_29(m):
    @m.repeat(3)
    def double(x):
        """Умножает число на два."""
        return x * 2

    assert double(5) == [10, 10, 10]
    assert double.__name__ == "double"
    assert double.__doc__ == "Умножает число на два."

    @m.repeat(0)
    def nothing():
        return 1

    assert nothing() == []
    raises(ValueError, m.repeat, -1)
    raises(TypeError, m.repeat, True)


def check_30(m):
    item = m.PricedItem(10)
    assert item.price == 10
    assert not hasattr(item, "__dict__")
    item.price = 25
    assert item.price == 25
    assert isinstance(m.PricedItem.price, m.Positive)
    raises(ValueError, m.PricedItem, 0)
    raises(TypeError, m.PricedItem, True)
    raises(ValueError, setattr, item, "price", -1)
    assert item.price == 25


CHECKS = {
    1: check_01, 2: check_02, 3: check_03, 4: check_04, 5: check_05,
    6: check_06, 7: check_07, 8: check_08, 9: check_09, 10: check_10,
    11: check_11, 12: check_12, 13: check_13, 14: check_14, 15: check_15,
    16: check_16, 17: check_17, 18: check_18, 19: check_19, 20: check_20,
    21: check_21, 22: check_22, 23: check_23, 24: check_24, 25: check_25,
    26: check_26, 27: check_27, 28: check_28, 29: check_29, 30: check_30,
}


@pytest.mark.parametrize("item", SOLUTIONS, ids=_solution_id)
def test_solution_imports_silently(item):
    number, path = item
    module = load_solution(path)
    assert module is not None


@pytest.mark.parametrize("item", SOLUTIONS, ids=_solution_id)
def test_solution_behaviour(item):
    number, path = item
    module = load_solution(path)
    check = CHECKS[number]
    if len(inspect.signature(check).parameters) == 1:
        check(module)
    else:
        check(module, path)
