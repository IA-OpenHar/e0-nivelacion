# Día 18 · B1 — Autoevaluación: determinante, inversa, rango y núcleo

## A · Determinante

### 1. Calcula `det([[4, 2], [1, 3]])`. ¿Qué le hace esa matriz al área de un cuadrado de 1 × 1?
* **Cálculo:** $\det = (4 \cdot 3) - (2 \cdot 1) = 12 - 2 = 10$
* **Respuesta:** El determinante es **10**. La matriz **multiplica por 10 el área** del cuadrado (pasa de área 1 a área 10).

### 2. Calcula `det([[2, 6], [1, 3]])`. ¿En qué se convierte el plano después de aplicarla?
* **Cálculo:** $\det = (2 \cdot 3) - (6 \cdot 1) = 6 - 6 = 0$
* **Respuesta:** El determinante es **0**. El plano pierde una dimensión y se aplasta por completo en **una línea recta** que pasa por el origen.

### 3. Si `det(A) = 3` y `det(B) = -2`, ¿cuánto vale `det(A·B)`? ¿Qué significa el signo?
* **Cálculo:** $\det(A \cdot B) = \det(A) \cdot \det(B) = 3 \cdot (-2) = -6$
* **Respuesta:** Vale **-6**. El signo negativo indica que la transformación **invierte la orientación** del espacio (como un reflejo en un espejo).

---

## B · Inversa

### 4. Escribe la inversa de `[[3, 1], [5, 2]]` y comprueba un producto.
* **Determinante:** $\det = (3 \cdot 2) - (1 \cdot 5) = 6 - 5 = 1$
* **Inversa ($M^{-1}$):** `[[2, -1], [-5, 3]]`
* **Comprobación ($M \cdot M^{-1} = I$):**
  * Fila 1: $(3 \cdot 2 + 1 \cdot (-5)) = 1$ y $(3 \cdot (-1) + 1 \cdot 3) = 0$
  * Fila 2: $(5 \cdot 2 + 2 \cdot (-5)) = 0$ y $(5 \cdot (-1) + 2 \cdot 3) = 1$
  * Resultado: `[[1, 0], [0, 1]]`

### 5. Resuelve `[[2, 1], [1, 1]] · x = (7, 4)` con la inversa. Comprueba tu `x`.
* **Determinante:** $\det = (2 \cdot 1) - (1 \cdot 1) = 1$
* **Inversa ($A^{-1}$):** `[[1, -1], [-1, 2]]`
* **Cálculo de $x = A^{-1} \cdot (7, 4)$:**
  * $x_1 = 1(7) + (-1)(4) = 7 - 4 = 3$
  * $x_2 = -1(7) + 2(4) = -7 + 8 = 1$
  * **Respuesta:** `x = (3, 1)`
* **Comprobación:** `[[2, 1], [1, 1]] · (3, 1) = (2·3 + 1·1, 1·3 + 1·1) = (7, 4)`

### 6. ¿Tiene inversa `[[6, 4], [3, 2]]`? Justifica en una línea.
* **Respuesta:** **No tiene inversa** porque su determinante es 0 ($\det = 6 \cdot 2 - 4 \cdot 3 = 0$), lo que colapsa el plano en una recta y hace imposible deshacer la transformación.

---

## C · Rango, espacio columna y núcleo

### 7. ¿Cuál es el rango de `M = [[3, 6], [1, 2]]`? Describe su espacio columna como una recta.
* **Rango:** **1** (la segunda columna `(6, 2)` es el doble de la primera `(3, 1)`, por lo que solo hay una columna linealmente independiente).
* **Espacio columna:** Es la recta formada por todos los múltiplos del vector `(3, 1)`, descrita por la ecuación **$y = \frac{1}{3}x$** (o $x = 3y$).

### 8. Encuentra un vector distinto de `(0, 0)` en el núcleo de `M` y comprueba que `M` lo manda a `(0, 0)`.
* **Planteamiento:** Buscamos $(x, y)$ tal que $3x + 6y = 0 \implies x = -2y$. Tomando $y = 1$, obtenemos $x = -2$.
* **Vector en el núcleo:** `(-2, 1)`
* **Comprobación:** `[[3, 6], [1, 2]] · (-2, 1) = (3(-2) + 6(1), 1(-2) + 2(1)) = (0, 0)`

### 9. ¿Está `(3, 1)` en el espacio columna de `M`? ¿Y `(1, 1)`?
* **`(3, 1)`:** **Sí está**, ya que es exactamente la primera columna de `M` ($1 \cdot (3, 1) + 0 \cdot (6, 2)$).
* **`(1, 1)`:** **No está**, porque no es múltiplo de `(3, 1)` (no cumple $y = \frac{1}{3}x$).

---

## D · Aplicado a robots e IA

### 10. Un robot pasa de coordenadas de su cámara a coordenadas del mundo con `M = [[0, -1], [1, 0]]` (giro de 90°). Un objeto está en `(2, 5)` en el mundo. ¿Dónde lo ve la cámara?
* **Inversa ($M^{-1}$ para ir de mundo a cámara):** `[[0, 1], [-1, 0]]` (giro de -90°, dado que $\det(M) = 1$).
* **Cálculo:** `[[0, 1], [-1, 0]] · (2, 5) = (0·2 + 1·5, -1·2 + 0·5) = (5, -2)`
* **Respuesta:** La cámara lo ve en **`(5, -2)`**.

### 11. `W = [[1, 2], [2, 4]]` recibe `x₁ = (1, 1)` y `x₂ = (3, 0)`. Calcula las salidas. ¿Qué es `x₁ - x₂` para `W`? ¿Se recupera la entrada?
* **Salidas:**
  * `W · x₁ = (1·1 + 2·1, 2·1 + 4·1) = (3, 6)`
  * `W · x₂ = (1·3 + 2·0, 2·3 + 4·0) = (3, 6)`
* **¿Qué es `x₁ - x₂` para `W`?:** `x₁ - x₂ = (1 - 3, 1 - 0) = (-2, 1)`. Al aplicar `W` da `(0, 0)`, por lo que **pertenece al núcleo de `W`**.
* **¿Se recupera la entrada?:** **No**, porque $\det(W) = 0$ (no existe inversa) y distintas entradas colapsan en la misma salida `(3, 6)`.

### 12. Un mapa se escala con `S = [[2, 0], [0, 0.5]]`. ¿Cuánto vale `det(S)`? ¿Cambia el área? Escribe `S⁻¹`.
* **Determinante:** $\det(S) = (2 \cdot 0.5) - (0 \cdot 0) = 1$
* **¿Cambia el área?:** **No cambia**, porque $\det(S) = 1$ (duplica el ancho y reduce a la mitad el alto, manteniendo el área constante).
* **Inversa ($S^{-1}$):** `[[0.5, 0], [0, 2]]`
