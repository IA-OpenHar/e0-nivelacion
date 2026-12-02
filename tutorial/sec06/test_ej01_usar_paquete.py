import math

import pytest

from ej01_usar_paquete import punto_en_mundo, velocidad_lineal_rueda


def test_punto_en_mundo():
    x, y = punto_en_mundo((2.0, 0.0), 90)
    assert math.isclose(x, 0.0, abs_tol=1e-9)
    assert math.isclose(y, 2.0)


def test_velocidad_lineal_rueda():
    assert math.isclose(velocidad_lineal_rueda(120, 0.05), 0.2 * math.pi)
    with pytest.raises(ValueError, match="radio"):
        velocidad_lineal_rueda(120, 0)


if __name__ == "__main__":
    test_punto_en_mundo()
    test_velocidad_lineal_rueda()
    print("Todas las pruebas pasan")
