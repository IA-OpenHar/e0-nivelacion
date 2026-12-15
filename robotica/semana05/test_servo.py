"""Pruebas de servo (Día 20)."""
import math

import pytest

from servo import (angulo_a_pulso_us, ciclo_trabajo_servo, lectura_a_angulo,
                   pulso_a_angulo)


@pytest.mark.parametrize("angulo, esperado", [
    (0, 544),
    (90, 1472),
    (180, 2400),
    (45, 1008),
])
def test_angulo_a_pulso(angulo, esperado):
    assert angulo_a_pulso_us(angulo) == esperado


@pytest.mark.parametrize("angulo, esperado", [(-10, 544), (200, 2400)])
def test_angulo_se_recorta(angulo, esperado):
    assert angulo_a_pulso_us(angulo) == esperado


def test_rango_de_servo_1000_2000():
    assert angulo_a_pulso_us(90, 1000, 2000) == 1500


def test_min_mayor_que_max():
    with pytest.raises(ValueError, match="min_us debe ser menor que max_us"):
        angulo_a_pulso_us(90, 2000, 1000)


@pytest.mark.parametrize("pulso, esperado", [(544, 0.0), (2400, 180.0),
                                             (1472, 90.0)])
def test_pulso_a_angulo(pulso, esperado):
    assert math.isclose(pulso_a_angulo(pulso), esperado)


@pytest.mark.parametrize("pulso", [500, 2500])
def test_pulso_fuera_de_rango(pulso):
    with pytest.raises(ValueError, match="pulso fuera de rango"):
        pulso_a_angulo(pulso)


def test_ciclo_trabajo_servo():
    assert math.isclose(ciclo_trabajo_servo(1500), 7.5)


@pytest.mark.parametrize("lectura, esperado", [(0, 0), (1023, 180),
                                               (512, 90), (675, 118)])
def test_lectura_a_angulo(lectura, esperado):
    assert lectura_a_angulo(lectura) == esperado


@pytest.mark.parametrize("lectura", [-1, 1024, 2.5, True])
def test_lectura_invalida(lectura):
    with pytest.raises(ValueError, match="lectura fuera de rango"):
        lectura_a_angulo(lectura)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
