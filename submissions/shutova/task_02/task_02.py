import math


def complex_roots(z: complex, n: int) -> list[complex]:
    if type(n) is not int:
        raise TypeError
    if n <= 0:
        raise ValueError

    r = math.hypot(z.real, z.imag)  # модуль длинны выктора
    phi = math.atan2(z.imag, z.real)  # угол
    modulus = r ** (1 / n)

    roots = []
    for k in range(n):
        angle = (phi + 2 * math.pi * k) / n  # угол каждого корня
        roots.append(complex(modulus * math.cos(angle), modulus * math.sin(angle)))
    return roots
