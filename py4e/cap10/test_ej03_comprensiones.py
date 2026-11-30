"""Pruebas de ej03_comprensiones.

Ejecutar: python test_ej03_comprensiones.py
"""
from ej03_comprensiones import (cuadrados_pares, filtrar_frecuentes,
                                longitudes, pares_ordenados)


def test_listas() -> None:
    assert cuadrados_pares([1, 2, 3, 4, 5, 6]) == [4, 16, 36]
    assert cuadrados_pares([-2, 7]) == [4]
    assert cuadrados_pares([]) == []


def test_diccionarios() -> None:
    assert longitudes(["robot", "IA", "robot"]) == {"robot": 5, "IA": 2}
    conteo = {"el": 9, "robot": 5, "dato": 2}
    assert filtrar_frecuentes(conteo, 5) == {"el": 9, "robot": 5}
    assert filtrar_frecuentes(conteo, 10) == {}
    # La función no debe modificar el diccionario original.
    assert conteo == {"el": 9, "robot": 5, "dato": 2}


def test_pares_ordenados() -> None:
    assert pares_ordenados(3) == [(0, 1), (0, 2), (1, 2)]
    assert len(pares_ordenados(10)) == 45
    assert pares_ordenados(0) == []
    try:
        pares_ordenados(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("Debió lanzar ValueError")


if __name__ == "__main__":
    test_listas()
    test_diccionarios()
    test_pares_ordenados()
    print("OK: 3 pruebas de ej03_comprensiones")
