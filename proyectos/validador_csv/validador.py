"""Mini-proyecto de la semana 3: validador de un CSV de lecturas de sensores.

Uso: python validador.py datos/lecturas.csv
"""
import csv
import math
import sys
from pathlib import Path

# Contrato del archivo: estas tres columnas, en cualquier orden.
COLUMNAS = ("tiempo_s", "sensor", "valor")


def validar_encabezado(campos: list[str] | None) -> None:
    """Comprueba que el encabezado tenga todas las COLUMNAS.

    ValueError("archivo vacío") si campos es None o está vacío.
    ValueError("faltan columnas: a, b") con las que faltan, en el
    orden de COLUMNAS.
    """
    if not campos:
        raise ValueError("archivo vacío")
    faltantes = [col for col in COLUMNAS if col not in campos]
    if faltantes:
        raise ValueError(f"faltan columnas: {', '.join(faltantes)}")


def _a_numero(texto: str | None, campo: str, numero: int) -> float:
    """Convierte texto a float finito o lanza ValueError con la fila."""
    try:
        valor = float(texto)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"fila {numero}: {campo} no es un número") from exc
    if not math.isfinite(valor):
        raise ValueError(f"fila {numero}: {campo} no es un número")
    return valor


# Alias de una fila ya validada: (tiempo_s, sensor, valor). Acorta firmas.
Lectura = tuple[float, str, float]


def validar_fila(fila: dict[str, str], numero: int) -> Lectura:
    """Valida una fila y devuelve (tiempo_s, sensor, valor).

    `numero` es el número de fila de datos (la primera es 1).
    ValueError("fila N: tiempo_s no es un número"),
    ValueError("fila N: tiempo_s negativo"),
    ValueError("fila N: sensor vacío") o
    ValueError("fila N: valor no es un número"). Quita espacios del
    sensor antes de comprobarlo.
    """
    tiempo = _a_numero(fila.get("tiempo_s"), "tiempo_s", numero)
    if tiempo < 0:
        raise ValueError(f"fila {numero}: tiempo_s negativo")
    sensor = (fila.get("sensor") or "").strip()
    if not sensor:
        raise ValueError(f"fila {numero}: sensor vacío")
    valor = _a_numero(fila.get("valor"), "valor", numero)
    return (tiempo, sensor, valor)


def validar_archivo(ruta: Path) -> tuple[list[Lectura], list[str]]:
    """Lee el CSV y devuelve (filas válidas, mensajes de error).

    Una fila con error no detiene la lectura: su mensaje va a la
    lista de errores y se sigue con la siguiente. Un encabezado
    inválido sí la detiene (ValueError de validar_encabezado).
    """
    validas: list[Lectura] = []
    errores: list[str] = []
    with ruta.open(encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        validar_encabezado(lector.fieldnames)
        for numero, fila in enumerate(lector, start=1):
            try:
                validas.append(validar_fila(fila, numero))
            except ValueError as exc:
                errores.append(str(exc))
    return validas, errores


def contar_por_sensor(validas: list[Lectura]) -> dict[str, int]:
    """Cuántas filas válidas tiene cada sensor (sensor -> cantidad)."""
    conteo: dict[str, int] = {}
    for _, sensor, _ in validas:
        conteo[sensor] = conteo.get(sensor, 0) + 1
    return conteo


def main(argv: list[str]) -> int:
    """Valida el archivo argv[1] e imprime el resultado.

    Códigos: 0 sin errores, 1 con filas inválidas, 2 si falta el
    argumento, el archivo no existe o el encabezado es inválido
    (mensaje a stderr).
    """
    if len(argv) < 2:
        print("Uso: python validador.py <ruta.csv>", file=sys.stderr)
        return 2
    ruta = Path(argv[1])
    if not ruta.is_file():
        print(f"No existe el archivo: {ruta}", file=sys.stderr)
        return 2
    try:
        validas, errores = validar_archivo(ruta)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    print(f"Filas válidas: {len(validas)}")
    print(f"Errores: {len(errores)}")
    for error in errores:
        print(f"  - {error}")
    for sensor, cantidad in contar_por_sensor(validas).items():
        print(f"  {sensor}: {cantidad}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
