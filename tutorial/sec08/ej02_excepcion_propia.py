"""B2 · Sección 8.6: una excepción propia para lecturas de sensor."""
import math


class LecturaSensorError(ValueError):
    """Lectura fuera del rango físico del sensor."""


def validar_lectura(valor: float, minimo: float, maximo: float) -> float:
    """Devuelve 'valor' si está en [minimo, maximo]; si no, lanza error."""
    if minimo > maximo:
        raise ValueError("El valor mínimo no puede ser mayor que el máximo")
    # NaN no es < ni > que nada: hay que rechazarlo explícitamente.
    if math.isnan(valor) or valor < minimo or valor > maximo:
        raise LecturaSensorError(
            f"Lectura {valor} fuera de rango [{minimo}, {maximo}]"
        )
    return valor


def filtrar_lecturas(
    valores: list[float], minimo: float, maximo: float
) -> tuple[list[float], int]:
    """Devuelve (lecturas válidas, cantidad descartada)."""
    validas: list[float] = []
    descartadas = 0
    for valor in valores:
        try:
            validas.append(validar_lectura(valor, minimo, maximo))
        except LecturaSensorError:
            descartadas += 1
    return validas, descartadas


if __name__ == "__main__":
    print(filtrar_lecturas([12.0, -3.0, 45.5, 400.0], 2.0, 400.0))
