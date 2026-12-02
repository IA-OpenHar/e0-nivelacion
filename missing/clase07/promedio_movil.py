"""B3 · MS clase 7: este archivo tiene un error a propósito.

Encuéntralo con breakpoint() o con python -m pdb, no adivinando.
"""


def promedio_movil(valores: list[float], ventana: int) -> list[float]:
    """Promedio de cada bloque de 'ventana' valores seguidos."""
    if ventana < 1:
        raise ValueError("La ventana debe ser mayor o igual a 1")
    resultados = []
    for i in range(len(valores) - ventana + 1):
        bloque = valores[i:i + ventana]
        resultados.append(sum(bloque) / ventana)
    return resultados


if __name__ == "__main__":
    print(promedio_movil([1.0, 2.0, 3.0, 4.0, 5.0], 2))
