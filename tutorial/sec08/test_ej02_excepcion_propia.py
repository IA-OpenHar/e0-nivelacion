import math

import pytest

from ej02_excepcion_propia import (LecturaSensorError, filtrar_lecturas,
                                   validar_lectura)


def test_validar_lectura_en_rango():
    assert validar_lectura(2.0, 2.0, 400.0) == 2.0
    assert validar_lectura(400.0, 2.0, 400.0) == 400.0


def test_validar_lectura_fuera_de_rango():
    with pytest.raises(LecturaSensorError, match="fuera de rango"):
        validar_lectura(-3.0, 2.0, 400.0)
    # Hereda de ValueError: quien ya captura ValueError no se rompe.
    assert issubclass(LecturaSensorError, ValueError)
    with pytest.raises(ValueError, match="mínimo"):
        validar_lectura(5.0, 10.0, 1.0)


def test_validar_lectura_nan():
    with pytest.raises(LecturaSensorError):
        validar_lectura(math.nan, 2.0, 400.0)


def test_filtrar_lecturas():
    validas, descartadas = filtrar_lecturas([12.0, -3.0, 45.5, 400.1],
                                            2.0, 400.0)
    assert validas == [12.0, 45.5]
    assert descartadas == 2
    assert filtrar_lecturas([], 0.0, 1.0) == ([], 0)
    assert filtrar_lecturas([math.nan, 5.0], 2.0, 400.0) == ([5.0], 1)


def test_filtrar_lecturas_rango_invalido():
    # Solo se captura LecturaSensorError: un rango mal armado se propaga.
    with pytest.raises(ValueError, match="mínimo"):
        filtrar_lecturas([5.0], 10.0, 1.0)


if __name__ == "__main__":
    test_validar_lectura_en_rango()
    test_validar_lectura_fuera_de_rango()
    test_validar_lectura_nan()
    test_filtrar_lecturas()
    test_filtrar_lecturas_rango_invalido()
    print("Todas las pruebas pasan")
