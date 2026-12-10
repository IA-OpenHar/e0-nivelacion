"""Semana 4 de robótica: leer un pulsador con INPUT_PULLUP.

Con INPUT_PULLUP el pin lee 1 (HIGH) suelto y 0 (LOW) apretado.
"""

SUELTO = 1
APRETADO = 0


def _validar(muestras: list[int]) -> None:
    """ValueError("muestra inválida") si alguna muestra no es 0 ni 1."""
    for muestra in muestras:
        if muestra not in (SUELTO, APRETADO) or isinstance(muestra, bool):
            raise ValueError("muestra inválida")


def contar_pulsaciones(muestras: list[int]) -> int:
    """Cuántas veces el pin pasa de SUELTO (1) a APRETADO (0).

    Cuenta flancos de bajada, no muestras en 0: mantener el botón
    apretado cuenta una sola vez.
    """
    _validar(muestras)
    pulsaciones = 0
    for anterior, actual in zip(muestras, muestras[1:]):
        if anterior == SUELTO and actual == APRETADO:
            pulsaciones += 1
    return pulsaciones


def estado_estable(muestras: list[int], n: int) -> int | None:
    """Antirrebote: el estado si las últimas n muestras coinciden; si no, None.

    ValueError("n debe ser al menos 1") si n < 1. Con menos de n
    muestras devuelve None.
    """
    if n < 1:
        raise ValueError("n debe ser al menos 1")
    _validar(muestras)
    if len(muestras) < n:
        return None
    ultimas = muestras[-n:]
    primera = ultimas[0]
    if all(muestra == primera for muestra in ultimas):
        return primera
    return None


if __name__ == "__main__":
    print(contar_pulsaciones([1, 1, 0, 0, 1, 0, 1]))
    print(estado_estable([1, 0, 1, 0, 0, 0], 3))
