# Día 21: Autovectores y autovalores

## Practica este tema · autovectores y autovalores

### Ejercicio 1 (directo)
**Enunciado:** Halla autovalores y autovectores de $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$. Comprueba cada uno con $A \cdot v$.

**Paso 1: Ecuación característica $\det(A - \lambda I) = 0$**
$$\det\begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix} = 0$$
$$(4 - \lambda)(3 - \lambda) - (1)(2) = 0$$
$$\lambda^2 - 7\lambda + 10 = 0$$
$$(\lambda - 5)(\lambda - 2) = 0$$

* **Autovalores:** $\lambda_1 = 5$ y $\lambda_2 = 2$

**Paso 2: Autovector para $\lambda_1 = 5$**
$$(A - 5I)v = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

De la primera fila: $-x + y = 0 \implies y = x$. Tomando $x = 1$:
* **Autovector:** $v_1 = (1, 1)$
* **Comprobación:** $A \cdot v_1 = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix} = 5 \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ (Correcto)

**Paso 3: Autovector para $\lambda_2 = 2$**
$$(A - 2I)v = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

De la primera fila: $2x + y = 0 \implies y = -2x$. Tomando $x = 1$:
* **Autovector:** $v_2 = (1, -2)$
* **Comprobación:** $A \cdot v_2 = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} \begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2 \\ -4 \end{bmatrix} = 2 \begin{bmatrix} 1 \\ -2 \end{bmatrix}$ (Correcto)

---

### Ejercicio 2 (aplicado)
**Enunciado:** Explica con tus palabras por qué el giro de 90°, $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, no tiene autovectores reales. ¿Qué ecuación lo muestra?

* **Explicación:** Un autovector es una dirección que permanece sobre su misma recta al aplicar la matriz (solo se estira, se encoge o invierte su sentido). Al rotar cualquier vector real no nulo 90°, siempre cambia hacia una recta perpendicular a la original, por lo que ningún vector real conserva su dirección.
* **Ecuación que lo muestra:**
  $$\det\begin{bmatrix} -\lambda & -1 \\ 1 & -\lambda \end{bmatrix} = \lambda^2 + 1 = 0$$
  La ecuación $\lambda^2 + 1 = 0$ ($\lambda^2 = -1$) no tiene soluciones reales (sus raíces son complejas: $\lambda = \pm i$), lo que demuestra que no existen autovectores reales.

---

### Ejercicio 3 (robótica y datos)
**Enunciado:** Lecturas de dos sensores tienen covarianza $\Sigma = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Halla sus autovalores y autovectores. ¿En qué dirección varían más los datos? Comprueba que la suma de autovalores es la traza y el producto, el determinante.

**Paso 1: Autovalores**
$$\det\begin{bmatrix} 2 - \lambda & 1 \\ 1 & 2 - \lambda \end{bmatrix} = 0$$
$$(2 - \lambda)^2 - 1 = 0 \implies \lambda^2 - 4\lambda + 3 = 0 \implies (\lambda - 3)(\lambda - 1) = 0$$

* **Autovalores:** $\lambda_1 = 3$ y $\lambda_2 = 1$

**Paso 2: Autovectores**
* Para $\lambda_1 = 3$: $\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies y = x \implies v_1 = (1, 1)$
* Para $\lambda_2 = 1$: $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies y = -x \implies v_2 = (1, -1)$

**Paso 3: Dirección de mayor variación**
* Los datos varían más en la dirección del autovector asociado al mayor autovalor ($\lambda_1 = 3$), es decir, en la dirección **$v_1 = (1, 1)$** (diagonal principal).

**Paso 4: Comprobación con traza y determinante**
* **Suma vs. Traza:** $\lambda_1 + \lambda_2 = 3 + 1 = 4$ y $\text{tr}(\Sigma) = 2 + 2 = 4$. (Coinciden)
* **Producto vs. Determinante:** $\lambda_1 \cdot \lambda_2 = 3 \cdot 1 = 3$ y $\det(\Sigma) = (2)(2) - (1)(1) = 3$. (Coinciden)

---

## Problemas para el archivo del día

### Problema 1
**Enunciado:** Halla autovalores y autovectores de $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. ¿Qué le pasa a un vector cuyo autovalor es negativo?

**Paso 1: Autovalores**
$$\det\begin{bmatrix} 1 - \lambda & 2 \\ 2 & 1 - \lambda \end{bmatrix} = 0$$
$$(1 - \lambda)^2 - 4 = 0 \implies \lambda^2 - 2\lambda - 3 = 0 \implies (\lambda - 3)(\lambda + 1) = 0$$

* **Autovalores:** $\lambda_1 = 3$ y $\lambda_2 = -1$

**Paso 2: Autovectores**
* Para $\lambda_1 = 3$: $\begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies y = x \implies v_1 = (1, 1)$
* Para $\lambda_2 = -1$: $\begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies y = -x \implies v_2 = (1, -1)$

**¿Qué le pasa a un vector cuyo autovalor es negativo?**
* Permanece sobre su misma recta, pero **invierte su sentido** (apunta en dirección opuesta, girando 180°) y escala su magnitud según $|\lambda|$. En este caso ($\lambda_2 = -1$), $v_2 = (1, -1)$ conserva su longitud pero se invierte hacia $(-1, 1)$.

---

### Problema 2
**Enunciado:** El cizallamiento $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ tiene un solo autovalor. ¿Cuál es y cuáles son sus autovectores?

**Paso 1: Autovalor**
$$\det\begin{bmatrix} 1 - \lambda & 1 \\ 0 & 1 - \lambda \end{bmatrix} = (1 - \lambda)^2 = 0$$

* **Autovalor único:** $\lambda = 1$ (multiplicidad algebraica 2)

**Paso 2: Autovectores**
$$(S - 1I)v = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

De la primera fila: $0x + 1y = 0 \implies y = 0$, mientras que $x$ puede ser cualquier número real ($x \neq 0$).
* **Autovectores:** Todos los múltiplos no nulos de **$v = (1, 0)$**, es decir, vectores de la forma **$(x, 0)$ con $x \neq 0$** (el eje $X$ sin el origen).

---

### Problema 3
**Enunciado:** Con $A = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ y $v = (2, -1) = (1, 0) + (1, -1)$, calcula $A \cdot v$ y $A^2 \cdot v$ usando los autovalores, sin multiplicar matrices. Luego compruébalo multiplicando.

**Datos previos:**
* $u_1 = (1, 0)$ es autovector de $A$ con $\lambda_1 = 3$.
* $u_2 = (1, -1)$ es autovector de $A$ con $\lambda_2 = 2$.
* $v = u_1 + u_2$.

**Paso 1: Cálculo usando autovalores (sin multiplicar matrices)**
* **Para $A \cdot v$:**
  $$A \cdot v = A(u_1 + u_2) = \lambda_1 u_1 + \lambda_2 u_2 = 3(1, 0) + 2(1, -1) = (3, 0) + (2, -2) = (5, -2)$$
* **Para $A^2 \cdot v$:**
  $$A^2 \cdot v = A^2(u_1 + u_2) = \lambda_1^2 u_1 + \lambda_2^2 u_2 = 3^2(1, 0) + 2^2(1, -1) = 9(1, 0) + 4(1, -1) = (13, -4)$$

**Paso 2: Comprobación multiplicando matrices**
* **Para $A \cdot v$:**
  $$A \cdot v = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} 2 \\ -1 \end{bmatrix} = \begin{bmatrix} 3(2) + 1(-1) \\ 0(2) + 2(-1) \end{bmatrix} = \begin{bmatrix} 5 \\ -2 \end{bmatrix}$$
* **Para $A^2 \cdot v$:**
  $$A^2 \cdot v = A(A \cdot v) = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} 5 \\ -2 \end{bmatrix} = \begin{bmatrix} 3(5) + 1(-2) \\ 0(5) + 2(-2) \end{bmatrix} = \begin{bmatrix} 13 \\ -4 \end{bmatrix}$$
