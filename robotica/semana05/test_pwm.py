"""Pruebas de pwm (Día 19)."""
import math

import pytest

from pwm import (ciclo_a_valor, es_pin_pwm, lectura_a_pwm, valor_a_ciclo,
                 voltaje_promedio)


@pytest.mark.parametrize("ciclo, esperado", [(0, 0), (100, 255),
                                             (50, 128), (25, 64)])
def test_ciclo_a_valor(ciclo, esperado):
    assert ciclo_a_valor(ciclo) == esperado


@pytest.mark.parametrize("ciclo", [-1, 100.5])
def test_ciclo_fuera_de_rango(ciclo):
    with pytest.raises(ValueError, match="ciclo fuera de rango"):
        ciclo_a_valor(ciclo)


def test_valor_a_ciclo():
    assert math.isclose(valor_a_ciclo(64), 25.098039215686274)


@pytest.mark.parametrize("valor", [-1, 256, 12.5, True])
def test_valor_invalido(valor):
    with pytest.raises(ValueError, match="valor fuera de rango"):
        voltaje_promedio(valor)


@pytest.mark.parametrize("valor, vcc, esperado", [
    (255, 5.0, 5.0),
    (128, 5.0, 2.5098039215686274),
    (255, 3.3, 3.3),
])
def test_voltaje_promedio(valor, vcc, esperado):
    assert math.isclose(voltaje_promedio(valor, vcc), esperado)


@pytest.mark.parametrize("lectura, esperado", [(0, 0), (1023, 255),
                                               (512, 127), (675, 168)])
def test_lectura_a_pwm(lectura, esperado):
    assert lectura_a_pwm(lectura) == esperado


@pytest.mark.parametrize("lectura", [-1, 1024, 3.5])
def test_lectura_invalida(lectura):
    with pytest.raises(ValueError, match="lectura fuera de rango"):
        lectura_a_pwm(lectura)


@pytest.mark.parametrize("pin, esperado", [(9, True), (3, True),
                                           (8, False), (13, False)])
def test_es_pin_pwm(pin, esperado):
    assert es_pin_pwm(pin) is esperado


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
