"""Módulo de reporte del proyecto lecturas (semana 5).

Filtra lecturas válidas y las resume por sensor. La CLI lo conecta
mañana, junto con las pruebas del comando resumen.
"""
import json

from lectura_csv import Lectura


def filtrar(
    lecturas: list[Lectura],
    sensor: str | None = None,
    ventana_s: float | None = None,
) -> list[Lectura]:
    """Lecturas del sensor pedido y dentro de la ventana, en su orden.

    - sensor None: todos los sensores.
    - ventana_s None: sin límite de tiempo. Si no, se quedan las que
      cumplen tiempo_s >= (tiempo máximo de TODAS las lecturas) - ventana_s.
    ValueError("ventana debe ser mayor que cero") si ventana_s <= 0.
    Con lecturas vacía devuelve [].
    """
    if ventana_s is not None and ventana_s <= 0:
        raise ValueError("ventana debe ser mayor que cero")

    if not lecturas:
        return []

    resultado = list(lecturas)
    if sensor is not None:
        resultado = [lec for lec in resultado if lec.sensor == sensor]

    if ventana_s is not None:
        tiempo_max = max(lec.tiempo_s for lec in lecturas)
        limite = tiempo_max - ventana_s
        resultado = [lec for lec in resultado if lec.tiempo_s >= limite]

    return resultado


def resumir(lecturas: list[Lectura]) -> dict[str, dict[str, float]]:
    """Resumen por sensor, con las claves ordenadas alfabéticamente.

    Para cada sensor: {"conteo", "minimo", "maximo", "promedio"}.
    conteo es int; los demás, float. Con lecturas vacía devuelve {}.
    """
    if not lecturas:
        return {}

    grupos: dict[str, list[float]] = {}
    for lec in lecturas:
        grupos.setdefault(lec.sensor, []).append(lec.valor)

    resumen: dict[str, dict[str, float]] = {}
    for sensor, valores in sorted(grupos.items()):
        conteo = len(valores)
        minimo = float(min(valores))
        maximo = float(max(valores))
        promedio = float(sum(valores) / conteo)
        resumen[sensor] = {
            "conteo": conteo,
            "minimo": minimo,
            "maximo": maximo,
            "promedio": promedio,
        }

    return resumen


def formatear_texto(resumen: dict[str, dict[str, float]]) -> str:
    """Una línea por sensor, unidas con "\\n":

    "ldr: 2 lecturas · mín 498 · máx 512 · promedio 505"
    Números con formato :g. Con resumen vacío: "sin lecturas".
    """
    if not resumen:
        return "sin lecturas"

    lineas = []
    for sensor, stats in resumen.items():
        linea = (
            f"{sensor}: {stats['conteo']:g} lecturas · "
            f"mín {stats['minimo']:g} · "
            f"máx {stats['maximo']:g} · "
            f"promedio {stats['promedio']:g}"
        )
        lineas.append(linea)

    return "\n".join(lineas)


def formatear_json(resumen: dict[str, dict[str, float]]) -> str:
    """El resumen como JSON con indent=2 y ensure_ascii=False."""
    return json.dumps(resumen, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    ejemplo = [Lectura(0.5, "ldr", 512.0), Lectura(1.0, "ldr", 498.0)]
    print(formatear_texto(resumir(ejemplo)))
