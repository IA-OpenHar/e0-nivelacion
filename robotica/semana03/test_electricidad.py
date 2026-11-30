"""Pruebas de electricidad. Ejecutar: python test_electricidad.py"""
import math

from electricidad import (RHO_COBRE, area_circular, carga_de_electrones,
                          corriente, electrones_por_segundo,
                          resistencia_cable, voltaje)


def test_carga_y_corriente() -> None:
    assert math.isclose(carga_de_electrones(10**19), 1.602176634)
    assert carga_de_electrones(0) == 0.0
    assert math.isclose(corriente(2, 4), 0.5)
    assert math.isclose(electrones_por_segundo(1), 6.2415e18, rel_tol=1e-4)
    # El signo solo indica el sentido: la tasa usa |I|.
    assert math.isclose(electrones_por_segundo(-1), electrones_por_segundo(1))


def test_voltaje() -> None:
    assert math.isclose(voltaje(36, 3), 12.0)
    # Una pila de 1.5 V entrega 1.5 J por cada coulomb.
    assert math.isclose(voltaje(1.5, 1), 1.5)


def test_resistencia() -> None:
    area = area_circular(0.001)
    assert math.isclose(area, 7.853982e-7, rel_tol=1e-6)
    assert math.isclose(resistencia_cable(RHO_COBRE, 10, area), 0.21390,
                        rel_tol=1e-4)
    # El doble de largo, el doble de resistencia.
    assert math.isclose(resistencia_cable(RHO_COBRE, 20, area),
                        2 * resistencia_cable(RHO_COBRE, 10, area))
    # El doble de diámetro, la cuarta parte.
    assert math.isclose(
        resistencia_cable(RHO_COBRE, 10, area_circular(0.002)),
        resistencia_cable(RHO_COBRE, 10, area) / 4)
    # Un cable de longitud 0 no tiene resistencia.
    assert math.isclose(resistencia_cable(RHO_COBRE, 0, area), 0.0,
                        abs_tol=1e-12)


def test_entradas_invalidas() -> None:
    casos = [lambda: carga_de_electrones(-1),
             lambda: carga_de_electrones(1.5),
             lambda: carga_de_electrones(True),
             lambda: corriente(2, 0),
             lambda: corriente(2, -1),
             lambda: voltaje(10, 0),
             lambda: area_circular(0),
             lambda: area_circular(-0.001),
             lambda: resistencia_cable(RHO_COBRE, -1, 1e-6),
             lambda: resistencia_cable(RHO_COBRE, 1, 0)]
    for caso in casos:
        try:
            caso()
        except ValueError:
            continue
        raise AssertionError("Debió lanzar ValueError")


if __name__ == "__main__":
    test_carga_y_corriente()
    test_voltaje()
    test_resistencia()
    test_entradas_invalidas()
    print("OK: 4 pruebas de electricidad")
