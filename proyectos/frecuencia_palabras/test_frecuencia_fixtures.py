"""B3 · Fixtures: datos de prueba que pytest prepara para cada test."""

import pytest

from frecuencia import contar, leer_archivo, main, normalizar, top_n


@pytest.fixture
def texto_robot():
    return "El robot mira. El robot gira, ¡y el robot para!"


@pytest.fixture
def archivo_robot(tmp_path, texto_robot):
    ruta = tmp_path / "robot.txt"
    ruta.write_text(texto_robot, encoding="utf-8")
    return ruta


def test_top_con_fixture(texto_robot):
    conteo = contar(normalizar(texto_robot))
    assert top_n(conteo, 2) == [("el", 3), ("robot", 3)]


def test_leer_archivo(archivo_robot, texto_robot):
    assert leer_archivo(archivo_robot) == texto_robot


def test_main_con_archivo(archivo_robot, capsys):
    codigo = main([str(archivo_robot)])
    salida = capsys.readouterr().out
    assert codigo == 0
    assert "Total: 10 palabras, 6 distintas" in salida
