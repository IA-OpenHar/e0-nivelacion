"""Pruebas de ej01_horas_del_dia.

Ejecutar: python test_ej01_horas_del_dia.py
"""
from ej01_horas_del_dia import horas, ordenar_por_clave

LINEAS = [
    "From ana@robot.pe Sat Jan  5 09:14:16 2008\n",
    "From: ana@robot.pe\n",
    "From luis@lab.edu Fri Jan  4 18:10:48 2008\n",
    "From eva@lab.edu Fri Jan  4 09:46:24 2008\n",
    "From corto@lab.edu\n",
    "Subject: 10:00:00 no es una hora de From\n",
]


def test_horas() -> None:
    # "From:" y la línea con pocos campos no cuentan.
    assert horas(LINEAS) == {"09": 2, "18": 1}
    assert horas([]) == {}


def test_ordenar_por_clave() -> None:
    conteo = {"18": 1, "09": 2, "04": 3}
    assert ordenar_por_clave(conteo) == [("04", 3), ("09", 2), ("18", 1)]
    # Cada elemento es una tupla, no una lista.
    assert all(isinstance(par, tuple) for par in ordenar_por_clave(conteo))
    assert ordenar_por_clave({}) == []


if __name__ == "__main__":
    test_horas()
    test_ordenar_por_clave()
    print("OK: 2 pruebas de ej01_horas_del_dia")
