"""Pruebas de potenciometro (Día 18)."""
import math

import pytest

from potenciometro import (lectura_a_voltaje, mapear, resolucion_mv,
                           voltaje_a_lectura)


@pytest.mark.parametrize("lectura, esperado", [
    (0, 0.0),
    (1023, 5.0),
    (512, 2.5024437927663734),
])
def test_lectura_a_voltaje(lectura, esperado):
    assert math.isclose(lectura_a_voltaje(lectura), esperado)


def test_lectura_a_voltaje_con_3v3():
    assert math.isclose(lectura_a_voltaje(1023, vref=3.3), 3.3)


@pytest.mark.parametrize("lectura", [-1, 1024, 2.5, True])
def test_lectura_invalida(lectura):
    with pytest.raises(ValueError, match="lectura fuera de rango"):
        lectura_a_voltaje(lectura)


@pytest.mark.parametrize("voltaje, esperado", [
    (0.0, 0),
    (5.0, 1023),
    (1.0, 205),
])
def test_voltaje_a_lectura(voltaje, esperado):
    assert voltaje_a_lectura(voltaje) == esperado


@pytest.mark.parametrize("voltaje", [-0.1, 5.1])
def test_voltaje_invalido(voltaje):
    with pytest.raises(ValueError, match="voltaje fuera de rango"):
        voltaje_a_lectura(voltaje)


# El último caso tiene rango de salida invertido: ahí // y C difieren.
@pytest.mark.parametrize("args, esperado", [
    ((512, 0, 1023, 0, 100), 50),
    ((1023, 0, 1023, 0, 255), 255),
    ((0, 0, 1023, 0, 255), 0),
    ((300, 0, 1023, 100, 0), 71),
])
def test_mapear(args, esperado):
    assert mapear(*args) == esperado


def test_mapear_rango_vacio():
    with pytest.raises(ValueError, match="rango de entrada vacío"):
        mapear(5, 10, 10, 0, 100)


def test_resolucion_mv():
    assert math.isclose(resolucion_mv(), 4.887585532746823)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
