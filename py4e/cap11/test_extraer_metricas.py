"""Pruebas de ej02_extraer_metricas (Día 19)."""
import math

import pytest

from ej02_extraer_metricas import costo_por_exito, extraer_metricas

INFORME = ("Terminal-Bench 4.1: 67.3% at $4.40 per task, "
           "vs. 65.8% at $49.98 per task.")


def test_extraer_dos_metricas():
    assert extraer_metricas(INFORME) == [(67.3, 4.40), (65.8, 49.98)]


def test_extraer_enteros():
    assert extraer_metricas("90% at $2 per task") == [(90.0, 2.0)]


def test_extraer_nada():
    assert extraer_metricas("67.3 percent, $4.40 each") == []


@pytest.mark.parametrize("porcentaje, costo, esperado", [
    (67.3, 4.40, 6.537890044576523),
    (65.8, 49.98, 75.95744680851062),
    (100, 3.0, 3.0),
])
def test_costo_por_exito(porcentaje, costo, esperado):
    assert math.isclose(costo_por_exito(porcentaje, costo), esperado)


@pytest.mark.parametrize("porcentaje", [0, -5, 100.1])
def test_porcentaje_fuera_de_rango(porcentaje):
    with pytest.raises(ValueError, match="porcentaje fuera de rango"):
        costo_por_exito(porcentaje, 1.0)


def test_costo_negativo():
    with pytest.raises(ValueError, match="costo negativo"):
        costo_por_exito(50, -1.0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
