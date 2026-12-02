"""B4 · Resistencias en serie y en paralelo, y divisor de voltaje."""


def _validar(resistencias: list[float]) -> None:
    """ValueError si la lista está vacía o alguna R es <= 0."""
    if not resistencias or any(r <= 0 for r in resistencias):
        raise ValueError("Las resistencias deben ser positivas y no vacías")


def resistencia_serie(resistencias: list[float]) -> float:
    """En serie: R = R1 + R2 + ..."""
    _validar(resistencias)
    return float(sum(resistencias))


def resistencia_paralelo(resistencias: list[float]) -> float:
    """En paralelo: 1/R = 1/R1 + 1/R2 + ..."""
    _validar(resistencias)
    return 1.0 / sum(1.0 / r for r in resistencias)


def divisor_voltaje(v_entrada: float, r1: float, r2: float) -> float:
    """Voltaje sobre r2 en un divisor: Vout = Vin · R2 / (R1 + R2)."""
    _validar([r1, r2])
    return v_entrada * r2 / (r1 + r2)


def corrientes_paralelo(
    voltaje: float, resistencias: list[float]
) -> list[float]:
    """Corriente por cada rama en paralelo: I = V / R (mismo V en todas)."""
    _validar(resistencias)
    return [voltaje / r for r in resistencias]


if __name__ == "__main__":
    print(f"Serie 100+220+330: {resistencia_serie([100, 220, 330]):.0f} Ω")
    print(f"100 || 220: {resistencia_paralelo([100, 220]):.2f} Ω")
    print(f"Divisor 5 V con 10k y 10k: {divisor_voltaje(5, 1e4, 1e4)} V")
