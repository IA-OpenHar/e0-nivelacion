"""Expresiones regulares aplicadas a un informe de modelos.

Extrae pares (porcentaje de éxito, costo por tarea) de frases como
"67.3% at $4.40 per task" y calcula el costo por tarea resuelta.
"""
import re

# Un grupo por número: findall devuelve tuplas (porcentaje, costo).
PATRON_METRICA = r"([0-9]+(?:\.[0-9]+)?)% at \$([0-9]+(?:\.[0-9]+)?) per task"


def extraer_metricas(texto: str) -> list[tuple[float, float]]:
    """Lista de (porcentaje, costo) en el orden en que aparecen."""
    coincidencias = re.findall(PATRON_METRICA, texto)
    return [(float(p), float(c)) for p, c in coincidencias]


def costo_por_exito(porcentaje: float, costo: float) -> float:
    """Costo promedio por tarea resuelta: costo / (porcentaje / 100).

    ValueError("porcentaje fuera de rango") si porcentaje <= 0 o > 100.
    ValueError("costo negativo") si costo < 0.
    """
    if porcentaje <= 0 or porcentaje > 100:
        raise ValueError("porcentaje fuera de rango")
    if costo < 0:
        raise ValueError("costo negativo")

    return costo / (porcentaje / 100)


if __name__ == "__main__":
    informe = ("Terminal-Bench 4.1: 67.3% at $4.40 per task, "
               "vs. 65.8% at $49.98 per task.")
    for p, c in extraer_metricas(informe):
        print(p, c, round(costo_por_exito(p, c), 2))
