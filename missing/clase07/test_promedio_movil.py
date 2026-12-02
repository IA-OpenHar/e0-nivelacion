import math

import pytest

from promedio_movil import promedio_movil


def test_promedio_movil():
    r = promedio_movil([1.0, 2.0, 3.0, 4.0, 5.0], 2)
    assert len(r) == 4
    assert all(math.isclose(a, b) for a, b in zip(r, [1.5, 2.5, 3.5, 4.5]))
    assert promedio_movil([2.0, 4.0], 2) == [3.0]
    assert promedio_movil([7.0], 1) == [7.0]


def test_promedio_movil_bordes():
    assert promedio_movil([1.0, 2.0], 3) == []
    with pytest.raises(ValueError):
        promedio_movil([1.0], 0)


if __name__ == "__main__":
    test_promedio_movil()
    test_promedio_movil_bordes()
    print("Todas las pruebas pasan")
