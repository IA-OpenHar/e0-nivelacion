# Día 15 · Autoevaluación de Matemática (Semana 3)

## A · Producto de dos matrices 2×2

### 1. `[[1, 2], [3, 4]] · [[0, 1], [1, 0]]`

* Fila 1 × Columna 1: (1 · 0) + (2 · 1) = 0 + 2 = 2
* Fila 1 × Columna 2: (1 · 1) + (2 · 0) = 1 + 0 = 1
* Fila 2 × Columna 1: (3 · 0) + (4 · 1) = 0 + 4 = 4
* Fila 2 × Columna 2: (3 · 1) + (4 · 0) = 3 + 0 = 3
* **Resultado:** `[[2, 1], [4, 3]]`

### 2. `[[2, 0], [0, 3]] · [[1, 4], [2, 1]]`

* Fila 1 × Columna 1: (2 · 1) + (0 · 2) = 2 + 0 = 2
* Fila 1 × Columna 2: (2 · 4) + (0 · 1) = 8 + 0 = 8
* Fila 2 × Columna 1: (0 · 1) + (3 · 2) = 0 + 6 = 6
* Fila 2 × Columna 2: (0 · 4) + (3 · 1) = 0 + 3 = 3
* **Resultado:** `[[2, 8], [6, 3]]`

### 3. `[[1, -1], [2, 0]] · [[3, 1], [1, 2]]`

* Fila 1 × Columna 1: (1 · 3) + (-1 · 1) = 3 - 1 = 2
* Fila 1 × Columna 2: (1 · 1) + (-1 · 2) = 1 - 2 = -1
* Fila 2 × Columna 1: (2 · 3) + (0 · 1) = 6 + 0 = 6
* Fila 2 × Columna 2: (2 · 1) + (0 · 2) = 2 + 0 = 2
* **Resultado:** `[[2, -1], [6, 2]]`

## B · Matriz por vector y composición

### 4. M = `[[2, 1], [1, 3]]`. Calcula M · (1, -2).

* Fila 1 × Vector: (2 · 1) + (1 · -2) = 2 - 2 = 0
* Fila 2 × Vector: (1 · 1) + (3 · -2) = 1 - 6 = -5
* **Resultado:** (0, -5)

### 5. A = `[[0, -1], [1, 0]]` gira 90° y B = `[[2, 0], [0, 1]]` estira el eje x. Escribe la matriz que aplica primero A y después B, y úsala con el vector (1, 1).

* **Notación:** "Primero A, después B" se escribe B · A.
* Cálculo de B · A = `[[2, 0], [0, 1]] · [[0, -1], [1, 0]]`:
  * Fila 1 × Columna 1: (2 · 0) + (0 · 1) = 0
  * Fila 1 × Columna 2: (2 · -1) + (0 · 0) = -2
  * Fila 2 × Columna 1: (0 · 0) + (1 · 1) = 1
  * Fila 2 × Columna 2: (0 · -1) + (1 · 0) = 0
  * **Matriz compuesta (B · A):** `[[0, -2], [1, 0]]`
* Aplicación al vector (1, 1):
  * Fila 1 × Vector: (0 · 1) + (-2 · 1) = -2
  * Fila 2 × Vector: (1 · 1) + (0 · 1) = 1
  * **Vector resultante:** (-2, 1)

### 6. Con las mismas A y B, calcula A · B. ¿Es igual a la matriz del problema 5? ¿Qué te dice eso?

* Cálculo de A · B = `[[0, -1], [1, 0]] · [[2, 0], [0, 1]]`:
  * Fila 1 × Columna 1: (0 · 2) + (-1 · 0) = 0
  * Fila 1 × Columna 2: (0 · 0) + (-1 · 1) = -1
  * Fila 2 × Columna 1: (1 · 2) + (0 · 0) = 2
  * Fila 2 × Columna 2: (1 · 0) + (0 · 1) = 0
  * **Resultado A · B:** `[[0, -1], [2, 0]]`
* **¿Es igual?:** No (`[[0, -1], [2, 0]]` ≠ `[[0, -2], [1, 0]]`).
* **Explicación:** La multiplicación de matrices no es conmutativa; el orden en que aplicas las transformaciones cambia el resultado final.

## C · Identidad, potencias y rotaciones

### 7. Calcula I · M con I = `[[1, 0], [0, 1]]` y M = `[[5, -2], [7, 1]]`. Explica el resultado en una línea.

* Fila 1 × Columna 1: (1 · 5) + (0 · 7) = 5
* Fila 1 × Columna 2: (1 · -2) + (0 · 1) = -2
* Fila 2 × Columna 1: (0 · 5) + (1 · 7) = 7
* Fila 2 × Columna 2: (0 · -2) + (1 · 1) = 1
* **Resultado:** `[[5, -2], [7, 1]]`
* **Explicación:** La matriz identidad funciona como el número 1 en la multiplicación normal, dejando intacta a la matriz original.

### 8. S = `[[1, 1], [0, 1]]` es una cizalla. Calcula S² y S³. ¿Qué patrón ves? ¿Cómo sería S¹⁰?

* Cálculo de S² = S · S = `[[1, 1], [0, 1]] · [[1, 1], [0, 1]]`:
  * Fila 1 × Columna 1: (1·1) + (1·0) = 1 | Fila 1 × Columna 2: (1·1) + (1·1) = 2
  * Fila 2 × Columna 1: (0·1) + (1·0) = 0 | Fila 2 × Columna 2: (0·1) + (1·1) = 1
  * **S²** = `[[1, 2], [0, 1]]`
* Cálculo de S³ = S² · S = `[[1, 2], [0, 1]] · [[1, 1], [0, 1]]`:
  * Fila 1 × Columna 1: (1·1) + (2·0) = 1 | Fila 1 × Columna 2: (1·1) + (2·1) = 3
  * Fila 2 × Columna 1: (0·1) + (1·0) = 0 | Fila 2 × Columna 2: (0·1) + (1·1) = 1
  * **S³** = `[[1, 3], [0, 1]]`
* **Patrón:** El elemento superior derecho es igual al exponente de la potencia (n), mientras los demás permanecen fijos.
* **S¹⁰** = `[[1, 10], [0, 1]]`

### 9. Sin calcular senos ni cosenos: girar 30° y después 60° es lo mismo que girar ¿cuántos grados? Escribe la matriz de ese giro.

* **Grados totales:** 30° + 60° = 90°
* **Matriz de giro (90° antihorario):** `[[0, -1], [1, 0]]`

## D · Aplicaciones

### 10. Un brazo está girado 90° respecto a la base del robot, y la base está girada 180° respecto al mundo. Un punto está en (2, 0) en el marco del brazo. ¿Dónde está en el mundo?

* **Giro total acumulado respecto al mundo:** 90° + 180° = 270° (equivalente a -90°).
* **Matriz de rotación 270°:** R₂₇₀ = `[[0, 1], [-1, 0]]` (o multiplicando R₁₈₀ · R₉₀ = `[[-1, 0], [0, -1]] · [[0, -1], [1, 0]]` = `[[0, 1], [-1, 0]]`).
* Multiplicación por el punto (2, 0):
  * Coordenada x: (0 · 2) + (1 · 0) = 0
  * Coordenada y: (-1 · 2) + (0 · 0) = -2
* **Posición en el mundo:** (0, -2)

### 11. Una red de dos capas lineales: primero W = `[[1, 0], [2, -1]]`, después V = `[[1, 1], [0, 1]]`. Calcula la salida para x = (3, 4) capa por capa. Después calcula la matriz única V · W y comprueba que da lo mismo.

* **Capa por capa:**
  * Paso 1 (h = W · x):
    * h₁ = (1 · 3) + (0 · 4) = 3
    * h₂ = (2 · 3) + (-1 · 4) = 6 - 4 = 2
    * Vector oculto h = (3, 2)
  * Paso 2 (y = V · h):
    * y₁ = (1 · 3) + (1 · 2) = 5
    * y₂ = (0 · 3) + (1 · 2) = 2
    * **Salida y:** (5, 2)
* **Con matriz única (M = V · W):**
  * V · W = `[[1, 1], [0, 1]] · [[1, 0], [2, -1]]`
  * Fila 1 × Columna 1: (1·1) + (1·2) = 3 | Fila 1 × Columna 2: (1·0) + (1·-1) = -1
  * Fila 2 × Columna 1: (0·1) + (1·2) = 2 | Fila 2 × Columna 2: (0·0) + (1·-1) = -1
  * **Matriz V · W:** `[[3, -1], [2, -1]]`
  * Comprobación (V · W) · x:
    * y₁ = (3 · 3) + (-1 · 4) = 9 - 4 = 5
    * y₂ = (2 · 3) + (-1 · 4) = 6 - 4 = 2
    * **Salida:** (5, 2) (Coincide exactamente).

### 12. Tienes que aplicar tres matrices 2×2 seguidas a 1000 vectores. Opción 1: aplicar las tres a cada vector. Opción 2: multiplicar primero las tres matrices entre sí y aplicar el resultado a cada vector. ¿Cuántas multiplicaciones hace cada opción?

* **Respuesta:** La opción 1 hace 12,000 multiplicaciones y la opción 2 hace 4,016 multiplicaciones.
* **Nota:** Multiplicar una matriz 2×2 por un vector de 2 elementos requiere 4 multiplicaciones escalares (2 filas × 2 productos). Multiplicar dos matrices 2×2 requiere 8 multiplicaciones escalares (4 celdas × 2 productos).
* **Opción 1:**
  * Por cada vector se hacen 3 productos matriz-vector: 3 × 4 = 12 multiplicaciones por vector.
  * Para 1000 vectores: 1000 × 12 = **12,000 multiplicaciones**.
* **Opción 2:**
  * Pre-multiplicar 3 matrices (dos productos matriz-matriz): 2 × 8 = 16 multiplicaciones.
  * Aplicar la matriz resultante a 1000 vectores: 1000 × 4 = 4,000 multiplicaciones.
  * Total: 16 + 4,000 = **4,016 multiplicaciones**.

**Puntaje: 12 / 12**

**Observación:** Ningún ejercicio falló. Se practicó el producto fila por columna, la no conmutatividad del producto matricial A · B ≠ B · A, potencias de cizallas, composición de rotaciones y la ventaja computacional de pre-multiplicar matrices antes de aplicarlas a múltiples vectores.
