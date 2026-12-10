"""Pruebas de pulsador (Día 17)."""
import pytest

from pulsador import contar_pulsaciones, estado_estable


@pytest.mark.parametrize("muestras, esperado", [
    ([1, 1, 0, 0, 1, 0, 1], 2),
    ([1, 0, 1, 0, 0, 1, 1, 0], 3),
    ([1, 1, 1], 0),
    ([0, 0, 0], 0),
    ([], 0),
    ([1], 0),
])
def test_contar_pulsaciones(muestras, esperado):
    assert contar_pulsaciones(muestras) == esperado


def test_muestra_invalida():
    with pytest.raises(ValueError, match="muestra inválida"):
        contar_pulsaciones([1, 2, 0])


@pytest.mark.parametrize("muestras, n, esperado", [
    ([1, 0, 1, 0, 0, 0], 3, 0),
    ([1, 0, 1, 0, 0, 1], 3, None),
    ([1, 1], 3, None),
    ([1, 1, 1], 1, 1),
])
def test_estado_estable(muestras, n, esperado):
    assert estado_estable(muestras, n) == esperado


def test_estado_estable_n_invalido():
    with pytest.raises(ValueError, match="al menos 1"):
        estado_estable([1, 1], 0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
