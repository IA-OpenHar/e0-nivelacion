"""Proyecto de compuerta E0: CLI para lecturas de sensores en CSV.

Hoy (Día 18) solo se diseña la interfaz: subcomandos, opciones,
ayuda y códigos de salida. La lectura del CSV y el reporte llegan
la semana 5 (lun 14 y mar 15); por ahora cada comando responde
"pendiente (semana 5)".

Uso:
    python lecturas.py validar datos/lecturas.csv
    python lecturas.py resumen datos/lecturas.csv --sensor ldr
    python lecturas.py --help
"""

import argparse
import math
import sys
from pathlib import Path

VERSION = "0.1.0"
FORMATOS = ("texto", "json")
VENTANA_POR_DEFECTO = 60.0


def positivo(texto: str) -> float:
    """Convierte el texto de --ventana en un float finito mayor que 0."""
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
    """Arma el parser de la CLI."""
    parser = argparse.ArgumentParser(
        prog="lecturas",
        description="CLI para lecturas de sensores en CSV.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )

    sub = parser.add_subparsers(dest="comando", required=True)

    p_validar = sub.add_parser(
        "validar",
        help="Valida un archivo CSV de lecturas",
    )
    p_validar.add_argument("archivo", type=Path)

    p_resumen = sub.add_parser(
        "resumen",
        help="Muestra el resumen de lecturas de un archivo CSV",
    )
    p_resumen.add_argument("archivo", type=Path)
    p_resumen.add_argument("--sensor", default=None)
    p_resumen.add_argument(
        "--formato",
        choices=FORMATOS,
        default="texto",
    )
    p_resumen.add_argument(
        "--ventana",
        type=positivo,
        default=VENTANA_POR_DEFECTO,
    )

    return parser


def describir(args: argparse.Namespace) -> str:
    """Texto que imprime cada comando mientras la lógica está pendiente."""
    if args.comando == "validar":
        return f"validar {args.archivo}: pendiente (semana 5)"

    sensor = args.sensor if args.sensor is not None else "todos"
    return (
        f"resumen {args.archivo} · sensor={sensor} · "
        f"formato={args.formato} · ventana={args.ventana:g} s: "
        f"pendiente (semana 5)"
    )


def ejecutar(args: argparse.Namespace) -> int:
    """Corre el comando ya parseado y devuelve el código de salida."""
    if not args.archivo.is_file():
        print(
            f"error: el archivo no existe: {args.archivo}",
            file=sys.stderr,
        )
        return 1

    print(describir(args))
    return 0


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada: parsea argv (None = sys.argv[1:]) y ejecuta."""
    parser = construir_parser()
    args = parser.parse_args(argv)
    return ejecutar(args)


if __name__ == "__main__":
    sys.exit(main())
