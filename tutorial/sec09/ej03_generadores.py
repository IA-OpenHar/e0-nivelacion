"""Iteradores y generadores (tutorial de Python, secciones 9.8–9.10).

Un iterador entrega un valor por vez y recuerda dónde quedó. Un
generador es la forma corta de escribir uno: cada yield pausa la
función hasta el siguiente next(). Sirve para recorrer lecturas de
un sensor sin cargarlas todas en memoria.
"""
from collections import deque
from collections.abc import Iterable, Iterator, Sequence


class Reversa:
    """Iterador que recorre una secuencia de atrás hacia adelante.

    Es el ejemplo Reverse del tutorial (9.8): __iter__ devuelve el
    mismo objeto y __next__ lanza StopIteration al terminar. Se
    recorre una sola vez.
    """

    def __init__(self, datos: Sequence) -> None:
        """Guarda la secuencia y pone el índice al final."""
        self.datos = datos
        self.indice = len(datos)

    def __iter__(self) -> "Reversa":
        """Devuelve el propio objeto: ya es un iterador."""
        return self

    def __next__(self):
        """Siguiente elemento desde el final; StopIteration al acabar."""
        if self.indice == 0:
            raise StopIteration
        self.indice -= 1
        return self.datos[self.indice]


def reversa(datos: Sequence) -> Iterator:
    """Generador con los elementos de datos en orden inverso (9.9)."""
    for indice in range(len(datos) - 1, -1, -1):
        yield datos[indice]


def suma_cuadrados(n: int) -> int:
    """Suma de i*i para i en range(n), con una expresión generadora.

    suma_cuadrados(10) == 285, como en el tutorial (9.10).
    ValueError("n no puede ser negativo") si n < 0.
    """
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return sum(i * i for i in range(n))


def ventanas(valores: Iterable[float], n: int) -> Iterator[tuple]:
    """Tuplas de n valores consecutivos, avanzando de uno en uno.

    ventanas([1, 2, 3, 4], 2) -> (1, 2), (2, 3), (3, 4).
    Si hay menos de n valores no entrega nada. Acepta cualquier
    iterable, también uno infinito: solo guarda n valores a la vez.
    ValueError("n debe ser mayor que cero") si n <= 0; como es un
    generador, el error sale al empezar a recorrerlo.
    """
    if n <= 0:
        raise ValueError("n debe ser mayor que cero")
    ventana = deque(maxlen=n)
    for valor in valores:
        ventana.append(valor)
        if len(ventana) == n:
            yield tuple(ventana)


def promedio_movil(valores: Iterable[float], n: int) -> Iterator[float]:
    """Promedio de cada ventana de n valores (usa ventanas).

    promedio_movil([2, 4, 6, 8], 2) -> 3.0, 5.0, 7.0.
    Mismo ValueError que ventanas.
    """
    for ventana in ventanas(valores, n):
        yield sum(ventana) / n


def lotes(valores: Iterable, tamano: int) -> Iterator[list]:
    """Listas de tamano elementos; la última puede ser más corta.

    lotes(range(5), 2) -> [0, 1], [2, 3], [4].
    ValueError("tamaño debe ser mayor que cero") si tamano <= 0.
    """
    if tamano <= 0:
        raise ValueError("tamaño debe ser mayor que cero")
    lote = []
    for valor in valores:
        lote.append(valor)
        if len(lote) == tamano:
            yield lote
            lote = []
    if lote:
        yield lote


if __name__ == "__main__":
    print(list(Reversa("spam")))
    print(suma_cuadrados(10))
    print(list(promedio_movil([2, 4, 6, 8], 2)))
