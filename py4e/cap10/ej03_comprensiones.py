"""Comprensiones de listas y de diccionarios (una línea por función)."""


def cuadrados_pares(numeros: list[int]) -> list[int]:
    """Cuadrados de los números pares, en el mismo orden."""
    return [n ** 2 for n in numeros if n % 2 == 0]


def longitudes(palabras: list[str]) -> dict[str, int]:
    """Diccionario palabra -> cantidad de letras (comprensión de dict)."""
    return {p: len(p) for p in palabras}


def filtrar_frecuentes(conteo: dict[str, int], minimo: int) -> dict[str, int]:
    """Solo las entradas con cantidad >= minimo (comprensión de dict)."""
    return {k: v for k, v in conteo.items() if v >= minimo}


def pares_ordenados(n: int) -> list[tuple[int, int]]:
    """Todas las tuplas (i, j) con 0 <= i < j < n, en orden."""
    if n < 0:
        raise ValueError("n no puede ser negativo")
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


if __name__ == "__main__":
    print(cuadrados_pares([1, 2, 3, 4, 5, 6]))
    print(longitudes(["robot", "gato", "IA"]))
    print(filtrar_frecuentes({"el": 9, "robot": 5, "dato": 2}, 5))
    print(pares_ordenados(4))
