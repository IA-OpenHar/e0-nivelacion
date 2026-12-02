"""B3 · Práctica 1: validar una edad escrita por el usuario."""

EDAD_MAXIMA = 130


def validar_edad(texto: str) -> int:
    """Convierte 'texto' a una edad entre 0 y EDAD_MAXIMA."""
    limpio = texto.strip()
    # Solo dígitos ASCII 0-9 (con '-' opcional): rechaza "1_0", "+5", "٥".
    digitos = limpio.removeprefix("-")
    if not (digitos.isascii() and digitos.isdigit()):
        raise ValueError("La edad debe ser un número entero")

    edad = int(limpio)

    if edad < 0 or edad > EDAD_MAXIMA:
        raise ValueError(f"La edad debe estar entre 0 y {EDAD_MAXIMA}")

    return edad


if __name__ == "__main__":
    print(validar_edad("25"))
