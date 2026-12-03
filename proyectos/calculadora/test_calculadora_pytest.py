"""B3 · Las pruebas de la calculadora, ahora visibles para pytest."""

import math
import pytest

from calculadora import calcular, formatear, interpretar


@pytest.mark.parametrize("a, op, b, esperado", [
    (3, "+", 4, 7),
    (10, "-", 2.5, 7.5),
    (6, "*", 7, 42),
    (7, "/", 2, 3.5),
    (2, "**", 10, 1024),
    (0.1, "+", 0.2, 0.3),
])
def test_calcular(a, op, b, esperado):
    assert math.isclose(calcular(a, op, b), esperado)


@pytest.mark.parametrize("a, op, b, error", [
    (7, "/", 0, ZeroDivisionError),
    (2, "^", 3, ValueError),
    (-8, "**", 1 / 3, ValueError),
    (10.0, "**", 400.0, OverflowError),
])
def test_calcular_errores(a, op, b, error):
    with pytest.raises(error):
        calcular(a, op, b)


@pytest.mark.parametrize("texto, esperado", [
    ("3 + 4", (3.0, "+", 4.0)),
    (" 2.5 - 1 ", (2.5, "-", 1.0)),
    ("3+4", (3.0, "+", 4.0)),
    ("-2.5*4", (-2.5, "*", 4.0)),
])
def test_interpretar(texto, esperado):
    assert interpretar(texto) == esperado


@pytest.mark.parametrize("texto", [
    "nan + 5",
    "inf * 2",
    "tres + 4",
])
def test_interpretar_errores(texto):
    with pytest.raises(ValueError):
        interpretar(texto)


@pytest.mark.parametrize("valor, esperado", [
    (7.0, "7"),
    (3.5, "3.5"),
    (-2.0, "-2"),
])
def test_formatear(valor, esperado):
    assert formatear(valor) == esperado
