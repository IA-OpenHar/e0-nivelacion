"""Pruebas de iteradores y generadores (Día 21)."""
import inspect
import itertools
import math

import pytest

from ej03_generadores import (
    Reversa,
    lotes,
    promedio_movil,
    reversa,
    suma_cuadrados,
    ventanas,
)


def test_reversa_clase_recorre_al_reves():
    assert list(Reversa("spam")) == ["m", "a", "p", "s"]


def test_reversa_clase_es_su_propio_iterador():
    rev = Reversa([1, 2])
    assert iter(rev) is rev


def test_reversa_clase_se_agota():
    rev = Reversa("ab")
    assert next(rev) == "b"
    assert next(rev) == "a"
    with pytest.raises(StopIteration):
        next(rev)


def test_reversa_clase_vacia():
    assert list(Reversa("")) == []


def test_reversa_generador():
    assert list(reversa("golf")) == ["f", "l", "o", "g"]


def test_reversa_es_generador():
    assert inspect.isgenerator(reversa([1, 2, 3]))


def test_suma_cuadrados_del_tutorial():
    assert suma_cuadrados(10) == 285


def test_suma_cuadrados_cero():
    assert suma_cuadrados(0) == 0


def test_suma_cuadrados_negativo():
    with pytest.raises(ValueError, match="no puede ser negativo"):
        suma_cuadrados(-1)


def test_ventanas_de_dos():
    assert list(ventanas([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]


def test_ventanas_mas_grande_que_los_datos():
    assert list(ventanas([1, 2], 3)) == []


def test_ventanas_n_cero_al_recorrer():
    gen = ventanas([1, 2], 0)
    with pytest.raises(ValueError, match="mayor que cero"):
        next(gen)


def test_ventanas_con_iterable_infinito():
    gen = ventanas(itertools.count(), 3)
    assert list(itertools.islice(gen, 2)) == [(0, 1, 2), (1, 2, 3)]


def test_promedio_movil():
    resultado = list(promedio_movil([2, 4, 6, 8], 2))
    assert len(resultado) == 3
    for obtenido, esperado in zip(resultado, [3.0, 5.0, 7.0]):
        assert math.isclose(obtenido, esperado)


def test_promedio_movil_suaviza_ruido():
    lecturas = [500, 520, 480, 510]
    resultado = list(promedio_movil(lecturas, 4))
    assert len(resultado) == 1
    assert math.isclose(resultado[0], 502.5)


def test_lotes_ultimo_mas_corto():
    assert list(lotes(range(5), 2)) == [[0, 1], [2, 3], [4]]


def test_lotes_exactos():
    assert list(lotes("abcd", 2)) == [["a", "b"], ["c", "d"]]


def test_lotes_tamano_invalido():
    with pytest.raises(ValueError, match="tamaño debe ser mayor que cero"):
        list(lotes([1], 0))


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
