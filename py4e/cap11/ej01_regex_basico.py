"""py4e cap. 11: expresiones regulares sobre el mbox del curso."""
import re

# Sin < ni ; en los extremos: el capítulo refina \S+@\S+ por esa razón.
PATRON_CORREO = r"[a-zA-Z0-9]\S*@\S*[a-zA-Z]"


def lineas_que_coinciden(lineas: list[str], patron: str) -> int:
    """Cuántas líneas contienen el patrón (como grep -c).

    Usa re.search en cada línea. ValueError("patrón inválido") si el
    patrón no compila (re.error).
    """
    try:
        compilado = re.compile(patron)
    except re.error as exc:
        raise ValueError("patrón inválido") from exc

    return sum(1 for linea in lineas if compilado.search(linea))


def extraer_correos(texto: str) -> list[str]:
    """Todas las direcciones de texto, en orden, con PATRON_CORREO."""
    return re.findall(PATRON_CORREO, texto)


def confianzas(lineas: list[str]) -> list[float]:
    """Los números de las líneas que empiezan con X-DSPAM-Confidence:.

    Patrón con grupo: ^X-DSPAM-Confidence: ([0-9.]+)
    """
    resultados = []
    for linea in lineas:
        coincidencia = re.search(r"^X-DSPAM-Confidence: ([0-9.]+)", linea)
        if coincidencia:
            resultados.append(float(coincidencia.group(1)))
    return resultados


def promedio_revisiones(lineas: list[str]) -> int:
    """Promedio entero de los números de "New Revision: NNNNN".

    Ejercicio 2 del capítulo: int(suma / cantidad).
    ValueError("sin revisiones") si no hay ninguna línea así.
    """
    numeros = []
    for linea in lineas:
        coincidencia = re.search(r"^New Revision: ([0-9]+)", linea)
        if coincidencia:
            numeros.append(int(coincidencia.group(1)))

    if not numeros:
        raise ValueError("sin revisiones")

    return int(sum(numeros) / len(numeros))


if __name__ == "__main__":
    with open("../cap07/datos/mbox-short.txt", encoding="utf-8") as f:
        texto = f.read()
    print(lineas_que_coinciden(texto.splitlines(), "^From:"))
    print(promedio_revisiones(texto.splitlines()))
