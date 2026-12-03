# Día 14 · B1: Multiplicación de matrices como composición

## 1. Cálculo de S·R y R·S
Dadas las matrices:
* `R = [[0, -1], [1, 0]]` (rotación de 90°)
* `S = [[1, 1], [0, 1]]` (cizalla)

### Cálculo de S·R (primero rotar con R, después cizallar con S)
* **Columna 1 de R:** `(0, 1)`. Aplicando `S`: `0·(1, 0) + 1·(1, 1) = (1, 1)`.
* **Columna 2 de R:** `(-1, 0)`. Aplicando `S`: `-1·(1, 0) + 0·(1, 1) = (-1, 0)`.
* **Resultado:** `S·R = [[1, -1], [1, 0]]`

### Cálculo de R·S (primero cizallar con S, después rotar con R)
* **Columna 1 de S:** `(1, 0)`. Aplicando `R`: `1·(0, 1) + 0·(-1, 0) = (0, 1)`.
* **Columna 2 de S:** `(1, 1)`. Aplicando `R`: `1·(0, 1) + 1·(-1, 0) = (-1, 1)`.
* **Resultado:** `R·S = [[0, -1], [1, 1]]`

**¿Son iguales?**  
No, porque la multiplicación de matrices no es conmutativa; el orden en que aplicas las transformaciones cambia el resultado final.

---

## 2. Aplicación paso a paso al vector v = (1, 2)

### Paso a paso
1. **Primero R:** `R·(1, 2) = 1·(0, 1) + 2·(-1, 0) = (-2, 1)`
2. **Después S:** `S·(-2, 1) = -2·(1, 0) + 1·(1, 1) = (-1, 1)`

### Comprobación con (S·R)·v
* `(S·R)·(1, 2) = 1·(1, 1) + 2·(-1, 0) = (-1, 1)`
* **Conclusión:** Da exactamente el mismo vector `(-1, 1)`.

---

## 3. Cálculo de B·A con las matrices del ejemplo
Usando `A = [[2, 0], [1, 3]]` y `B = [[1, 4], [0, -1]]`:

* **Entrada fila 1, columna 1:** `1·2 + 4·1 = 6`
* **Entrada fila 1, columna 2:** `1·0 + 4·3 = 12`
* **Entrada fila 2, columna 1:** `0·2 + (-1)·1 = -1`
* **Entrada fila 2, columna 2:** `0·0 + (-1)·3 = -3`
* **Resultado:** `B·A = [[6, 12], [-1, -3]]`

**¿Coincide con A·B = [[2, 8], [1, 1]]?**  
No coincide, porque el orden de multiplicación altera el producto (`A·B ≠ B·A`).

---

## 4. Potencias de R: R·R y R·R·R·R

### Cálculo de R·R
* **Columna 1:** `R·(0, 1) = (-1, 0)`
* **Columna 2:** `R·(-1, 0) = (0, -1)`
* **Resultado:** `R·R = [[-1, 0], [0, -1]]`
* **Giro que representa:** Una rotación de **180°** (media vuelta; invierte el sentido de todos los vectores).

### Cálculo de R·R·R·R = (R·R)·(R·R)
* **Columna 1:** `(R·R)·(-1, 0) = (1, 0)`
* **Columna 2:** `(R·R)·(0, -1) = (0, 1)`
* **Resultado:** `R·R·R·R = [[1, 0], [0, 1]]` (matriz identidad)
* **Giro que representa:** Una rotación de **360°** (una vuelta completa, dejando todo en su posición original).

---

## 5. Propiedad asociativa sin calcular
Porque la composición de transformaciones es asociativa: aplicar `C`, luego `B` y al final `A` produce el mismo resultado sin importar cómo se agrupen los pasos intermedios.

---

## 6. Robótica: marcos de referencia
* **Matriz única que hace todo el camino:** Como se aplican dos rotaciones sucesivas de 90° (`R` y luego `R`), la matriz compuesta es `R·R = [[-1, 0], [0, -1]]` (una rotación total de 180°).
* **Posición del punto (1, 0) en el mundo:** `[[-1, 0], [0, -1]] · (1, 0) = (-1, 0)`. En el mundo, el punto está en `(-1, 0)`.

---

## Frontera de hoy · B1: ¿Cuántas multiplicaciones hiciste en el ejemplo 2×2?

### Paso 1: Regla general (definición estándar)
Para multiplicar dos matrices cuadradas de tamaño `n×n`, la matriz resultante tiene `n²` entradas y cada entrada requiere `n` multiplicaciones. En total se hacen `n × n² = n³` multiplicaciones.

### Paso 2: Aplicación al ejemplo 2×2 (`n = 2`)
* **Cantidad de entradas en la matriz resultado (`A·B`):** `2 × 2 = 4` entradas.
* **Multiplicaciones necesarias por cada entrada:** `2` multiplicaciones.
* **Cálculo total:** `2³ = 2 × 2 × 2 = 8` multiplicaciones.

### Paso 3: Desglose de las 8 multiplicaciones
Con `A = [[2, 0], [1, 3]]` y `B = [[1, 4], [0, -1]]`:
1. **Fila 1, columna 1:** `2·1 + 0·0` → 2 multiplicaciones (`2·1` y `0·0`)
2. **Fila 1, columna 2:** `2·4 + 0·(-1)` → 2 multiplicaciones (`2·4` y `0·(-1)`)
3. **Fila 2, columna 1:** `1·1 + 3·0` → 2 multiplicaciones (`1·1` y `3·0`)
4. **Fila 2, columna 2:** `1·4 + 3·(-1)` → 2 multiplicaciones (`1·4` y `3·(-1)`)

**Respuesta final:** Hice **8 multiplicaciones** en total.
