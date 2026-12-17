"""CLI de lecturas de sensores: validar y resumen de archivos CSV."""

import argparse
import math
import sys
from pathlib import Path

from lectura_csv import leer_lecturas
from reporte import filtrar, formatear_json, formatear_texto, resumir

VERSION = "0.2.0"
FORMATOS = ("texto", "json")
VENTANA_POR_DEFECTO = 60.0


def positivo(texto: str) -> float:
    """Convierte el texto de --ventana en un float finito mayor que 0.

    argparse.ArgumentTypeError("no es un número: <texto>") si float()
    falla. argparse.ArgumentTypeError("debe ser mayor que cero") si el
    número es <= 0, nan o infinito.
    """
    try:
        valor = float(texto)
    except ValueError as err:
        raise argparse.ArgumentTypeError(
            f"no es un número: {texto}"
        ) from err

    if not math.isfinite(valor) or valor <= 0:
        raise argparse.ArgumentTypeError("debe ser mayor que cero")

    return valor


def construir_parser() -> argparse.ArgumentParser:
    """Construye y devuelve el parser de argumentos de la CLI."""
    parser = argparse.ArgumentParser(
        prog="lecturas",
        description="Valida y resume lecturas de sensores en formato CSV.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )

    subparsers = parser.add_subparsers(dest="comando", required=True)

    p_validar = subparsers.add_parser(
        "validar",
        help="Valida la estructura y los datos de un CSV de lecturas.",
    )
    p_validar.add_argument(
        "archivo",
        type=Path,
        help="Ruta al archivo CSV de lecturas.",
    )

    p_resumen = subparsers.add_parser(
        "resumen",
        help="Filtra y resume las lecturas válidas de un CSV.",
    )
    p_resumen.add_argument(
        "archivo",
        type=Path,
        help="Ruta al archivo CSV de lecturas.",
    )
    p_resumen.add_argument(
        "--sensor",
        default=None,
        help="Filtra por nombre de sensor específico.",
    )
    p_resumen.add_argument(
        "--formato",
        choices=FORMATOS,
        default="texto",
        help="Formato de salida (texto o json). Por defecto: texto.",
    )
    p_resumen.add_argument(
        "--ventana",
        type=positivo,
        default=VENTANA_POR_DEFECTO,
        help="Ventana de tiempo en segundos (> 0). Por defecto: 60.0.",
    )

    return parser


def ejecutar_validar(archivo: Path) -> tuple[int, str]:
    """Comando validar: (código de salida, texto a imprimir).

    Primera línea: "Filas válidas: N · con error: M". Después, un
    mensaje de error por línea, en el orden del archivo.
    Código 0 si M es 0; 1 si hay al menos un error.
    Si leer_lecturas lanza ValueError: (1, "error: <mensaje>").
    """
    try:
        validas, errores = leer_lecturas(archivo)
    except ValueError as err:
        return 1, f"error: {err}"

    lineas = [f"Filas válidas: {len(validas)} · con error: {len(errores)}"]
    lineas.extend(errores)
    codigo = 0 if not errores else 1
    return codigo, "\n".join(lineas)


def ejecutar_resumen(
    archivo: Path,
    sensor: str | None,
    formato: str,
    ventana: float,
) -> tuple[int, str]:
    """Comando resumen: (código de salida, texto a imprimir).

    leer_lecturas -> filtrar(sensor, ventana) -> resumir ->
    formatear_texto o formatear_json según formato. Las filas con
    error se ignoran: reportarlas es trabajo de validar.
    Código 0, también si no quedan lecturas ("sin lecturas").
    Si leer_lecturas lanza ValueError: (1, "error: <mensaje>").
    """
    try:
        validas, _ = leer_lecturas(archivo)
    except ValueError as err:
        return 1, f"error: {err}"

    filtradas = filtrar(validas, sensor=sensor, ventana_s=ventana)
    resumen = resumir(filtradas)
    if formato == "json":
        texto = formatear_json(resumen)
    else:
        texto = formatear_texto(resumen)
    return 0, texto


def ejecutar(args: argparse.Namespace) -> int:
    """Corre el comando ya parseado y devuelve el código de salida.

    Si args.archivo no es un archivo existente: imprime en stderr
    "error: el archivo no existe: <archivo>" y devuelve 1.
    Si existe, llama a ejecutar_validar o ejecutar_resumen. El texto
    que empieza con "error:" va a stderr; el resto, a stdout.
    """
    if not args.archivo.is_file():
        print(f"error: el archivo no existe: {args.archivo}", file=sys.stderr)
        return 1

    if args.comando == "validar":
        codigo, texto = ejecutar_validar(args.archivo)
    else:
        codigo, texto = ejecutar_resumen(
            args.archivo,
            args.sensor,
            args.formato,
            args.ventana,
        )

    if texto.startswith("error:"):
        print(texto, file=sys.stderr)
    else:
        print(texto)
    return codigo


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada principal de la CLI."""
    parser = construir_parser()
    args = parser.parse_args(argv)
    return ejecutar(args)


if __name__ == "__main__":
    raise SystemExit(main())
