import math

GRAVEDAD = 9.81  # Aceleración de la gravedad en m/s²


def kmh_a_ms(v_kmh: float) -> float:
    """Convierte velocidad de km/h a m/s."""
    return v_kmh / 3.6


def rpm_a_rad_s(rpm: float) -> float:
    """Convierte velocidad angular de rpm a rad/s."""
    return rpm * (2 * math.pi / 60)


def grados_a_radianes(grados: float) -> float:
    """Convierte ángulos de grados a radianes."""
    return grados * (math.pi / 180)


def kgcm_a_nm(torque_kgcm: float) -> float:
    """Convierte torque de kg·cm a N·m."""
    return torque_kgcm * GRAVEDAD / 100


# --- Pruebas de validación ---
if __name__ == "__main__":
    print(f"36 km/h a m/s: {kmh_a_ms(36)}")  # Esperado: 10.0
    print(f"60 rpm a rad/s: {rpm_a_rad_s(60)}")  # Esperado: 6.283185...
    print(f"180° a radianes: {grados_a_radianes(180)}")  # Esperado: 3.14159...
    print(f"1.8 kg·cm a N·m: {kgcm_a_nm(1.8)}")  # Esperado: 0.17658

    # Tests de validación contra valores de referencia
    assert math.isclose(kmh_a_ms(36), 10.0), "Error en kmh_a_ms"
    assert math.isclose(rpm_a_rad_s(60), 2 * math.pi), "Error en rpm_a_rad_s"
    assert math.isclose(
        grados_a_radianes(180), math.radians(180)
    ), "Error en la conversión"
    assert math.isclose(kgcm_a_nm(1.8), 0.17658), "Error en kgcm_a_nm"
    print("Validación exitosa: las cuatro conversiones coinciden "
          "con los valores de referencia")
