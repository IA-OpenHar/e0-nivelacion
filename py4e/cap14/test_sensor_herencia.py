"""Pruebas de Sensor y SensorDistancia (Día 16)."""
import math

import pytest

from ej02_sensor_herencia import Sensor, SensorDistancia


def test_sensor_generico():
    ldr = Sensor("LDR", "lux")
    for valor in (500, 510, 490):
        ldr.registrar(valor)
    assert math.isclose(ldr.promedio(), 500.0)
    assert ldr.unidad == "lux"


def test_sensor_sin_lecturas():
    with pytest.raises(ValueError, match="sin lecturas"):
        Sensor("LDR", "lux").promedio()


def test_hija_hereda_de_la_base():
    ultrasonido = SensorDistancia("HC-SR04", 4.0)
    assert isinstance(ultrasonido, Sensor)
    assert ultrasonido.unidad == "m"
    assert ultrasonido.lecturas == []


@pytest.mark.parametrize("valor", [-0.1, 4.01, 10])
def test_fuera_de_rango_no_se_guarda(valor):
    ultrasonido = SensorDistancia("HC-SR04", 4.0)
    with pytest.raises(ValueError, match="fuera de rango"):
        ultrasonido.registrar(valor)
    assert ultrasonido.lecturas == []


def test_rango_invalido():
    with pytest.raises(ValueError, match="mayor que cero"):
        SensorDistancia("HC-SR04", 0)


def test_promedio_y_obstaculo():
    ultrasonido = SensorDistancia("HC-SR04", 4.0)
    for medida in (0.82, 0.79, 0.25):
        ultrasonido.registrar(medida)
    assert math.isclose(ultrasonido.promedio(), 0.62)
    assert ultrasonido.obstaculo_cerca(0.3)
    assert not ultrasonido.obstaculo_cerca(0.2)


def test_obstaculo_sin_lecturas():
    with pytest.raises(ValueError, match="sin lecturas"):
        SensorDistancia("HC-SR04", 4.0).obstaculo_cerca(0.3)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
