"""B2 · Usar el paquete robotkit desde otro archivo (tutorial 6.1 y 6.4)."""
from robotkit import unidades
from robotkit.transformaciones import aplicar_matriz, matriz_rotacion


def punto_en_mundo(
    punto_robot: tuple[float, float],
    angulo_grados: float
) -> tuple[float, float]:
    """Pasa un punto del marco del robot al del mundo, girándolo."""
    rot = matriz_rotacion(angulo_grados)
    return aplicar_matriz(rot, punto_robot)


def velocidad_lineal_rueda(rpm: float, radio_m: float) -> float:
    """Velocidad lineal (m/s) de una rueda: v = w·r."""
    if radio_m <= 0:
        raise ValueError("El radio debe ser positivo")
    omega = unidades.rpm_a_rad_s(rpm)
    return omega * radio_m


if __name__ == "__main__":
    print(punto_en_mundo((2.0, 0.0), 90))
    print(f"{velocidad_lineal_rueda(120, 0.05):.3f} m/s")
