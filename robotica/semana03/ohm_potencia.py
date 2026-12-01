"""B4 · Ley de Ohm y potencia eléctrica (V = I·R, P = V·I)."""


def _positivo(valor: float, nombre: str) -> None:
    """ValueError si valor <= 0. Sugerencia: reutilízala en cada función."""
    if valor <= 0:
        raise ValueError(f"{nombre} debe ser mayor que cero")


def corriente_ohm(voltaje: float, resistencia: float) -> float:
    """Corriente (A): I = V / R."""
    _positivo(voltaje, "voltaje")
    _positivo(resistencia, "resistencia")
    return voltaje / resistencia


def voltaje_ohm(corriente: float, resistencia: float) -> float:
    """Voltaje (V): V = I · R."""
    _positivo(corriente, "corriente")
    _positivo(resistencia, "resistencia")
    return corriente * resistencia


def resistencia_ohm(voltaje: float, corriente: float) -> float:
    """Resistencia (Ω): R = V / I."""
    _positivo(voltaje, "voltaje")
    _positivo(corriente, "corriente")
    return voltaje / corriente


def potencia(voltaje: float, corriente: float) -> float:
    """Potencia (W): P = V · I."""
    _positivo(voltaje, "voltaje")
    _positivo(corriente, "corriente")
    return voltaje * corriente


def potencia_en_resistencia(corriente: float, resistencia: float) -> float:
    """Potencia disipada (W): P = I² · R."""
    _positivo(corriente, "corriente")
    _positivo(resistencia, "resistencia")
    return (corriente ** 2) * resistencia


def resistencia_para_led(
    v_fuente: float, v_led: float, i_led: float
) -> float:
    """Resistencia en serie (Ω) para un LED: R = (Vf - Vled) / I."""
    _positivo(v_fuente, "v_fuente")
    _positivo(v_led, "v_led")
    _positivo(i_led, "i_led")
    if v_fuente <= v_led:
        raise ValueError("v_fuente debe ser mayor que v_led")
    return (v_fuente - v_led) / i_led


def energia_wh(potencia_w: float, horas: float) -> float:
    """Energía (Wh): E = P · t."""
    _positivo(potencia_w, "potencia_w")
    _positivo(horas, "horas")
    return potencia_w * horas


if __name__ == "__main__":
    print(f"9 V en 450 Ω: {corriente_ohm(9, 450) * 1000:.1f} mA")
    print(f"LED rojo a 5 V: {resistencia_para_led(5, 2.0, 0.02):.0f} Ω")
    print(f"Motor 12 V y 2 A: {potencia(12, 2):.0f} W")
