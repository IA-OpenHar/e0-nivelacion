"""Pruebas del sensor ultrasónico HC-SR04 (Día 21)."""
import math

import pytest

from ultrasonico import (
    DISTANCIA_MAX_CM,
    DISTANCIA_MIN_CM,
    VELOCIDAD_SONIDO_CM_US,
    distancia_a_duracion_us,
    distancia_filtrada,
    duracion_a_distancia_cm,
    en_rango,
    mediana,
    velocidad_sonido_cm_us,
)


def test_constantes():
    assert math.isclose(VELOCIDAD_SONIDO_CM_US, 0.0343)
    assert DISTANCIA_MIN_CM == 2.0
    assert DISTANCIA_MAX_CM == 400.0


def test_velocidad_a_20_grados():
    assert math.isclose(velocidad_sonido_cm_us(20), 0.034342)


def test_velocidad_a_0_grados():
    assert math.isclose(velocidad_sonido_cm_us(0), 0.03313)


def test_velocidad_bajo_cero_absoluto():
    with pytest.raises(ValueError, match="cero absoluto"):
        velocidad_sonido_cm_us(-300)


def test_duracion_1000_us():
    assert math.isclose(duracion_a_distancia_cm(1000), 17.15)


def test_regla_de_58_us_por_cm():
    assert math.isclose(duracion_a_distancia_cm(58), 1.0, abs_tol=0.01)


def test_duracion_cero_da_cero():
    assert duracion_a_distancia_cm(0) == 0


def test_duracion_con_otra_velocidad():
    distancia = duracion_a_distancia_cm(1000, velocidad_sonido_cm_us(0))
    assert math.isclose(distancia, 16.565)


def test_duracion_negativa():
    with pytest.raises(ValueError, match="duración negativa"):
        duracion_a_distancia_cm(-1)


def test_velocidad_invalida():
    with pytest.raises(ValueError, match="velocidad debe ser mayor"):
        duracion_a_distancia_cm(100, 0)


def test_distancia_a_duracion():
    assert math.isclose(distancia_a_duracion_us(100), 5830.9038, rel_tol=1e-6)


def test_ida_y_vuelta():
    duracion = distancia_a_duracion_us(37.5)
    assert math.isclose(duracion_a_distancia_cm(duracion), 37.5)


def test_distancia_negativa():
    with pytest.raises(ValueError, match="distancia negativa"):
        distancia_a_duracion_us(-5)


@pytest.mark.parametrize("distancia, esperado", [
    (1.99, False), (2.0, True), (150, True), (400.0, True), (400.1, False),
])
def test_en_rango(distancia, esperado):
    assert en_rango(distancia) is esperado


def test_mediana_impar():
    assert mediana([30.0, 10.0, 20.0]) == 20.0


def test_mediana_par():
    assert math.isclose(mediana([4.0, 1.0, 3.0, 2.0]), 2.5)


def test_mediana_no_modifica_la_lista():
    valores = [3.0, 1.0, 2.0]
    mediana(valores)
    assert valores == [3.0, 1.0, 2.0]


def test_mediana_vacia():
    with pytest.raises(ValueError, match="sin lecturas"):
        mediana([])


def test_filtrada_ignora_eco_falso():
    duraciones = [1000, 1010, 23000, 990, 1005]
    assert math.isclose(distancia_filtrada(duraciones), 17.23575)


def test_filtrada_descarta_ceros_y_fuera_de_rango():
    duraciones = [0, 50, 2000, 0, 30000]
    assert math.isclose(distancia_filtrada(duraciones), 34.3)


def test_filtrada_sin_validas():
    assert distancia_filtrada([0, 0, 50]) is None
    assert distancia_filtrada([]) is None


def test_filtrada_duracion_negativa():
    with pytest.raises(ValueError, match="duración negativa"):
        distancia_filtrada([1000, -5])


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
