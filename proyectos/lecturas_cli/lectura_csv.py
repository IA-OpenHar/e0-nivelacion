"""Módulo de lectura y validación del proyecto lecturas (semana 5).

Lee un CSV con columnas tiempo_s, sensor y valor, y separa las filas
válidas de las que tienen errores. La CLI (lecturas.py) lo usa desde
el martes 15 para validar y resumir.
"""
import csv
import math
import re
from dataclasses import dataclass
from pathlib import Path

COLUMNAS = ("tiempo_s", "sensor", "valor")
# Nombres de sensor en minúscula, sin espacios: evitan "LDR" y "ldr "
# como sensores distintos en el reporte.
PATRON_SENSOR = re.compile(r"[a-z][a-z0-9_]*")


@dataclass(frozen=True)
class Lectura:
    """Una lectura válida de un sensor."""

    tiempo_s: float
    sensor: str
    valor: float


def _numero(texto: str, nombre: str, numero_fila: int) -> float:
    """float(texto) si es finito.

    ValueError("fila <numero_fila>: <nombre> no es un número") si float()
    falla o el resultado es nan o infinito.
    """
    try:
        resultado = float(texto)
    except (ValueError, TypeError) as exc:
        raise ValueError(
            f"fila {numero_fila}: {nombre} no es un número"
        ) from exc

    if not math.isfinite(resultado):
        raise ValueError(f"fila {numero_fila}: {nombre} no es un número")

    return resultado


def parsear_fila(fila: dict[str, str], numero_fila: int) -> Lectura:
    """Convierte una fila de csv.DictReader en Lectura.

    Errores (ValueError), en este orden de revisión:
    - "fila N: tiempo_s no es un número" (también nan e inf)
    - "fila N: tiempo_s negativo"
    - "fila N: sensor vacío" (vacío o solo espacios)
    - "fila N: sensor inválido: <sensor>" (no cumple PATRON_SENSOR
      con fullmatch, después de strip)
    - "fila N: valor no es un número" (también nan e inf)
    """
    tiempo_s = _numero(fila.get("tiempo_s", ""), "tiempo_s", numero_fila)
    if tiempo_s < 0:
        raise ValueError(f"fila {numero_fila}: tiempo_s negativo")

    sensor = (fila.get("sensor") or "").strip()
    if not sensor:
        raise ValueError(f"fila {numero_fila}: sensor vacío")
    if not PATRON_SENSOR.fullmatch(sensor):
        raise ValueError(f"fila {numero_fila}: sensor inválido: {sensor}")

    valor = _numero(fila.get("valor", ""), "valor", numero_fila)

    return Lectura(tiempo_s=tiempo_s, sensor=sensor, valor=valor)


def leer_lecturas(ruta: Path) -> tuple[list[Lectura], list[str]]:
    """Lee el CSV y devuelve (lecturas válidas, mensajes de error).

    La primera fila de datos es la fila 2 (la 1 es el encabezado), como
    la numera un editor. ValueError("archivo vacío") si no hay ni
    encabezado. ValueError("encabezado inválido") si las columnas no
    son exactamente COLUMNAS, en ese orden.
    """
    validas: list[Lectura] = []
    errores: list[str] = []

    with open(ruta, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        if lector.fieldnames is None:
            raise ValueError("archivo vacío")
        if tuple(lector.fieldnames) != COLUMNAS:
            raise ValueError("encabezado inválido")

        for numero_fila, fila in enumerate(lector, start=2):
            try:
                validas.append(parsear_fila(fila, numero_fila))
            except ValueError as err:
                errores.append(str(err))

    return validas, errores


if __name__ == "__main__":
    lecturas, fallas = leer_lecturas(Path("datos/lecturas.csv"))
    print(f"Válidas: {len(lecturas)}")
    for mensaje in fallas:
        print(mensaje)
