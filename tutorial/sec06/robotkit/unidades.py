"""Conversiones de unidades (vienen de robotica/semana01/01_unidades.py).

01_unidades.py no se puede importar: un nombre de módulo que empieza con
un dígito no es un identificador válido. Aquí viven con un nombre válido.
"""
import math


def kmh_a_ms(v_kmh: float) -> float:
    """Convierte velocidad de km/h a m/s."""
    return v_kmh / 3.6


def rpm_a_rad_s(rpm: float) -> float:
    """Convierte velocidad angular de rpm a rad/s."""
    return rpm * (2.0 * math.pi) / 60.0


def mm_a_m(mm: float) -> float:
    """Convierte milímetros a metros."""
    return mm / 1000.0
