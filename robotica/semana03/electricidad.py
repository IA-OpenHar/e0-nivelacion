"""B4 · Electricidad básica: carga, corriente, voltaje y resistencia.

Criterio de signos:
- carga y corriente admiten signo (indica el sentido del flujo).
- electrones_por_segundo trabaja con la magnitud |I| para dar una tasa >= 0.
- n (electrones) debe ser un entero no negativo.
"""
import math

CARGA_ELECTRON = 1.602176634e-19  # C, valor exacto del SI desde 2019
RHO_COBRE = 1.68e-8  # Ohm·m, resistividad del cobre a 20 °C


def _validar_positivo(valor: float, nombre: str) -> None:
    """Lanza ValueError si el parámetro es menor o igual a cero."""
    if valor <= 0:
        raise ValueError(f"{nombre} debe ser mayor que 0")


def carga_de_electrones(n: int) -> float:
    """Carga total (C) de n electrones, en valor absoluto: n·e."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("El número de electrones debe ser un entero")
    if n < 0:
        raise ValueError("El número de electrones no puede ser negativo")
    return n * CARGA_ELECTRON


def corriente(carga: float, tiempo: float) -> float:
    """Corriente (A) cuando 'carga' coulombs pasan en 'tiempo' segundos."""
    _validar_positivo(tiempo, "tiempo")
    return carga / tiempo


def electrones_por_segundo(corriente_a: float) -> float:
    """Cantidad de electrones por segundo para una corriente dada (en |I|)."""
    return abs(corriente_a) / CARGA_ELECTRON


def voltaje(energia: float, carga: float) -> float:
    """Voltaje (V): energía por unidad de carga, V = W / q."""
    _validar_positivo(carga, "carga")
    return energia / carga


def area_circular(diametro: float) -> float:
    """Área (m²) de la sección de un cable de 'diametro' metros."""
    _validar_positivo(diametro, "diametro")
    return math.pi * (diametro ** 2) / 4


def resistencia_cable(rho: float, longitud: float, area: float) -> float:
    """Resistencia (Ohm) de un cable: R = rho·L / A."""
    _validar_positivo(rho, "rho")
    if longitud < 0:
        raise ValueError("La longitud no puede ser negativa")
    _validar_positivo(area, "area")
    return rho * longitud / area


if __name__ == "__main__":
    print(f"2 C en 4 s: {corriente(2, 4):.2f} A")
    print(f"1 A = {electrones_por_segundo(1):.3e} electrones/s")
    print(f"36 J con 3 C -> {voltaje(36, 3):.1f} V")
    area = area_circular(0.001)
    res = resistencia_cable(RHO_COBRE, 10, area)
    print(f"Cobre 10 m, 1 mm: {res:.4f} Ohm")
