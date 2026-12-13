"""Pruebas de la CLI del proyecto de compuerta (Día 18)."""
import argparse
from pathlib import Path

import pytest

from lecturas import construir_parser, describir, main, positivo


def parsear(argv):
    return construir_parser().parse_args(argv)


def test_validar_parsea_archivo():
    args = parsear(["validar", "datos.csv"])
    assert args.comando == "validar"
    assert args.archivo == Path("datos.csv")


def test_resumen_valores_por_defecto():
    args = parsear(["resumen", "datos.csv"])
    assert args.comando == "resumen"
    assert args.sensor is None
    assert args.formato == "texto"
    assert args.ventana == 60.0


def test_resumen_con_opciones():
    args = parsear(["resumen", "d.csv", "--sensor", "ldr",
                    "--formato", "json", "--ventana", "2.5"])
    assert (args.sensor, args.formato, args.ventana) == ("ldr", "json", 2.5)


# Cada caso es un error de uso: argparse imprime el uso y sale con 2.
@pytest.mark.parametrize("argv", [
    [],
    ["borrar", "x.csv"],
    ["validar"],
    ["resumen", "d.csv", "--formato", "xml"],
    ["resumen", "d.csv", "--ventana", "0"],
    ["resumen", "d.csv", "--ventana", "abc"],
])
def test_errores_de_uso_salen_con_2(argv, capsys):
    with pytest.raises(SystemExit) as salida:
        parsear(argv)
    assert salida.value.code == 2
    assert "usage" in capsys.readouterr().err


def test_version(capsys):
    with pytest.raises(SystemExit) as salida:
        parsear(["--version"])
    assert salida.value.code == 0
    assert "lecturas 0.1.0" in capsys.readouterr().out


def test_ayuda_lista_subcomandos(capsys):
    with pytest.raises(SystemExit) as salida:
        parsear(["--help"])
    assert salida.value.code == 0
    texto = capsys.readouterr().out
    assert "validar" in texto and "resumen" in texto


@pytest.mark.parametrize("texto, esperado", [("2.5", 2.5), ("60", 60.0)])
def test_positivo_valido(texto, esperado):
    assert positivo(texto) == esperado


@pytest.mark.parametrize("texto, mensaje", [
    ("0", "mayor que cero"),
    ("-1", "mayor que cero"),
    ("nan", "mayor que cero"),
    ("abc", "no es un número"),
])
def test_positivo_invalido(texto, mensaje):
    with pytest.raises(argparse.ArgumentTypeError, match=mensaje):
        positivo(texto)


def test_describir_validar():
    texto = describir(parsear(["validar", "d.csv"]))
    assert texto == "validar d.csv: pendiente (semana 5)"


def test_describir_resumen():
    texto = describir(parsear(["resumen", "d.csv", "--sensor", "ldr"]))
    assert texto == ("resumen d.csv · sensor=ldr · formato=texto · "
                     "ventana=60 s: pendiente (semana 5)")


def test_main_archivo_inexistente(tmp_path, capsys):
    codigo = main(["validar", str(tmp_path / "no_existe.csv")])
    assert codigo == 1
    assert "no existe" in capsys.readouterr().err


def test_main_resumen_con_archivo(tmp_path, capsys):
    csv = tmp_path / "lecturas.csv"
    csv.write_text("tiempo_s,sensor,valor\n0.5,ldr,512\n",
                   encoding="utf-8")
    codigo = main(["resumen", str(csv), "--formato", "json"])
    assert codigo == 0
    salida = capsys.readouterr().out
    assert "formato=json" in salida and "sensor=todos" in salida


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
