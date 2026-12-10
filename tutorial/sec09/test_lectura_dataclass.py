"""Pruebas de Lectura (Día 17)."""
import dataclasses

import pytest

from ej01_lectura import Lectura, desde_fila, ordenar_por_tiempo


def test_campos_repr_y_eq():
    a = Lectura(0.5, "ldr", 512.0)
    assert a.sensor == "ldr"
    assert repr(a) == "Lectura(tiempo_s=0.5, sensor='ldr', valor=512.0)"
    # eq generado: compara campo por campo, no la identidad.
    assert a == Lectura(0.5, "ldr", 512.0)
    assert a is not Lectura(0.5, "ldr", 512.0)


def test_inmutable():
    a = Lectura(0.5, "ldr", 512.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        a.valor = 0.0


@pytest.mark.parametrize("args, mensaje", [
    ((-1.0, "ldr", 1.0), "tiempo_s negativo"),
    ((1.0, "  ", 1.0), "sensor vacío"),
    ((1.0, "ldr", float("nan")), "finito"),
    ((1.0, "ldr", float("inf")), "finito"),
])
def test_validacion(args, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        Lectura(*args)


@pytest.mark.parametrize("ahora, ventana, esperado", [
    (10.0, 5.0, True),
    (15.0, 5.0, True),
    (15.1, 5.0, False),
    (9.0, 5.0, False),
])
def test_es_reciente(ahora, ventana, esperado):
    assert Lectura(10.0, "ldr", 1.0).es_reciente(ahora, ventana) is esperado


def test_desde_fila():
    fila = {"tiempo_s": "1.5", "sensor": "ultrasonido", "valor": "0.75"}
    assert desde_fila(fila) == Lectura(1.5, "ultrasonido", 0.75)


@pytest.mark.parametrize("fila, mensaje", [
    ({"tiempo_s": "x", "sensor": "ldr", "valor": "1"}, "fila inválida"),
    ({"tiempo_s": "1", "sensor": "ldr"}, "fila inválida"),
    ({"tiempo_s": "-2", "sensor": "ldr", "valor": "1"}, "tiempo_s negativo"),
])
def test_desde_fila_invalida(fila, mensaje):
    with pytest.raises(ValueError, match=mensaje):
        desde_fila(fila)


def test_ordenar_por_tiempo():
    lecturas = [Lectura(2.0, "a", 1.0), Lectura(0.5, "b", 2.0),
                Lectura(1.0, "c", 3.0)]
    ordenadas = ordenar_por_tiempo(lecturas)
    assert [x.tiempo_s for x in ordenadas] == [0.5, 1.0, 2.0]
    assert lecturas[0].tiempo_s == 2.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
