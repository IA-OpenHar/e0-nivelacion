"""Pruebas del módulo lectura_csv (Día 19)."""
from pathlib import Path

import pytest

from lectura_csv import Lectura, leer_lecturas, parsear_fila

DATOS = Path(__file__).parent / "datos" / "lecturas.csv"


def fila(tiempo="0.5", sensor="ldr", valor="512"):
    return {"tiempo_s": tiempo, "sensor": sensor, "valor": valor}


def test_parsear_fila_valida():
    assert parsear_fila(fila(), 2) == Lectura(0.5, "ldr", 512.0)


def test_parsear_fila_quita_espacios_del_sensor():
    assert parsear_fila(fila(sensor="  ldr "), 2).sensor == "ldr"


@pytest.mark.parametrize("cambios, mensaje", [
    ({"tiempo": "abc"}, "fila 7: tiempo_s no es un número"),
    ({"tiempo": "nan"}, "fila 7: tiempo_s no es un número"),
    ({"tiempo": "-1"}, "fila 7: tiempo_s negativo"),
    ({"sensor": "   "}, "fila 7: sensor vacío"),
    ({"sensor": "LDR"}, "fila 7: sensor inválido: LDR"),
    ({"sensor": "sensor 2"}, "fila 7: sensor inválido: sensor 2"),
    ({"valor": "inf"}, "fila 7: valor no es un número"),
])
def test_parsear_fila_errores(cambios, mensaje):
    with pytest.raises(ValueError) as error:
        parsear_fila(fila(**cambios), 7)
    assert str(error.value) == mensaje


def test_leer_lecturas_archivo_del_proyecto():
    validas, errores = leer_lecturas(DATOS)
    assert len(validas) == 6
    assert errores == [
        "fila 5: valor no es un número",
        "fila 7: sensor vacío",
        "fila 8: tiempo_s negativo",
        "fila 10: sensor inválido: LDR",
    ]
    assert validas[-1] == Lectura(3.0, "potenciometro", 675.0)


def test_leer_lecturas_archivo_vacio(tmp_path):
    ruta = tmp_path / "vacio.csv"
    ruta.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="archivo vacío"):
        leer_lecturas(ruta)


def test_leer_lecturas_encabezado_invalido(tmp_path):
    ruta = tmp_path / "malo.csv"
    ruta.write_text("tiempo,sensor,valor\n0,ldr,1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="encabezado inválido"):
        leer_lecturas(ruta)


def test_leer_lecturas_solo_encabezado(tmp_path):
    ruta = tmp_path / "solo.csv"
    ruta.write_text("tiempo_s,sensor,valor\n", encoding="utf-8")
    assert leer_lecturas(ruta) == ([], [])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
