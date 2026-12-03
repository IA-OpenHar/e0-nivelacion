import math
import pytest

from ohm_potencia import (
    corriente_ohm,
    potencia_en_resistencia,
    resistencia_para_led,
)


@pytest.mark.parametrize("voltaje, resistencia, esperado", [
    (9, 450, 0.02),
    (12, 8, 1.5),
    (5, 1000, 0.005),
    (3.3, 330, 0.01),
])
def test_corriente_ohm(voltaje, resistencia, esperado):
    assert math.isclose(corriente_ohm(voltaje, resistencia), esperado)


@pytest.mark.parametrize("v_fuente, v_led, i_led, esperado", [
    (5, 2.0, 0.02, 150),
    (9, 2.0, 0.02, 350),
    (3.3, 2.0, 0.01, 130),
])
def test_resistencia_para_led(v_fuente, v_led, i_led, esperado):
    assert math.isclose(
        resistencia_para_led(v_fuente, v_led, i_led), esperado
    )


@pytest.mark.parametrize("corriente, resistencia", [
    (1, 0),
    (1, -10),
])
def test_potencia_resistencia_invalida(corriente, resistencia):
    with pytest.raises(ValueError):
        potencia_en_resistencia(corriente, resistencia)
