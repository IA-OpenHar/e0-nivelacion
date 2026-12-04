"""Pruebas del validador de CSV (Día 15)."""
import math

import pytest

from validador import (contar_por_sensor, main, validar_archivo,
                       validar_encabezado, validar_fila)


@pytest.fixture
def csv_robot(tmp_path):
    """CSV con 3 filas buenas y 2 malas; tmp_path evita tocar datos/."""
    ruta = tmp_path / "robot.csv"
    ruta.write_text(
        "tiempo_s,sensor,valor\n"
        "0.0,ultrasonido,0.82\n"
        "0.5,ldr,512\n"
        "1.0,ultrasonido,abc\n"
        "1.5, ,0.75\n"
        "2.0,ultrasonido,0.71\n",
        encoding="utf-8",
    )
    return ruta


def test_encabezado_correcto():
    # El orden de las columnas no importa: el contrato es por nombre.
    validar_encabezado(["valor", "sensor", "tiempo_s"])


@pytest.mark.parametrize("campos, mensaje", [
    (None, "archivo vacío"),
    ([], "archivo vacío"),
    (["tiempo_s", "sensor"], "faltan columnas: valor"),
    (["sensor"], "faltan columnas: tiempo_s, valor"),
])
def test_encabezado_invalido(campos, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        validar_encabezado(campos)


def test_fila_valida():
    fila = {"tiempo_s": "1.5", "sensor": " ldr ", "valor": "498"}
    tiempo, sensor, valor = validar_fila(fila, 4)
    assert math.isclose(tiempo, 1.5)
    assert sensor == "ldr"
    assert math.isclose(valor, 498.0)


@pytest.mark.parametrize("fila, mensaje", [
    ({"tiempo_s": "x", "sensor": "ldr", "valor": "1"},
     "fila 3: tiempo_s no es un número"),
    ({"tiempo_s": "-1", "sensor": "ldr", "valor": "1"},
     "fila 3: tiempo_s negativo"),
    ({"tiempo_s": "1", "sensor": "  ", "valor": "1"},
     "fila 3: sensor vacío"),
    ({"tiempo_s": "1", "sensor": "ldr", "valor": ""},
     "fila 3: valor no es un número"),
    ({"tiempo_s": "1", "sensor": "ldr", "valor": "nan"},
     "fila 3: valor no es un número"),
    ({"tiempo_s": "1", "sensor": "ldr"},
     "fila 3: valor no es un número"),
])
def test_fila_invalida(fila, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        validar_fila(fila, 3)


def test_archivo_separa_validas_y_errores(csv_robot):
    validas, errores = validar_archivo(csv_robot)
    assert len(validas) == 3
    assert errores == ["fila 3: valor no es un número",
                       "fila 4: sensor vacío"]


def test_archivo_con_encabezado_malo(tmp_path):
    ruta = tmp_path / "malo.csv"
    ruta.write_text("t,sensor,valor\n0,ldr,1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="faltan columnas: tiempo_s"):
        validar_archivo(ruta)


def test_contar_por_sensor():
    validas = [(0.0, "ldr", 1.0), (0.5, "ultrasonido", 0.8),
               (1.0, "ldr", 2.0)]
    assert contar_por_sensor(validas) == {"ldr": 2, "ultrasonido": 1}
    assert contar_por_sensor([]) == {}


def test_main_con_errores(csv_robot, capsys):
    codigo = main(["validador.py", str(csv_robot)])
    salida = capsys.readouterr().out
    assert codigo == 1
    assert "Filas válidas: 3" in salida
    assert "Errores: 2" in salida
    assert "ultrasonido: 2" in salida


def test_main_sin_argumento_y_sin_archivo(tmp_path, capsys):
    assert main(["validador.py"]) == 2
    assert main(["validador.py", str(tmp_path / "no.csv")]) == 2
    assert "No existe el archivo" in capsys.readouterr().err


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
