"""B3 · Práctica 2: leer una posición de una lista sin romper el programa."""


def elemento_o_defecto(lista: list, indice: int, defecto=None):
    """Devuelve lista[indice] o 'defecto' si el índice no existe."""
    try:
        return lista[indice]
    except IndexError:
        return defecto


if __name__ == "__main__":
    print(elemento_o_defecto(["a", "b"], 5, "no hay"))
