"""Pruebas de ej01_json_csv (Día 20)."""
import pytest

from ej01_json_csv import a_json, csv_a_json, desde_json, escribir_csv

DATOS = [{"sensor": "ldr", "valor": 512}, {"sensor": "señal", "valor": 7}]


def test_a_json_conserva_enes():
    texto = a_json(DATOS)
    assert "señal" in texto
    assert "\\u00f1" not in texto


def test_a_json_indenta():
    assert a_json([{"a": 1}]) == '[\n  {\n    "a": 1\n  }\n]'


def test_ida_y_vuelta():
    assert desde_json(a_json(DATOS)) == DATOS


@pytest.mark.parametrize("texto", ["{sin comillas}", "", "[1, 2"])
def test_json_invalido(texto):
    with pytest.raises(ValueError, match="JSON inválido"):
        desde_json(texto)


def test_json_que_no_es_lista():
    with pytest.raises(ValueError, match="se esperaba una lista"):
        desde_json('{"sensor": "ldr"}')


def test_escribir_csv(tmp_path):
    ruta = tmp_path / "salida.csv"
    filas = [{"sensor": "ldr", "valor": "512"},
             {"sensor": "señal", "valor": "7"}]
    assert escribir_csv(ruta, filas, ["sensor", "valor"]) == 2
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    assert lineas == ["sensor,valor", "ldr,512", "señal,7"]


def test_escribir_csv_columnas_distintas(tmp_path):
    ruta = tmp_path / "malo.csv"
    with pytest.raises(ValueError, match="fila con columnas distintas"):
        escribir_csv(ruta, [{"sensor": "ldr"}], ["sensor", "valor"])
    assert not ruta.exists()


def test_csv_a_json(tmp_path):
    ruta = tmp_path / "entrada.csv"
    ruta.write_text("sensor,valor\nldr,512\n", encoding="utf-8")
    assert desde_json(csv_a_json(ruta)) == [{"sensor": "ldr",
                                            "valor": "512"}]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
