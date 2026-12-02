import math

import pytest

from ej01_capturar_errores import (convertir_entero, pedir_entero,
                                   promedio_seguro, separar_validos)


def test_convertir_entero():
    assert convertir_entero(" 42 ") == 42
    assert convertir_entero("-7") == -7
    with pytest.raises(ValueError, match="No es un entero"):
        convertir_entero("4.5")
    with pytest.raises(ValueError, match="No es un entero"):
        convertir_entero("")


def test_promedio_seguro():
    assert math.isclose(promedio_seguro([2.0, 4.0, 9.0]), 5.0)
    with pytest.raises(ValueError, match="vacía"):
        promedio_seguro([])


def test_separar_validos():
    validos, malas = separar_validos(["3.5", "abc", "-2", "", "1e3"])
    assert validos == [3.5, -2.0, 1000.0]
    assert malas == ["abc", ""]
    assert separar_validos([]) == ([], [])


def test_pedir_entero():
    respuestas = iter(["hola", "", "7"])
    assert pedir_entero(lambda _: next(respuestas)) == 7
    siempre_mal = iter(["x", "y", "z"])
    with pytest.raises(ValueError, match="agotaron"):
        pedir_entero(lambda _: next(siempre_mal))
    with pytest.raises(ValueError):
        pedir_entero(lambda _: "5", intentos=0)


if __name__ == "__main__":
    test_convertir_entero()
    test_promedio_seguro()
    test_separar_validos()
    test_pedir_entero()
    print("Todas las pruebas pasan")
