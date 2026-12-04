"""Cierre de la semana 3 de robótica: comparar lo medido con lo calculado.

Circuito e0-circ01-led-resistencia: pila de 9 V, resistencia y LED rojo.
"""
import math

V_PILA = 9.0                 # V
V_LED_ROJO = 2.0             # V, caída típica de un LED rojo
R_LED = 390.0                # Ω
TOLERANCIA_KIRCHHOFF = 0.05  # V


def _positivo(valor: float, nombre: str) -> None:
    """ValueError si valor no es un número finito mayor que cero."""
    if (isinstance(valor, bool) or not isinstance(valor, (int, float))
            or not math.isfinite(valor) or valor <= 0):
        raise ValueError(f"{nombre} debe ser un número positivo")


def corriente_serie(
    v_fuente: float,
    v_led: float,
    resistencia: float,
) -> float:
    """Corriente (A) del lazo fuente-resistencia-LED.

    I = (v_fuente - v_led) / resistencia. ValueError si alguna
    entrada no es positiva o si v_led >= v_fuente ("el LED no
    enciende").
    """
    _positivo(v_fuente, "v_fuente")
    _positivo(v_led, "v_led")
    _positivo(resistencia, "resistencia")
    if v_led >= v_fuente:
        raise ValueError("el LED no enciende")
    return (v_fuente - v_led) / resistencia


def comprobar_kirchhoff(
    v_fuente: float,
    caidas: list[float],
    tolerancia: float = TOLERANCIA_KIRCHHOFF,
) -> bool:
    """True si la suma de caídas se aleja de v_fuente a lo más tolerancia V.

    Ley de voltajes de Kirchhoff en un lazo: lo que entrega la fuente
    se reparte entre los componentes. ValueError si v_fuente no es
    positivo, si tolerancia es negativa o si caidas está vacía.
    """
    _positivo(v_fuente, "v_fuente")
    if tolerancia < 0:
        raise ValueError("tolerancia no puede ser negativa")
    if not caidas:
        raise ValueError("caidas no puede estar vacía")
    return abs(sum(caidas) - v_fuente) <= tolerancia


def error_porcentual(medido: float, teorico: float) -> float:
    """Error relativo en %: |medido - teorico| / |teorico| * 100.

    ValueError si teorico es 0 ("teorico no puede ser cero").
    """
    if teorico == 0:
        raise ValueError("teorico no puede ser cero")
    return abs(medido - teorico) / abs(teorico) * 100.0


if __name__ == "__main__":
    i = corriente_serie(V_PILA, V_LED_ROJO, R_LED)
    print(f"Corriente calculada: {i * 1000:.1f} mA")
    caidas = [V_PILA - V_LED_ROJO, V_LED_ROJO]
    print(f"Kirchhoff con 7.0 V + 2.0 V: "
          f"{comprobar_kirchhoff(V_PILA, caidas)}")
    print(f"Error de 18.2 mA vs 17.9 mA: {error_porcentual(18.2, 17.9):.2f} %")
