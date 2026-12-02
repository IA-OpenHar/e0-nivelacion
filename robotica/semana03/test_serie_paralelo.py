import math

import pytest

from serie_paralelo import (
    corrientes_paralelo,
    divisor_voltaje,
    resistencia_paralelo,
    resistencia_serie,
)


def test_serie():
    assert math.isclose(resistencia_serie([100, 220, 330]), 650)
    assert math.isclose(resistencia_serie([47]), 47)


def test_paralelo():
    assert math.isclose(resistencia_paralelo([100, 100]), 50)
    assert math.isclose(resistencia_paralelo([100, 220]), 68.75)
    assert math.isclose(resistencia_paralelo([330, 330, 330]), 110)
    # En paralelo el total siempre es menor que la menor de las ramas.
    assert resistencia_paralelo([10, 1000]) < 10


def test_divisor_y_corrientes():
    assert math.isclose(divisor_voltaje(5, 1e4, 1e4), 2.5)
    assert math.isclose(divisor_voltaje(5, 1000, 2000), 10 / 3)
    corrientes = corrientes_paralelo(12, [6, 12])
    assert all(math.isclose(a, b) for a, b in zip(corrientes, [2.0, 1.0]))
    assert math.isclose(sum(corrientes), 12 / resistencia_paralelo([6, 12]))


def test_errores():
    for llamada in (
        lambda: resistencia_serie([]),
        lambda: resistencia_paralelo([100, 0]),
        lambda: divisor_voltaje(5, -2, 100),
        lambda: corrientes_paralelo(5, []),
    ):
        with pytest.raises(ValueError):
            llamada()


if __name__ == "__main__":
    test_serie()
    test_paralelo()
    test_divisor_y_corrientes()
    test_errores()
    print("Todas las pruebas pasan")
