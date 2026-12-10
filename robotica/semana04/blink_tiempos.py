"""Semana 4 de robótica: los tiempos del parpadeo (blink) de Arduino.

delay(t_on) con el LED en HIGH y delay(t_off) en LOW forman un ciclo.
"""


def _validar(t_on_ms: float, t_off_ms: float) -> None:
    """ValueError si algún tiempo es negativo o si los dos son cero."""
    if t_on_ms < 0 or t_off_ms < 0:
        raise ValueError("los tiempos no pueden ser negativos")
    if t_on_ms == 0 and t_off_ms == 0:
        raise ValueError("al menos un tiempo debe ser mayor que cero")


def periodo_ms(t_on_ms: float, t_off_ms: float) -> float:
    """Duración de un ciclo completo, en ms."""
    _validar(t_on_ms, t_off_ms)
    return float(t_on_ms + t_off_ms)


def frecuencia_hz(t_on_ms: float, t_off_ms: float) -> float:
    """Ciclos por segundo: 1000 / periodo_ms."""
    return 1000.0 / periodo_ms(t_on_ms, t_off_ms)


def ciclo_trabajo(t_on_ms: float, t_off_ms: float) -> float:
    """Fracción del periodo con el LED encendido (0 a 1)."""
    total = periodo_ms(t_on_ms, t_off_ms)
    return float(t_on_ms) / total


def corriente_promedio_ma(
    i_on_ma: float,
    t_on_ms: float,
    t_off_ms: float,
) -> float:
    """Corriente media en mA: i_on_ma x ciclo de trabajo.

    ValueError("i_on_ma no puede ser negativa") si i_on_ma < 0.
    """
    if i_on_ma < 0:
        raise ValueError("i_on_ma no puede ser negativa")
    return float(i_on_ma) * ciclo_trabajo(t_on_ms, t_off_ms)


if __name__ == "__main__":
    print(
        f"Blink 1000/1000: {frecuencia_hz(1000, 1000)} Hz, "
        f"{ciclo_trabajo(1000, 1000):.0%} encendido"
    )
    print(
        "Corriente media con 13.8 mA: "
        f"{corriente_promedio_ma(13.8, 1000, 1000):.1f} mA"
    )
