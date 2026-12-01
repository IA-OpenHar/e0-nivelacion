"""B2 · Tutorial oficial, sección 8: capturar y lanzar excepciones.

Cada función separa el cálculo de la interacción: nada aquí llama a
input() ni a print(), así las pruebas corren solas en la CI.
"""
from collections.abc import Callable


def convertir_entero(texto: str) -> int:
    """Convierte texto a int; si no se puede, ValueError en español."""
    try:
        return int(texto.strip())
    except ValueError as err:
        raise ValueError(f"No es un entero válido: {texto!r}") from err


def promedio_seguro(valores: list[float]) -> float:
    """Promedio de la lista; ValueError si está vacía."""
    try:
        return sum(valores) / len(valores)
    except ZeroDivisionError as err:
        raise ValueError("La lista de valores está vacía") from err


def separar_validos(lineas: list[str]) -> tuple[list[float], list[str]]:
    """Devuelve (números válidos, líneas que no son número)."""
    validos: list[float] = []
    malas: list[str] = []
    for linea in lineas:
        texto = linea.strip()
        if not texto:
            malas.append(linea)
            continue
        try:
            validos.append(float(texto))
        except ValueError:
            malas.append(linea)
    return validos, malas


def pedir_entero(entrada: Callable[[str], str], intentos: int = 3) -> int:
    """Pide un entero con 'entrada' hasta 'intentos' veces."""
    if intentos <= 0:
        raise ValueError("Se agotaron los intentos disponibles")
    for _ in range(intentos):
        respuesta = entrada("Ingresa un entero: ")
        try:
            return convertir_entero(respuesta)
        except ValueError:
            continue
    raise ValueError("Se agotaron los intentos para ingresar un entero")


if __name__ == "__main__":
    print(pedir_entero(input))
