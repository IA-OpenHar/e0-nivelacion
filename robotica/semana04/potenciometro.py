"""Semana 4 de robótica: leer un potenciómetro con analogRead.

El ADC del Arduino UNO tiene 10 bits: convierte 0 V a 5 V en un
entero de 0 a 1023.
"""

import math

ADC_MAX = 1023
VREF = 5.0


def lectura_a_voltaje(lectura: int, vref: float = VREF) -> float:
    """Voltaje en el pin para una lectura de analogRead.

    voltaje = lectura * vref / ADC_MAX.
    ValueError("lectura fuera de rango") si lectura no es un int de
    0 a ADC_MAX (un bool tampoco vale, aunque True == 1).
    """
    if isinstance(lectura, bool) or not isinstance(lectura, int):
        raise ValueError("lectura fuera de rango")
    if lectura < 0 or lectura > ADC_MAX:
        raise ValueError("lectura fuera de rango")

    return lectura * vref / ADC_MAX


def voltaje_a_lectura(voltaje: float, vref: float = VREF) -> int:
    """Lectura que daría analogRead para un voltaje (redondeada).

    lectura = round(voltaje * ADC_MAX / vref).
    ValueError("voltaje fuera de rango") si voltaje < 0 o > vref.
    """
    if not math.isfinite(voltaje) or voltaje < 0 or voltaje > vref:
        raise ValueError("voltaje fuera de rango")

    return round(voltaje * ADC_MAX / vref)


def mapear(
    x: int, de_min: int, de_max: int, a_min: int, a_max: int
) -> int:
    """Igual que map() de Arduino: aritmética entera.

    (x - de_min) * (a_max - a_min) / (de_max - de_min) + a_min, con la
    división truncada hacia cero, como en C (no como // de Python).
    ValueError("rango de entrada vacío") si de_min == de_max.
    """
    if de_min == de_max:
        raise ValueError("rango de entrada vacío")

    numerador = (x - de_min) * (a_max - a_min)
    denominador = de_max - de_min
    return int(numerador / denominador) + a_min


def resolucion_mv(vref: float = VREF) -> float:
    """Milivoltios que separan dos lecturas seguidas: vref / ADC_MAX."""
    return (vref / ADC_MAX) * 1000


if __name__ == "__main__":
    print(lectura_a_voltaje(512))
    print(mapear(512, 0, 1023, 0, 100))
    print(round(resolucion_mv(), 3))
