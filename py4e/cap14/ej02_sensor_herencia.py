"""py4e cap. 14: herencia con sensores (una clase base y una hija)."""


class Sensor:
    """Sensor genérico que guarda sus lecturas."""

    def __init__(self, nombre: str, unidad: str) -> None:
        """Atributos: nombre, unidad y lecturas (lista vacía)."""
        self.nombre = nombre
        self.unidad = unidad
        self.lecturas: list[float] = []

    def registrar(self, valor: float) -> None:
        """Agrega una lectura a la lista."""
        self.lecturas.append(float(valor))

    def promedio(self) -> float:
        """Promedio de las lecturas. ValueError("sin lecturas") si no hay."""
        if not self.lecturas:
            raise ValueError("sin lecturas")
        return sum(self.lecturas) / len(self.lecturas)


class SensorDistancia(Sensor):
    """Sensor de distancia en metros con un rango máximo."""

    def __init__(self, nombre: str, rango_max: float) -> None:
        """Usa super() con unidad 'm' y guarda el atributo rango_max.

        ValueError("rango_max debe ser mayor que cero") si rango_max <= 0.
        """
        if rango_max <= 0:
            raise ValueError("rango_max debe ser mayor que cero")
        super().__init__(nombre, "m")
        self.rango_max = float(rango_max)

    def registrar(self, valor: float) -> None:
        """Como Sensor.registrar, pero rechaza valores fuera de [0, rango_max].

        ValueError("fuera de rango") y la lectura no se guarda.
        """
        if valor < 0 or valor > self.rango_max:
            raise ValueError("fuera de rango")
        super().registrar(valor)

    def obstaculo_cerca(self, umbral: float) -> bool:
        """True si la ÚLTIMA lectura es menor que umbral.

        ValueError("sin lecturas") si no hay lecturas.
        """
        if not self.lecturas:
            raise ValueError("sin lecturas")
        return self.lecturas[-1] < umbral


if __name__ == "__main__":
    ultrasonido = SensorDistancia("HC-SR04", 4.0)
    for medida in (0.82, 0.79, 0.25):
        ultrasonido.registrar(medida)
    print(f"Promedio: {ultrasonido.promedio():.2f} {ultrasonido.unidad}")
    print(f"Obstáculo a menos de 0.3 m? {ultrasonido.obstaculo_cerca(0.3)}")
