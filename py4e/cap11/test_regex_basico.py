"""Pruebas de ej01_regex_basico (Día 19)."""
import math
from pathlib import Path

import pytest

from ej01_regex_basico import (confianzas, extraer_correos,
                               lineas_que_coinciden, promedio_revisiones)

MBOX = Path(__file__).parent.parent / "cap07" / "datos" / "mbox-short.txt"


@pytest.fixture
def lineas_mbox():
    return MBOX.read_text(encoding="utf-8").splitlines()


@pytest.mark.parametrize("patron, esperado", [
    ("^From:", 27),
    ("^X-", 216),
    ("java$", 59),
])
def test_lineas_que_coinciden_mbox(lineas_mbox, patron, esperado):
    assert lineas_que_coinciden(lineas_mbox, patron) == esperado


def test_lineas_que_coinciden_sin_lineas():
    assert lineas_que_coinciden([], "^From:") == 0


def test_patron_invalido():
    with pytest.raises(ValueError, match="patrón inválido"):
        lineas_que_coinciden(["hola"], "(")


def test_extraer_correos_sin_signos():
    texto = "A: <csev@umich.edu>; copia a stephen.marquard@uct.ac.za."
    assert extraer_correos(texto) == ["csev@umich.edu",
                                      "stephen.marquard@uct.ac.za"]


def test_extraer_correos_vacio():
    assert extraer_correos("sin direcciones aquí") == []


def test_confianzas_ejemplo():
    lineas = ["X-DSPAM-Confidence: 0.8475", "otra línea",
              "X-DSPAM-Confidence: 0.6178"]
    assert confianzas(lineas) == [0.8475, 0.6178]


def test_confianzas_mbox(lineas_mbox):
    valores = confianzas(lineas_mbox)
    assert len(valores) == 27
    assert math.isclose(sum(valores) / len(valores), 0.7507185185185186)


def test_promedio_revisiones_mbox(lineas_mbox):
    assert promedio_revisiones(lineas_mbox) == 39756


def test_promedio_revisiones_vacio():
    with pytest.raises(ValueError, match="sin revisiones"):
        promedio_revisiones(["From: alguien@ejemplo.com"])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
