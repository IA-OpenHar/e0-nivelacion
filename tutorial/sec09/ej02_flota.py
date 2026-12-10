"""Tutorial de Python 9.3.5: variables de clase y variables de instancia."""


class Robot:
    """Robot de una flota. Cuenta cuántos robots se crearon en total."""

    # Variable de CLASE: una sola, compartida por todos los robots.
    total_creados = 0

    def __init__(self, nombre: str) -> None:
        """Guarda el nombre, crea su lista de tareas y suma 1 al total.

        Atributos de instancia: nombre y tareas (lista vacía, propia de
        cada robot). Suma 1 a Robot.total_creados.
        """
        self.nombre = nombre
        self.tareas: list[str] = []
        Robot.total_creados += 1

    def asignar(self, tarea: str) -> int:
        """Agrega la tarea y devuelve cuántas tareas tiene este robot.

        ValueError("tarea vacía") si tarea está vacía o solo tiene espacios.
        """
        tarea_limpia = tarea.strip()
        if not tarea_limpia:
            raise ValueError("tarea vacía")
        self.tareas.append(tarea_limpia)
        return len(self.tareas)

    def __repr__(self) -> str:
        """Texto como Robot('R1', 2 tareas)."""
        return f"Robot({self.nombre!r}, {len(self.tareas)} tareas)"


def robot_menos_ocupado(flota: list[Robot]) -> Robot:
    """El robot con menos tareas; si empatan, el primero de la lista.

    ValueError("flota vacía") si la lista está vacía.
    """
    if not flota:
        raise ValueError("flota vacía")
    return min(flota, key=lambda robot: len(robot.tareas))


if __name__ == "__main__":
    robots = [Robot("R1"), Robot("R2")]
    robots[0].asignar("limpiar")
    print(robots, Robot.total_creados)
    print(robot_menos_ocupado(robots))
