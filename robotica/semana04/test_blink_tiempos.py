"""Pruebas de blink_tiempos (Día 16)."""
import math

import pytest

from blink_tiempos import (ciclo_trabajo, corriente_promedio_ma,
                           frecuencia_hz, periodo_ms)


@pytest.mark.parametrize("t_on, t_off, periodo, frecuencia, ciclo", [
    (1000, 1000, 2000, 0.5, 0.5),
    (200, 800, 1000, 1.0, 0.2),
    (100, 0, 100, 10.0, 1.0),
    (0, 500, 500, 2.0, 0.0),
])
def test_tiempos(t_on, t_off, periodo, frecuencia, ciclo):
    assert math.isclose(periodo_ms(t_on, t_off), periodo)
    assert math.isclose(frecuencia_hz(t_on, t_off), frecuencia)
    assert math.isclose(ciclo_trabajo(t_on, t_off), ciclo)


@pytest.mark.parametrize("t_on, t_off, mensaje", [
    (-1, 100, "negativos"),
    (100, -5, "negativos"),
    (0, 0, "cero"),
])
def test_tiempos_invalidos(t_on, t_off, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        periodo_ms(t_on, t_off)


def test_corriente_promedio():
    assert math.isclose(corriente_promedio_ma(13.8, 1000, 1000), 6.9)
    assert math.isclose(corriente_promedio_ma(13.8, 200, 800), 2.76)
    with pytest.raises(ValueError, match="negativa"):
        corriente_promedio_ma(-1, 100, 100)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
