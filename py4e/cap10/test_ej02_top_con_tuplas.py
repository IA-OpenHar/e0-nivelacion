"""Pruebas de ej02_top_con_tuplas.

Ejecutar: python test_ej02_top_con_tuplas.py
"""
from ej02_top_con_tuplas import invertir_pares, top_k, top_k_probabilidades

CONTEO = {"robot": 5, "el": 9, "dato": 2, "y": 5}


def test_invertir_pares() -> None:
    assert invertir_pares(CONTEO) == [(5, "robot"), (9, "el"), (2, "dato"),
                                      (5, "y")]
    assert invertir_pares({}) == []


def test_top_k() -> None:
    # Empate en 5: con reverse=True, "y" va antes que "robot".
    assert top_k(CONTEO, 3) == [("el", 9), ("y", 5), ("robot", 5)]
    assert len(top_k(CONTEO, 10)) == 4
    try:
        top_k(CONTEO, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Debió lanzar ValueError")


def test_top_k_probabilidades() -> None:
    probs = {"gato": 0.42, "perro": 0.31, "auto": 0.15, "casa": 0.12}
    assert top_k_probabilidades(probs, 2) == [("gato", 0.42),
                                              ("perro", 0.31)]
    for malo in ({"x": 1.2}, {"x": -0.1}):
        try:
            top_k_probabilidades(malo, 1)
        except ValueError:
            continue
        raise AssertionError("Debió lanzar ValueError")


if __name__ == "__main__":
    test_invertir_pares()
    test_top_k()
    test_top_k_probabilidades()
    print("OK: 3 pruebas de ej02_top_con_tuplas")
