"""py4e cap. 10 · ejercicio 2: distribución de los correos por hora."""

ARCHIVO = "../cap07/datos/mbox-short.txt"


def horas(lineas: list[str]) -> dict[str, int]:
    """Cuenta cuántos correos llegaron en cada hora del día."""
    conteo: dict[str, int] = {}
    for linea in lineas:
        if not linea.startswith("From "):
            continue
        palabras = linea.split()
        if len(palabras) < 6:
            continue
        hora = palabras[5].split(":")[0]
        conteo[hora] = conteo.get(hora, 0) + 1
    return conteo


def ordenar_por_clave(conteo: dict[str, int]) -> list[tuple[str, int]]:
    """Devuelve los pares (hora, cantidad) ordenados por hora."""
    return sorted(conteo.items())


if __name__ == "__main__":
    with open(ARCHIVO, encoding="utf-8") as f:
        for hora, n in ordenar_por_clave(horas(f.readlines())):
            print(hora, n)
