"""B3 · MS clase 7: medir antes de optimizar."""
import timeit

N = 100_000
lista = list(range(N))
conjunto = set(lista)


def buscar_en_lista() -> bool:
    # El peor caso: el valor está al final, así que la lista se recorre entera.
    return (N - 1) in lista


def buscar_en_conjunto() -> bool:
    # Un set usa una tabla hash: no recorre, salta a la posición del valor.
    return (N - 1) in conjunto


if __name__ == "__main__":
    repeticiones = 200
    t_lista = timeit.timeit(buscar_en_lista, number=repeticiones)
    t_conj = timeit.timeit(buscar_en_conjunto, number=repeticiones)
    print(f"lista:    {t_lista:.4f} s en {repeticiones} búsquedas")
    print(f"conjunto: {t_conj:.6f} s en {repeticiones} búsquedas")
    print(f"el conjunto fue unas {t_lista / t_conj:.0f} veces más rápido")
