"""py4e cap. 10 · decorar, ordenar y desdecorar con tuplas."""


def invertir_pares(conteo: dict[str, int]) -> list[tuple[int, str]]:
    """Convierte palabra -> cantidad en una lista de (cantidad, palabra)."""
    return [(cantidad, palabra) for palabra, cantidad in conteo.items()]


def top_k(conteo: dict[str, int], k: int) -> list[tuple[str, int]]:
    """Devuelve los k pares (palabra, cantidad) con más apariciones."""
    if k < 1:
        raise ValueError("k debe ser mayor o igual a 1")
    decorada = invertir_pares(conteo)
    ordenada = sorted(decorada, reverse=True)
    return [(palabra, cantidad) for cantidad, palabra in ordenada[:k]]


def top_k_probabilidades(
    probs: dict[str, float], k: int
) -> list[tuple[str, float]]:
    """Como top_k, pero con probabilidades de tokens (0 a 1)."""
    if k < 1:
        raise ValueError("k debe ser mayor o igual a 1")
    for p in probs.values():
        if p < 0.0 or p > 1.0:
            raise ValueError("Probabilidad fuera de [0, 1]")
    decorada = [(prob, token) for token, prob in probs.items()]
    ordenada = sorted(decorada, reverse=True)
    return [(token, prob) for prob, token in ordenada[:k]]


if __name__ == "__main__":
    conteo = {"robot": 5, "el": 9, "dato": 2, "modelo": 4, "un": 6}
    print(invertir_pares(conteo))
    print(top_k(conteo, 3))
    probs = {"gato": 0.42, "perro": 0.31, "auto": 0.15, "casa": 0.12}
    print(top_k_probabilidades(probs, 2))
