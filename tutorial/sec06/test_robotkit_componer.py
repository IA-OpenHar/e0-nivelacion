import math

import pytest

from robotkit.transformaciones import (aplicar_matriz, componer,
                                       matriz_rotacion)

R90 = ((0, -1), (1, 0))
CIZALLA = ((1, 1), (0, 1))


def cerca(m, n):
    return all(math.isclose(a, b, abs_tol=1e-9)
               for fila_m, fila_n in zip(m, n)
               for a, b in zip(fila_m, fila_n))


def test_componer_rotacion_y_cizalla():
    # Primero rotar, después cizallar: el producto es CIZALLA · R90.
    assert componer(R90, CIZALLA) == ((1, -1), (1, 0))
    # El orden importa: primero cizallar, después rotar.
    assert componer(CIZALLA, R90) == ((0, -1), (1, 1))


def test_componer_equivale_a_aplicar_dos_veces():
    v = (1, 2)
    paso_a_paso = aplicar_matriz(CIZALLA, aplicar_matriz(R90, v))
    assert aplicar_matriz(componer(R90, CIZALLA), v) == paso_a_paso


@pytest.mark.parametrize("a, b", [(90, 90), (30, 60), (45, -45),
                                  (120, 240)])
def test_rotaciones_suman_angulos(a, b):
    assert cerca(componer(matriz_rotacion(a), matriz_rotacion(b)),
                 matriz_rotacion(a + b))
