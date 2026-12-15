# Día 20 · B1: Cambio de base (3B1B Cap. 13)

## Datos base del tema
* **Vectores base de Jennifer:** $b_1 = (2, 1)$ y $b_2 = (-1, 1)$
* **Matriz de cambio de base (de Jennifer a nosotros):**
$$A = \begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix}$$
* **Matriz inversa (de nosotros a Jennifer, con $\det(A) = 3$):**
$$A^{-1} = \frac{1}{3} \begin{pmatrix} 1 & 1 \\ -1 & 2 \end{pmatrix}$$

---

## Practica este tema · Cambio de base

### Ejercicio 1 (directo)
**Enunciado:** Jennifer dice $(1, 1)$. ¿Qué decimos nosotros?

**Paso a paso:**
1. Para traducir de las coordenadas de Jennifer a las nuestras, multiplicamos la matriz $A$ por su vector $(1, 1)$:
$$A \cdot \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \end{pmatrix}$$
2. Realizamos la combinación lineal de las columnas de $A$:
   * Primera coordenada: $(2 \cdot 1) + (-1 \cdot 1) = 2 - 1 = 1$
   * Segunda coordenada: $(1 \cdot 1) + (1 \cdot 1) = 1 + 1 = 2$

**Respuesta:** Nosotros decimos **$(1, 2)$**.

---

### Ejercicio 2 (aplicado)
**Enunciado:** Nosotros decimos $(0, 3)$. ¿Qué dice Jennifer? Comprueba tu respuesta.

**Paso a paso:**
1. Para traducir de nuestras coordenadas a las de Jennifer, multiplicamos la matriz inversa $A^{-1}$ por nuestro vector $(0, 3)$:
$$A^{-1} \cdot \begin{pmatrix} 0 \\ 3 \end{pmatrix} = \frac{1}{3} \begin{pmatrix} 1 & 1 \\ -1 & 2 \end{pmatrix} \begin{pmatrix} 0 \\ 3 \end{pmatrix}$$
2. Calculamos el producto matricial antes de dividir entre 3:
   * Primera coordenada: $(1 \cdot 0) + (1 \cdot 3) = 0 + 3 = 3$
   * Segunda coordenada: $(-1 \cdot 0) + (2 \cdot 3) = 0 + 6 = 6$
3. Dividimos cada resultado por el determinante ($\det(A) = 3$):
$$\frac{1}{3} \begin{pmatrix} 3 \\ 6 \end{pmatrix} = \begin{pmatrix} 3/3 \\ 6/3 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \end{pmatrix}$$
4. **Comprobación:** Traducimos el resultado $(1, 2)$ de vuelta a nuestros ejes usando $A$:
$$A \cdot \begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 2(1) - 1(2) \\ 1(1) + 1(2) \end{pmatrix} = \begin{pmatrix} 0 \\ 3 \end{pmatrix}$$

**Respuesta:** Jennifer dice **$(1, 2)$**.

---

### Ejercicio 3 (robótica)
**Enunciado:** Un robot está girado $90^\circ$: su "adelante" es $b_1 = (0, 1)$ del mundo y su "izquierda" es $b_2 = (-1, 0)$. Su cámara ve un objeto en $(2, 0)$, dos metros adelante. ¿Dónde está en el mundo? Y un punto del mundo en $(3, 1)$, ¿dónde lo ve el robot?

**Paso a paso:**
1. **Construimos la matriz $R$ del robot (de robot a mundo):**
$$R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$$
2. **Primera pregunta (De robot a mundo):** El robot ve el objeto en $(2, 0)$. Multiplicamos $R$ por $(2, 0)$:
$$R \cdot \begin{pmatrix} 2 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 2 \\ 0 \end{pmatrix} = \begin{pmatrix} 0(2) - 1(0) \\ 1(2) + 0(0) \end{pmatrix} = \begin{pmatrix} 0 \\ 2 \end{pmatrix}$$
3. **Segunda pregunta (De mundo a robot):** Calculamos la inversa $R^{-1}$. Como es una rotación de $90^\circ$ en sentido antihorario, su inversa es una rotación de $-90^\circ$ (equivalente a la transpuesta $R^T$):
$$R^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$
Multiplicamos $R^{-1}$ por el punto del mundo $(3, 1)$:
$$R^{-1} \cdot \begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 0(3) + 1(1) \\ -1(3) + 0(1) \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

**Respuesta:**
* En el mundo, el objeto está en **$(0, 2)$**.
* El robot ve el punto $(3, 1)$ en **$(1, -3)$** (1 metro adelante y 3 metros a su derecha).

---

## Problemas para el archivo del día

### Problema 1
**Enunciado:** Calcula $A^{-1} \cdot M \cdot A$ con $A = [[2, -1], [1, 1]]$ y el giro de $90^\circ$ $M = [[0, -1], [1, 0]]$. Ese es el giro en el idioma de Jennifer.

**Paso a paso:**
1. **Primero calculamos $M \cdot A$** (de derecha a izquierda):
$$M \cdot A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix}$$
   * Fila 1, Columna 1: $(0 \cdot 2) + (-1 \cdot 1) = -1$
   * Fila 1, Columna 2: $(0 \cdot -1) + (-1 \cdot 1) = -1$
   * Fila 2, Columna 1: $(1 \cdot 2) + (0 \cdot 1) = 2$
   * Fila 2, Columna 2: $(1 \cdot -1) + (0 \cdot 1) = -1$
$$M \cdot A = \begin{pmatrix} -1 & -1 \\ 2 & -1 \end{pmatrix}$$
2. **Ahora multiplicamos $A^{-1}$ por el resultado $(M \cdot A)$:**
$$A^{-1} \cdot (M \cdot A) = \frac{1}{3} \begin{pmatrix} 1 & 1 \\ -1 & 2 \end{pmatrix} \begin{pmatrix} -1 & -1 \\ 2 & -1 \end{pmatrix}$$
   * Fila 1, Columna 1: $(1 \cdot -1) + (1 \cdot 2) = -1 + 2 = 1$
   * Fila 1, Columna 2: $(1 \cdot -1) + (1 \cdot -1) = -1 - 1 = -2$
   * Fila 2, Columna 1: $(-1 \cdot -1) + (2 \cdot 2) = 1 + 4 = 5$
   * Fila 2, Columna 2: $(-1 \cdot -1) + (2 \cdot -1) = 1 - 2 = -1$
3. **Aplicamos el factor $\frac{1}{3}$:**
$$A^{-1} \cdot M \cdot A = \frac{1}{3} \begin{pmatrix} 1 & -2 \\ 5 & -1 \end{pmatrix} = \begin{pmatrix} 1/3 & -2/3 \\ 5/3 & -1/3 \end{pmatrix}$$

**Respuesta:** La matriz de giro en el idioma de Jennifer es **$\begin{pmatrix} 1/3 & -2/3 \\ 5/3 & -1/3 \end{pmatrix}$**.

---

### Problema 2
**Enunciado:** Jennifer dice $(3, -1)$. Tradúcelo a nuestros ejes.

**Paso a paso:**
1. Multiplicamos la matriz $A$ por el vector de Jennifer $(3, -1)$:
$$A \cdot \begin{pmatrix} 3 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 & -1 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} 3 \\ -1 \end{pmatrix}$$
2. Calculamos cada componente:
   * Primera coordenada: $(2 \cdot 3) + (-1 \cdot -1) = 6 + 1 = 7$
   * Segunda coordenada: $(1 \cdot 3) + (1 \cdot -1) = 3 - 1 = 2$

**Respuesta:** En nuestros ejes es **$(7, 2)$**.

---

### Problema 3
**Enunciado:** Explica en dos líneas por qué el orden es $A^{-1} \cdot M \cdot A$ y no $M \cdot A^{-1}$. Pista: se lee de derecha a izquierda, como la composición del Día 14.

**Respuesta:**
Al leer de derecha a izquierda, primero aplicamos $A$ para traducir el vector del idioma de Jennifer a nuestros ejes, luego aplicamos la transformación $M$ en nuestro sistema y finalmente usamos $A^{-1}$ para devolver el resultado a las coordenadas de Jennifer. Hacer $M \cdot A^{-1}$ aplicaría las traducciones en el orden incorrecto e incompleto, dejando el vector fuera de la base original de Jennifer.
