# Día 17: Inversa, espacio columna y núcleo

## Problema 1: Rango de matrices 2x2
* **`[[1, 2], [2, 4]]` -> Rango 1:** Sus dos columnas son proporcionales (`(2, 4) = 2 * (1, 2)`), por lo que colapsan todo el espacio 2D en una sola recta.
* **`[[2, 1], [1, 3]]` -> Rango 2:** Sus columnas son linealmente independientes (no apuntan en la misma dirección, `det = 5 != 0`), por lo que cubren todo el plano 2D.
* **`[[0, 0], [0, 0]]` -> Rango 0:** Es la matriz nula que manda todos los vectores al origen `(0, 0)`, dejando un espacio de 0 dimensiones (un solo punto).

## Problema 2: Inversa de la cizalla S = [[1, 1], [0, 1]] sin fórmula
* **Razonamiento:** La cizalla `S` deja fijo el eje horizontal (`(1, 0)`) y empuja el vector vertical `(0, 1)` una unidad hacia la derecha hasta `(1, 1)`. Para deshacer ese movimiento hay que empujarlo una unidad hacia la izquierda, llevando `(0, 1)` a `(-1, 1)`.
* **Matriz inversa:** `S^-1 = [[1, -1], [0, 1]]`
* **Comprobación (`S * S^-1 = I`):**
  * Primera columna: `S * (1, 0) = 1*(1, 0) + 0*(1, 1) = (1, 0)`
  * Segunda columna: `S * (-1, 1) = -1*(1, 0) + 1*(1, 1) = (-1 + 1, 0 + 1) = (0, 1)`
  * Resultado: `[[1, 0], [0, 1]] = I`

## Problema 3: ¿Por qué [[1, 2], [2, 4]] no tiene inversa?
1. **Por el determinante:** Su determinante es `det = (1 * 4) - (2 * 2) = 4 - 4 = 0`. Al colapsar el área a cero, la transformación destruye información y no se puede revertir.
2. **Por el núcleo:** Su núcleo no es trivial (contiene toda la recta `x + 2y = 0`, infinitos vectores distintos de `(0, 0)` que van a parar al origen). Como múltiples entradas producen la misma salida `(0, 0)`, es imposible saber qué entrada original había antes de aplicar la matriz.
