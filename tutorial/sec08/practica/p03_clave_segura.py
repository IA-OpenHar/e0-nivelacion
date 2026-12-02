"""B3 · Práctica 3: leer una clave obligatoria de una configuración."""


def valor_de_config(config: dict[str, str], clave: str) -> str:
    """Devuelve config[clave]; si falta, ValueError que nombra la clave."""
    try:
        return config[clave]
    except KeyError as err:
        raise ValueError(
            f"Falta la clave obligatoria '{clave}' en config"
        ) from err


if __name__ == "__main__":
    print(valor_de_config({"modelo": "robot-1"}, "modelo"))
