"""Pruebas de la CLI conectada a lectura_csv y reporte (Día 21)."""
import json
from pathlib import Path

import pytest

from lecturas import ejecutar_resumen, ejecutar_validar, main

DATOS = Path(__file__).parent / "datos" / "lecturas.csv"


@pytest.fixture
def csv_limpio(tmp_path):
    ruta = tmp_path / "limpio.csv"
    ruta.write_text(
        "tiempo_s,sensor,valor\n0.5,ldr,512\n1.0,ldr,498\n",
        encoding="utf-8",
    )
    return ruta


def test_validar_datos_del_proyecto():
    codigo, texto = ejecutar_validar(DATOS)
    assert codigo == 1
    assert texto.splitlines() == [
        "Filas válidas: 6 · con error: 4",
        "fila 5: valor no es un número",
        "fila 7: sensor vacío",
        "fila 8: tiempo_s negativo",
        "fila 10: sensor inválido: LDR",
    ]


def test_validar_archivo_limpio(csv_limpio):
    assert ejecutar_validar(csv_limpio) == (
        0, "Filas válidas: 2 · con error: 0")


def test_validar_archivo_vacio(tmp_path):
    ruta = tmp_path / "vacio.csv"
    ruta.write_text("", encoding="utf-8")
    assert ejecutar_validar(ruta) == (1, "error: archivo vacío")


def test_validar_encabezado_invalido(tmp_path):
    ruta = tmp_path / "malo.csv"
    ruta.write_text("t,sensor,valor\n0.5,ldr,512\n", encoding="utf-8")
    assert ejecutar_validar(ruta) == (1, "error: encabezado inválido")


def test_resumen_texto_todos():
    codigo, texto = ejecutar_resumen(DATOS, None, "texto", 60.0)
    assert codigo == 0
    assert texto.splitlines() == [
        "ldr: 2 lecturas · mín 498 · máx 512 · promedio 505",
        "potenciometro: 1 lecturas · mín 675 · máx 675 · promedio 675",
        "ultrasonido: 3 lecturas · mín 0.71 · máx 0.82 · "
        "promedio 0.773333",
    ]


def test_resumen_un_sensor():
    assert ejecutar_resumen(DATOS, "ldr", "texto", 60.0) == (
        0, "ldr: 2 lecturas · mín 498 · máx 512 · promedio 505")


def test_resumen_ventana_corta():
    codigo, texto = ejecutar_resumen(DATOS, None, "texto", 1.0)
    assert codigo == 0
    assert texto.splitlines() == [
        "potenciometro: 1 lecturas · mín 675 · máx 675 · promedio 675",
        "ultrasonido: 1 lecturas · mín 0.71 · máx 0.71 · promedio 0.71",
    ]


def test_resumen_json():
    codigo, texto = ejecutar_resumen(DATOS, "ultrasonido", "json", 60.0)
    assert codigo == 0
    datos = json.loads(texto)
    assert list(datos) == ["ultrasonido"]
    assert datos["ultrasonido"]["conteo"] == 3


def test_resumen_sensor_sin_lecturas():
    assert ejecutar_resumen(DATOS, "imu", "texto", 60.0) == (
        0, "sin lecturas")


def test_resumen_encabezado_invalido(tmp_path):
    ruta = tmp_path / "malo.csv"
    ruta.write_text("tiempo,sensor,valor\n", encoding="utf-8")
    assert ejecutar_resumen(ruta, None, "texto", 60.0) == (
        1, "error: encabezado inválido")


def test_main_validar_datos_del_proyecto(capsys):
    assert main(["validar", str(DATOS)]) == 1
    salida = capsys.readouterr()
    assert salida.out.startswith("Filas válidas: 6 · con error: 4")
    assert salida.err == ""


def test_main_resumen_json_a_stdout(capsys):
    assert main(["resumen", str(DATOS), "--formato", "json"]) == 0
    datos = json.loads(capsys.readouterr().out)
    assert list(datos) == ["ldr", "potenciometro", "ultrasonido"]


def test_main_error_va_a_stderr(tmp_path, capsys):
    ruta = tmp_path / "vacio.csv"
    ruta.write_text("", encoding="utf-8")
    assert main(["resumen", str(ruta)]) == 1
    salida = capsys.readouterr()
    assert salida.out == ""
    assert salida.err.strip() == "error: archivo vacío"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
