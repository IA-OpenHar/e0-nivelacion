"""Pruebas de medicion_led (Día 15)."""
import math

import pytest

from medicion_led import (
    comprobar_kirchhoff,
    corriente_serie,
    error_porcentual,
)


@pytest.mark.parametrize("v_fuente, v_led, r, esperado", [
    (9, 2.0, 390, 0.017949),
    (5, 2.0, 220, 0.013636),
    (9, 1.8, 390, 0.018462),
])
def test_corriente_serie(v_fuente, v_led, r, esperado):
    assert math.isclose(corriente_serie(v_fuente, v_led, r), esperado,
                        rel_tol=1e-4)


@pytest.mark.parametrize("v_fuente, v_led, r, mensaje", [
    (9, 2.0, 0, "resistencia"),
    (-9, 2.0, 390, "v_fuente"),
    (2.0, 2.0, 390, "no enciende"),
])
def test_corriente_serie_invalida(v_fuente, v_led, r, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        corriente_serie(v_fuente, v_led, r)


def test_kirchhoff():
    assert comprobar_kirchhoff(9, [7.0, 2.0])
    assert comprobar_kirchhoff(9, [7.02, 1.95])
    assert not comprobar_kirchhoff(9, [7.0, 1.5])
    assert comprobar_kirchhoff(9, [7.0, 1.5], tolerancia=0.6)
    with pytest.raises(ValueError, match="vacía"):
        comprobar_kirchhoff(9, [])
    with pytest.raises(ValueError, match="negativa"):
        comprobar_kirchhoff(9, [7.0, 2.0], tolerancia=-0.1)
    with pytest.raises(ValueError, match="v_fuente"):
        comprobar_kirchhoff(0, [7.0, 2.0])


def test_error_porcentual():
    assert math.isclose(error_porcentual(18.2, 17.9), 1.67598, rel_tol=1e-4)
    assert math.isclose(error_porcentual(17.9, 17.9), 0.0)
    assert math.isclose(error_porcentual(-1.0, -2.0), 50.0)
    with pytest.raises(ValueError, match="cero"):
        error_porcentual(1.0, 0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
