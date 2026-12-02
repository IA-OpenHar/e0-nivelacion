import math

import pytest

import robotkit
from robotkit import transformaciones as tr
from robotkit import unidades


def cerca(p, q):
    return all(math.isclose(a, b, abs_tol=1e-9) for a, b in zip(p, q))


def test_paquete_y_unidades():
    assert robotkit.VERSION == "0.1.0"
    assert math.isclose(unidades.kmh_a_ms(36), 10.0)
    assert math.isclose(unidades.rpm_a_rad_s(60), 2 * math.pi)
    assert math.isclose(unidades.mm_a_m(250), 0.25)


def test_columnas_y_aplicar():
    m = ((1, -1), (1, 1))
    assert tr.columnas(m) == ((1, 1), (-1, 1))
    assert tr.aplicar_matriz(m, (3, 2)) == (1, 5)
    assert tr.aplicar_matriz(((2, 0), (0, 3)), (4, -1)) == (8, -3)


def test_rotacion():
    assert cerca(tr.aplicar_matriz(tr.matriz_rotacion(90), (2, 1)), (-1, 2))
    assert cerca(tr.aplicar_matriz(tr.matriz_rotacion(0), (5, 7)), (5, 7))
    assert cerca(tr.aplicar_matriz(tr.matriz_rotacion(180), (1, 0)), (-1, 0))


def test_errores():
    with pytest.raises(ValueError, match="2x2"):
        tr.aplicar_matriz(((1, 2, 3), (4, 5, 6)), (1, 1))
    with pytest.raises(ValueError, match="2 componentes"):
        tr.aplicar_matriz(((1, 0), (0, 1)), (1, 2, 3))


if __name__ == "__main__":
    test_paquete_y_unidades()
    test_columnas_y_aplicar()
    test_rotacion()
    test_errores()
    print("Todas las pruebas pasan")
