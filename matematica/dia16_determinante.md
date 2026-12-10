# Día 16 · B1: El determinante (3Blue1Brown cap. 6)

## Practica este tema · El determinante

### Ejercicio 1 (directo)
* **Matriz:** $M = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$
* **Cálculo del determinante:**
  $$\det(M) = (2 \cdot 3) - (1 \cdot 1) = 6 - 1 = 5$$
* **¿Qué pasa con el área de un cuadrado de $1 \times 1$?**
  El área se multiplica por **5**, pasando de tener un área de $1$ a un área de **$5\text{ unidades}^2$** (mantiene su orientación porque el determinante es positivo).

---

### Ejercicio 2 (aplicado)
* **Matrices:** $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ y $B = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$
* **Cálculo de $\det(A)$ y $\det(B)$:**
  $$\det(A) = (0 \cdot 0) - (-1 \cdot 1) = 0 - (-1) = 1$$
  $$\det(B) = (2 \cdot 1) - (0 \cdot 0) = 2 - 0 = 2$$
* **Cálculo de $\det(B \cdot A)$ sin multiplicar las matrices:**
  Usando la propiedad $\det(M_1 \cdot M_2) = \det(M_1) \cdot \det(M_2)$:
  $$\det(B \cdot A) = \det(B) \cdot \det(A) = 2 \cdot 1 = 2$$
* **Comprobación con la matriz $B \cdot A = \begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$:**
  $$\det(B \cdot A) = (0 \cdot 0) - (-2 \cdot 1) = 0 - (-2) = 2$$
  *(Ambos métodos dan exactamente el mismo resultado: **2**).*

---

### Ejercicio 3 (IA)
* **Matriz de pesos:** $W = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$
* **Cálculo de $\det(W)$:**
  $$\det(W) = (1 \cdot 4) - (2 \cdot 2) = 4 - 4 = 0$$
* **Vector $x$ distinto de $(0, 0)$ tal que $W \cdot x = (0, 0)$:**
  Buscamos un vector $\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$ que cumpla $1x_1 + 2x_2 = 0$.
  Un vector válido es **$x = (-2, 1)$** (también sirve $(2, -1)$ o $(-4, 2)$).
  *Comprobación:*
  $$\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} -2 \\ 1 \end{bmatrix} = \begin{bmatrix} 1(-2) + 2(1) \\ 2(-2) + 4(1) \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$
* **¿Qué significa para la red que dos entradas distintas den la misma salida?**
  Significa que la transformación lineal **aplasta el espacio a una dimensión menor** (en este caso, sobre una sola recta) y **pierde información**. Al colapsar múltiples entradas hacia un mismo resultado, la operación **no es invertible** (no se puede reconstruir la entrada original a partir de la salida).

---

## Problemas D1–D4

### D1. Matriz de intercambio
* **Matriz:** $M = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$
* **Cálculo:**
  $$\det(M) = (0 \cdot 0) - (1 \cdot 1) = -1$$
* **¿Cambia el área?**
  **No**, el área no cambia porque el valor absoluto del determinante es $|-1| = 1$ (sigue multiplicando las áreas por 1).
* **¿Qué te dice el signo?**
  El signo **negativo** indica que el plano **"se da vuelta"**, es decir, se invierte la orientación del espacio (como mirarlo en un espejo).

---

### D2. Área del paralelogramo
* **Matriz:** $M = \begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix}$
* **Cálculo:**
  $$\det(M) = (3 \cdot 4) - (1 \cdot 2) = 12 - 2 = 10$$
* **¿Qué área tiene el paralelogramo que resulta?**
  Como el cuadrado unitario inicial tiene área $1$, el paralelogramo resultante tiene un área de **$10\text{ unidades}^2$**.

---

### D3. Cizalla (Shear)
* **Matriz:** $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$
* **¿Cuánto vale $\det(S)$?**
  $$\det(S) = (1 \cdot 1) - (1 \cdot 0) = 1 - 0 = 1$$
* **¿Y $\det(S^{10})$?**
  Aplicando la propiedad del producto de determinantes:
  $$\det(S^{10}) = (\det(S))^{10} = 1^{10} = 1$$
* **Explica por qué inclinar no cambia el área:**
  Porque una cizalla mantiene fija la **base** de la figura (en este caso, el vector $\hat{\imath} = (1, 0)$ no se mueve) y desplaza la parte superior de forma paralela a la base, manteniendo exactamente la misma **altura**. Como $\text{Área} = \text{base} \times \text{altura}$ y ninguna de las dos cambia, el área permanece constante.

---

### D4. Comprobación de multiplicación de determinantes
* **Matrices:** $A = \begin{bmatrix} 1 & -1 \\ 2 & 0 \end{bmatrix}$ y $B = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}$
* **Forma 1: Multiplicando los determinantes individuales**
  $$\det(A) = (1 \cdot 0) - (-1 \cdot 2) = 0 - (-2) = 2$$
  $$\det(B) = (3 \cdot 2) - (1 \cdot 1) = 6 - 1 = 5$$
  $$\det(A) \cdot \det(B) = 2 \cdot 5 = 10$$
* **Forma 2: Con la matriz producto $A \cdot B = \begin{bmatrix} 2 & -1 \\ 6 & 2 \end{bmatrix}$**
  $$\det(A \cdot B) = (2 \cdot 2) - (-1 \cdot 6) = 4 - (-6) = 10$$
* **Conclusión:** Ambas formas confirman que $\det(A \cdot B) = 10$.
