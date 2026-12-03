"""Transformaciones lineales 2D (3B1B cap. 3) con tuplas, sin NumPy.

Una matriz se guarda por filas: ((a, b), (c, d)). Sus columnas, (a, c) y
(b, d), son a dónde van i y j.
"""
import math

Vector = tuple[float, float]
Matriz = tuple[Vector, Vector]


def _validar(m: Matriz, v: Vector | None = None) -> None:
    """ValueError si m no es 2x2 o si v no tiene 2 componentes."""
    if (
        not isinstance(m, tuple)
        or len(m) != 2
        or not all(isinstance(fila, tuple) and len(fila) == 2 for fila in m)
    ):
        raise ValueError("La matriz debe ser 2x2")
    if v is not None:
        if not isinstance(v, tuple) or len(v) != 2:
            raise ValueError("El vector debe tener 2 componentes")


def columnas(m: Matriz) -> tuple[Vector, Vector]:
    """Devuelve (a dónde va i, a dónde va j)."""
    _validar(m)
    (a, b), (c, d) = m
    return (a, c), (b, d)


def aplicar_matriz(m: Matriz, v: Vector) -> Vector:
    """Devuelve m·v = x·(columna 1) + y·(columna 2)."""
    _validar(m, v)
    col1, col2 = columnas(m)
    x, y = v
    return (x * col1[0] + y * col2[0], x * col1[1] + y * col2[1])


def matriz_rotacion(grados: float) -> Matriz:
    """Matriz que gira un vector 'grados' en sentido antihorario."""
    rad = math.radians(grados)
    cos_t = math.cos(rad)
    sin_t = math.sin(rad)
    return ((cos_t, -sin_t), (sin_t, cos_t))


def componer(primera: Matriz, segunda: Matriz) -> Matriz:
    """Matriz que aplica 'primera' y
    después 'segunda' (= segunda · primera)."""
    cols_resultado = [
        aplicar_matriz(segunda, col) for col in columnas(primera)
    ]
    return tuple(zip(*cols_resultado))
