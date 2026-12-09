"""py4e cap. 14: un robot móvil como objeto (estado + métodos)."""

import math

# Consumo supuesto para el ejercicio: 1 % de batería por metro recorrido.
CONSUMO_POR_METRO = 1.0


class RobotMovil:
    """Robot en el plano con posición (x, y) en metros y batería en %."""

    def __init__(
        self,
        nombre: str,
        x: float = 0.0,
        y: float = 0.0,
        bateria: float = 100.0,
    ) -> None:
        """Guarda el estado inicial.

        ValueError("nombre vacío") si nombre está vacío o solo tiene
        espacios. ValueError("batería fuera de rango") si bateria no
        está entre 0 y 100. Atributos: nombre (sin espacios a los
        lados), x, y, bateria y recorrido (lista vacía de distancias).
        """
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError("nombre vacío")
        if bateria < 0 or bateria > 100:
            raise ValueError("batería fuera de rango")

        self.nombre = nombre_limpio
        self.x = float(x)
        self.y = float(y)
        self.bateria = float(bateria)
        self.recorrido: list[float] = []

    def posicion(self) -> tuple[float, float]:
        """Devuelve (x, y)."""
        return (self.x, self.y)

    def mover(self, dx: float, dy: float) -> float:
        """Avanza (dx, dy), descuenta batería y devuelve la distancia.

        La distancia es la longitud del vector (dx, dy). Antes de mover,
        comprueba que alcance la batería: si no, ValueError("batería
        insuficiente") y el robot NO se mueve (estado sin cambios).
    """
        distancia = math.hypot(dx, dy)
        gasto = distancia * CONSUMO_POR_METRO

        if gasto > self.bateria:
            raise ValueError("batería insuficiente")

        self.x += dx
        self.y += dy
        self.bateria -= gasto
        self.recorrido.append(distancia)
        return distancia

    def distancia_total(self) -> float:
        """Suma de todas las distancias recorridas."""
        return float(sum(self.recorrido))

    def __str__(self) -> str:
        """Texto como 'R1 en (3.0, 4.0) con 95.0 % de batería'."""
        return (
            f"{self.nombre} en ({self.x:.1f}, {self.y:.1f}) "
            f"con {self.bateria:.1f} % de batería"
        )


if __name__ == "__main__":
    robot = RobotMovil("R1")
    robot.mover(3, 4)
    print(robot)
    print(f"Distancia total: {robot.distancia_total():.1f} m")
