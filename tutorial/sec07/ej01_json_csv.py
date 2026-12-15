"""Tutorial 7.2.2 y módulo csv: guardar y leer datos estructurados.

JSON sirve para pasar datos entre programas (una API, un agente); CSV,
para tablas que abre una hoja de cálculo. Aquí se convierte entre los
dos sin perder tildes ni eñes.
"""
import csv
import json
from pathlib import Path


def a_json(datos: list[dict], indentar: int = 2) -> str:
    """Texto JSON legible: indent=indentar y ensure_ascii=False.

    Con ensure_ascii=False, "señal" queda escrito así y no como
    "se\\u00f1al".
    """
    return json.dumps(datos, indent=indentar, ensure_ascii=False)


def desde_json(texto: str) -> list[dict]:
    """Convierte texto JSON en una lista de diccionarios.

    ValueError("JSON inválido") si json.loads falla.
    ValueError("se esperaba una lista") si el JSON no es una lista.
    """
    try:
        resultado = json.loads(texto)
    except json.JSONDecodeError as exc:
        raise ValueError("JSON inválido") from exc
    if not isinstance(resultado, list):
        raise ValueError("se esperaba una lista")
    return resultado


def escribir_csv(ruta: Path, filas: list[dict], columnas: list[str]) -> int:
    """Escribe las filas con csv.DictWriter y devuelve cuántas escribió.

    Abre con encoding="utf-8" y newline="" (sin newline="" aparecen
    líneas vacías en Windows). Escribe primero el encabezado.
    ValueError("fila con columnas distintas") si alguna fila no tiene
    exactamente las claves de columnas; en ese caso no crea el archivo.
    """
    columnas_esperadas = set(columnas)
    for fila in filas:
        if set(fila.keys()) != columnas_esperadas:
            raise ValueError("fila con columnas distintas")

    with open(ruta, mode="w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)

    return len(filas)


def csv_a_json(ruta: Path) -> str:
    """Lee un CSV con csv.DictReader y lo devuelve como texto JSON.

    Los valores quedan como texto, igual que los entrega DictReader.
    """
    with open(ruta, mode="r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        filas = list(lector)
    return a_json(filas)


if __name__ == "__main__":
    datos = [{"sensor": "ldr", "señal": "512"}]
    print(a_json(datos))
