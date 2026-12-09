"""Pruebas de RobotMovil (Día 16)."""
import math

import pytest

from ej01_robot_movil import RobotMovil


def test_estado_inicial():
    robot = RobotMovil("  R1  ")
    assert robot.nombre == "R1"
    assert robot.posicion() == (0.0, 0.0)
    assert math.isclose(robot.bateria, 100.0)
    assert robot.distancia_total() == 0


@pytest.mark.parametrize("nombre, bateria, mensaje", [
    ("", 50, "nombre vacío"),
    ("   ", 50, "nombre vacío"),
    ("R1", -1, "batería fuera de rango"),
    ("R1", 101, "batería fuera de rango"),
])
def test_datos_invalidos(nombre, bateria, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        RobotMovil(nombre, bateria=bateria)


def test_mover_triangulo_3_4_5():
    robot = RobotMovil("R1")
    assert math.isclose(robot.mover(3, 4), 5.0)
    assert robot.posicion() == (3, 4)
    assert math.isclose(robot.bateria, 95.0)


def test_dos_movimientos_y_distancia_total():
    robot = RobotMovil("R2", x=1, y=1)
    robot.mover(0, 2)
    robot.mover(-1, 0)
    assert robot.posicion() == (0, 3)
    assert math.isclose(robot.distancia_total(), 3.0)
    assert math.isclose(robot.bateria, 97.0)


def test_bateria_insuficiente_no_mueve():
    robot = RobotMovil("R3", bateria=4)
    with pytest.raises(ValueError, match="batería insuficiente"):
        robot.mover(3, 4)
    assert robot.posicion() == (0, 0)
    assert math.isclose(robot.bateria, 4)
    assert robot.recorrido == []


def test_dos_robots_no_comparten_estado():
    a = RobotMovil("A")
    b = RobotMovil("B")
    a.mover(1, 0)
    assert b.posicion() == (0, 0)
    assert b.recorrido == []


def test_str():
    robot = RobotMovil("R1")
    robot.mover(3, 4)
    assert str(robot) == "R1 en (3.0, 4.0) con 95.0 % de batería"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
