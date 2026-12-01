import math

import pytest

from ohm_potencia import (corriente_ohm, energia_wh, potencia,
                          potencia_en_resistencia, resistencia_ohm,
                          resistencia_para_led, voltaje_ohm)


def test_ley_de_ohm():
    assert math.isclose(corriente_ohm(9, 450), 0.02)
    assert math.isclose(voltaje_ohm(0.02, 450), 9.0)
    assert math.isclose(resistencia_ohm(9, 0.02), 450.0)
    # Las tres formas son la misma ley: ida y vuelta da el valor inicial.
    assert math.isclose(voltaje_ohm(corriente_ohm(12, 8), 8), 12.0)


def test_potencia():
    assert math.isclose(potencia(12, 2), 24.0)
    assert math.isclose(potencia_en_resistencia(0.02, 450), 0.18)
    assert math.isclose(potencia(9, corriente_ohm(9, 450)),
                        potencia_en_resistencia(0.02, 450))
    assert math.isclose(energia_wh(24, 0.5), 12.0)


def test_resistencia_para_led():
    assert math.isclose(resistencia_para_led(5, 2.0, 0.02), 150.0)
    assert math.isclose(resistencia_para_led(3.3, 2.0, 0.01), 130.0)


def test_errores():
    for llamada in (lambda: corriente_ohm(5, 0),
                    lambda: voltaje_ohm(1, -10),
                    lambda: resistencia_ohm(5, 0),
                    lambda: potencia_en_resistencia(1, 0),
                    lambda: resistencia_para_led(2.0, 2.0, 0.02),
                    lambda: resistencia_para_led(5, 2.0, 0),
                    lambda: energia_wh(10, -1)):
        with pytest.raises(ValueError):
            llamada()


if __name__ == "__main__":
    test_ley_de_ohm()
    test_potencia()
    test_resistencia_para_led()
    test_errores()
    print("Todas las pruebas pasan")
