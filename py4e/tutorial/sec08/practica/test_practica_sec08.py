"""Pruebas de la práctica de la sección 8 (manejo de excepciones)."""

import pytest

from p01_edad_valida import validar_edad
from p02_indice_seguro import elemento_o_defecto
from p03_clave_segura import valor_de_config


def test_validar_edad():
    """Acepta edades de 0 a 130 y rechaza texto o valores fuera de rango."""
    assert validar_edad(" 18 ") == 18
    assert validar_edad("0") == 0
    assert validar_edad("130") == 130
    with pytest.raises(ValueError, match="entero"):
        validar_edad("veinte")
    with pytest.raises(ValueError, match="entre 0 y 130"):
        validar_edad("131")
    with pytest.raises(ValueError, match="entre 0 y 130"):
        validar_edad("-1")


def test_elemento_o_defecto():
    """Devuelve el elemento o el valor por defecto si el índice no existe."""
    datos = [10, 20, 30]
    assert elemento_o_defecto(datos, 0) == 10
    assert elemento_o_defecto(datos, -1) == 30
    assert elemento_o_defecto(datos, 3) is None
    assert elemento_o_defecto([], 0, "vacío") == "vacío"


def test_valor_de_config():
    """Devuelve la clave pedida o lanza ValueError nombrando la que falta."""
    config = {"modelo": "robot-1", "puerto": "8080"}
    assert valor_de_config(config, "puerto") == "8080"
    with pytest.raises(ValueError, match="'velocidad'"):
        valor_de_config(config, "velocidad")


if __name__ == "__main__":
    test_validar_edad()
    test_elemento_o_defecto()
    test_valor_de_config()
    print("OK: 3 pruebas de la práctica sec08")
