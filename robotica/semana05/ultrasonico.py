"""Sensor ultrasónico HC-SR04: del eco a la distancia (semana 5).

El Arduino manda un pulso de 10 µs por TRIG y mide con pulseIn cuánto
dura el pulso alto de ECHO: es el tiempo de ida y vuelta del sonido.
Aquí se hace la cuenta y el filtrado, separados del hardware para
poder probarlos sin la placa.
"""
import math

# 343 m/s a 20 °C expresado en cm/µs: así la duración de pulseIn
# (en µs) da centímetros sin conversiones intermedias.
VELOCIDAD_SONIDO_CM_US = 0.0343
# Rango de la hoja de datos del HC-SR04.
DISTANCIA_MIN_CM = 2.0
DISTANCIA_MAX_CM = 400.0


def velocidad_sonido_cm_us(temperatura_c: float) -> float:
    """Velocidad del sonido en el aire, en cm/µs.

    Aproximación lineal v = 331.3 + 0.606·T (m/s), dividida entre
    10 000 para pasar a cm/µs. A 20 °C da 0.034342.
    ValueError("temperatura bajo el cero absoluto") si T < -273.15.
    """
    if temperatura_c < -273.15:
        raise ValueError("temperatura bajo el cero absoluto")
    return (331.3 + 0.606 * temperatura_c) / 10000


def duracion_a_distancia_cm(
    duracion_us: float,
    velocidad_cm_us: float = VELOCIDAD_SONIDO_CM_US,
) -> float:
    """Distancia al objeto: duración · velocidad / 2.

    Se divide entre 2 porque el eco va y vuelve.
    ValueError("duración negativa") si duracion_us < 0.
    ValueError("velocidad debe ser mayor que cero") si velocidad <= 0.
    """
    if duracion_us < 0:
        raise ValueError("duración negativa")
    if velocidad_cm_us <= 0:
        raise ValueError("velocidad debe ser mayor que cero")
    return duracion_us * velocidad_cm_us / 2


def distancia_a_duracion_us(
    distancia_cm: float,
    velocidad_cm_us: float = VELOCIDAD_SONIDO_CM_US,
) -> float:
    """Duración del eco esperada para una distancia (la inversa).

    Sirve para elegir el tiempo máximo de espera de pulseIn.
    ValueError("distancia negativa") si distancia_cm < 0.
    ValueError("velocidad debe ser mayor que cero") si velocidad <= 0.
    """
    if distancia_cm < 0:
        raise ValueError("distancia negativa")
    if velocidad_cm_us <= 0:
        raise ValueError("velocidad debe ser mayor que cero")
    return 2 * distancia_cm / velocidad_cm_us


def en_rango(distancia_cm: float) -> bool:
    """True si la distancia está entre 2 y 400 cm, bordes incluidos."""
    return DISTANCIA_MIN_CM <= distancia_cm <= DISTANCIA_MAX_CM


def mediana(valores: list[float]) -> float:
    """Valor del medio de la lista ordenada (promedio de los dos del
    medio si la cantidad es par). No modifica la lista original.

    ValueError("sin lecturas") si la lista está vacía.
    """
    if not valores:
        raise ValueError("sin lecturas")
    ordenados = sorted(valores)
    mitad = len(ordenados) // 2
    if len(ordenados) % 2 == 1:
        return ordenados[mitad]
    return (ordenados[mitad - 1] + ordenados[mitad]) / 2


def distancia_filtrada(duraciones_us: list[float]) -> float | None:
    """Distancia en cm a partir de varias mediciones de pulseIn.

    - Descarta las duraciones 0: pulseIn devuelve 0 si se acaba el
      tiempo de espera sin eco.
    - Convierte el resto con duracion_a_distancia_cm y descarta las
      que quedan fuera de en_rango.
    - Devuelve la mediana de las que quedan, o None si no queda
      ninguna.
    ValueError("duración negativa") si alguna duración es negativa.
    """
    distancias = []
    for duracion in duraciones_us:
        if duracion < 0:
            raise ValueError("duración negativa")
        if duracion == 0:
            continue
        distancia = duracion_a_distancia_cm(duracion)
        if en_rango(distancia):
            distancias.append(distancia)
    if not distancias:
        return None
    return mediana(distancias)


if __name__ == "__main__":
    print(duracion_a_distancia_cm(1000))
    print(math.ceil(distancia_a_duracion_us(DISTANCIA_MAX_CM)))
