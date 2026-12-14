"""Semana 5 de robótica: PWM con analogWrite en el Arduino UNO.

analogWrite(pin, valor) recibe 0 a 255: 0 es siempre apagado y 255
siempre encendido. Solo funciona en los pines 3, 5, 6, 9, 10 y 11.
"""

PWM_MAX = 255
ADC_MAX = 1023
PINES_PWM = (3, 5, 6, 9, 10, 11)


def _valor_pwm(valor: int) -> None:
    """ValueError("valor fuera de rango") si no es int de 0 a 255."""
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError("valor fuera de rango")
    if valor < 0 or valor > PWM_MAX:
        raise ValueError("valor fuera de rango")


def ciclo_a_valor(ciclo_pct: float) -> int:
    """Valor de analogWrite para un ciclo de trabajo en %, redondeado.

    ValueError("ciclo fuera de rango") si ciclo_pct < 0 o > 100.
    """
    if isinstance(ciclo_pct, bool) or not isinstance(ciclo_pct, (int, float)):
        raise ValueError("ciclo fuera de rango")
    if ciclo_pct < 0 or ciclo_pct > 100:
        raise ValueError("ciclo fuera de rango")
    return round(ciclo_pct * PWM_MAX / 100)


def valor_a_ciclo(valor: int) -> float:
    """Ciclo de trabajo en % para un valor de analogWrite."""
    _valor_pwm(valor)
    return valor * 100 / PWM_MAX


def voltaje_promedio(valor: int, vcc: float = 5.0) -> float:
    """Voltaje promedio del pin: vcc · valor / 255."""
    _valor_pwm(valor)
    return vcc * valor / PWM_MAX


def lectura_a_pwm(lectura: int) -> int:
    """Pasa una lectura de analogRead (0–1023) a analogWrite (0–255).

    Igual que map(lectura, 0, 1023, 0, 255): lectura · 255 // 1023.
    ValueError("lectura fuera de rango") si no es int de 0 a 1023.
    """
    if isinstance(lectura, bool) or not isinstance(lectura, int):
        raise ValueError("lectura fuera de rango")
    if lectura < 0 or lectura > ADC_MAX:
        raise ValueError("lectura fuera de rango")
    return lectura * PWM_MAX // ADC_MAX


def es_pin_pwm(pin: int) -> bool:
    """True si el pin del UNO acepta analogWrite (tiene la marca ~)."""
    if isinstance(pin, bool) or not isinstance(pin, int):
        return False
    return pin in PINES_PWM


if __name__ == "__main__":
    print(ciclo_a_valor(50), round(voltaje_promedio(128), 3))
    print(lectura_a_pwm(512), es_pin_pwm(8), es_pin_pwm(9))
