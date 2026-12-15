"""Semana 5 de robótica: servomotor por ángulo con la librería Servo.

Un servo no usa el PWM de analogWrite: recibe un pulso de unos 0.5 a
2.4 ms cada 20 ms (50 Hz), y el ancho del pulso fija el ángulo.
"""

MIN_US = 544
MAX_US = 2400
PERIODO_US = 20_000
ADC_MAX = 1023


def angulo_a_pulso_us(
    angulo: int, min_us: int = MIN_US, max_us: int = MAX_US
) -> int:
    """Ancho de pulso en µs para un ángulo, con aritmética entera.

    Fuera de 0–180 el ángulo se recorta (un servo de 180° no tiene
    adónde ir más allá). Luego:
    min_us + angulo · (max_us − min_us) // 180.
    ValueError("min_us debe ser menor que max_us") si min_us >= max_us.
    """
    if min_us >= max_us:
        raise ValueError("min_us debe ser menor que max_us")

    angulo_recortado = max(0, min(180, angulo))
    return min_us + angulo_recortado * (max_us - min_us) // 180


def pulso_a_angulo(
    pulso_us: float, min_us: int = MIN_US, max_us: int = MAX_US
) -> float:
    """Ángulo (float) que corresponde a un ancho de pulso.

    ValueError("pulso fuera de rango") si pulso_us < min_us o > max_us.
    """
    if min_us >= max_us:
        raise ValueError("min_us debe ser menor que max_us")

    if pulso_us < min_us or pulso_us > max_us:
        raise ValueError("pulso fuera de rango")

    return (pulso_us - min_us) * 180 / (max_us - min_us)


def ciclo_trabajo_servo(pulso_us: float) -> float:
    """Porcentaje del periodo de 20 ms que el pulso pasa en alto."""
    if pulso_us < 0 or pulso_us > PERIODO_US:
        raise ValueError("pulso fuera de rango")

    return (pulso_us / PERIODO_US) * 100


def lectura_a_angulo(lectura: int) -> int:
    """map(lectura, 0, 1023, 0, 180) para mover el servo con la perilla.

    ValueError("lectura fuera de rango") si no es int de 0 a 1023
    (un bool tampoco vale).
    """
    if isinstance(lectura, bool) or not isinstance(lectura, int):
        raise ValueError("lectura fuera de rango")

    if lectura < 0 or lectura > ADC_MAX:
        raise ValueError("lectura fuera de rango")

    return lectura * 180 // ADC_MAX


if __name__ == "__main__":
    print(angulo_a_pulso_us(90), round(ciclo_trabajo_servo(1472), 2))
    print(lectura_a_angulo(512))
