"""Pruebas del módulo reporte (Día 20)."""
import json
import math
from pathlib import Path

import pytest

from lectura_csv import Lectura, leer_lecturas
from reporte import filtrar, formatear_json, formatear_texto, resumir

DATOS = Path(__file__).parent / "datos" / "lecturas.csv"

LECTURAS = [
    Lectura(0.0, "ultrasonido", 0.82),
    Lectura(0.5, "ldr", 512.0),
    Lectura(1.0, "ldr", 498.0),
    Lectura(2.0, "ultrasonido", 0.71),
]


def test_filtrar_sin_filtros():
    assert filtrar(LECTURAS) == LECTURAS


def test_filtrar_por_sensor():
    assert [lect.valor for lect in filtrar(LECTURAS, sensor="ldr")] == [
        512.0, 498.0]


def test_filtrar_por_ventana():
    # Última lectura en 2.0 s: con 1.0 s de ventana el corte es 1.0 s.
    assert [lect.tiempo_s for lect in filtrar(LECTURAS, ventana_s=1.0)] == [
        1.0, 2.0]


def test_filtrar_sensor_y_ventana():
    assert filtrar(LECTURAS, sensor="ldr", ventana_s=1.0) == [
        Lectura(1.0, "ldr", 498.0)]


def test_filtrar_vacio():
    assert filtrar([], ventana_s=5.0) == []


@pytest.mark.parametrize("ventana", [0, -1.5])
def test_filtrar_ventana_invalida(ventana):
    with pytest.raises(ValueError, match="ventana debe ser mayor que cero"):
        filtrar(LECTURAS, ventana_s=ventana)


def test_resumir():
    resumen = resumir(LECTURAS)
    assert list(resumen) == ["ldr", "ultrasonido"]
    assert resumen["ldr"]["conteo"] == 2
    assert resumen["ldr"]["minimo"] == 498.0
    assert resumen["ldr"]["maximo"] == 512.0
    assert math.isclose(resumen["ultrasonido"]["promedio"], 0.765)


def test_resumir_vacio():
    assert resumir([]) == {}


def test_formatear_texto():
    texto = formatear_texto(resumir(LECTURAS))
    assert texto.splitlines() == [
        "ldr: 2 lecturas · mín 498 · máx 512 · promedio 505",
        "ultrasonido: 2 lecturas · mín 0.71 · máx 0.82 · promedio 0.765",
    ]


def test_formatear_texto_vacio():
    assert formatear_texto({}) == "sin lecturas"


def test_formatear_json_vuelve_a_leerse():
    resumen = resumir(LECTURAS)
    assert json.loads(formatear_json(resumen)) == resumen


def test_reporte_del_archivo_del_proyecto():
    validas, _ = leer_lecturas(DATOS)
    resumen = resumir(validas)
    assert list(resumen) == ["ldr", "potenciometro", "ultrasonido"]
    assert resumen["ultrasonido"]["conteo"] == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
