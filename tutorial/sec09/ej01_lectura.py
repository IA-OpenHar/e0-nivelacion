"""Tutorial de Python sec. 9 + dataclasses: una lectura de sensor inmutable."""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Lectura:
    """Una lectura de sensor: tiempo en s, nombre del sensor y valor.

    frozen=True: una lectura medida no se corrige a mano después.
    """

    tiempo_s: float
    sensor: str
    valor: float

    def __post_init__(self) -> None:
        """Valida los campos justo después del __init__ generado.

        ValueError("tiempo_s negativo"), ValueError("sensor vacío") o
        ValueError("valor no es un número finito").
        """
        if self.tiempo_s < 0:
            raise ValueError("tiempo_s negativo")
        if not self.sensor or not self.sensor.strip():
            raise ValueError("sensor vacío")
        if not math.isfinite(self.valor):
            raise ValueError("valor no es un número finito")

    def es_reciente(self, ahora_s: float, ventana_s: float) -> bool:
        """True si la lectura tiene de 0 a ventana_s segundos de antigüedad."""
        return 0 <= (ahora_s - self.tiempo_s) <= ventana_s


def desde_fila(fila: dict[str, str]) -> Lectura:
    """Crea una Lectura desde un diccionario de texto (como csv.DictReader).

    Si falta una columna o tiempo_s o valor no se pueden convertir con
    float(): ValueError("fila inválida"). Los demás errores los da
    __post_init__ (por ejemplo "tiempo_s negativo").
    """
    try:
        tiempo = float(fila["tiempo_s"])
        sensor = fila["sensor"]
        valor = float(fila["valor"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("fila inválida") from exc

    return Lectura(tiempo, sensor, valor)


def ordenar_por_tiempo(lecturas: list[Lectura]) -> list[Lectura]:
    """Lista nueva ordenada por tiempo_s; la original no cambia."""
    return sorted(lecturas, key=lambda lectura: lectura.tiempo_s)


if __name__ == "__main__":
    a = Lectura(0.5, "ldr", 512)
    print(a)
    print(a == Lectura(0.5, "ldr", 512))
