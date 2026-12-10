"""Pruebas de la flota (Día 17)."""
import pytest

from ej02_flota import Robot, robot_menos_ocupado


def test_total_creados_es_de_la_clase():
    # Se mide la diferencia: otras pruebas también crean robots.
    antes = Robot.total_creados
    a = Robot("A")
    Robot("B")
    assert Robot.total_creados == antes + 2
    assert a.total_creados == Robot.total_creados


def test_tareas_son_de_cada_robot():
    a = Robot("A")
    b = Robot("B")
    assert a.asignar(" limpiar ") == 1
    assert a.asignar("cargar") == 2
    assert a.tareas == ["limpiar", "cargar"]
    assert b.tareas == []


def test_tarea_vacia():
    with pytest.raises(ValueError, match="tarea vacía"):
        Robot("A").asignar("   ")


def test_repr():
    a = Robot("R1")
    a.asignar("x")
    a.asignar("y")
    assert repr(a) == "Robot('R1', 2 tareas)"


def test_robot_menos_ocupado():
    a, b, c = Robot("A"), Robot("B"), Robot("C")
    a.asignar("1")
    b.asignar("1")
    b.asignar("2")
    assert robot_menos_ocupado([a, b, c]) is c
    assert robot_menos_ocupado([a, b]) is a
    with pytest.raises(ValueError, match="flota vacía"):
        robot_menos_ocupado([])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
