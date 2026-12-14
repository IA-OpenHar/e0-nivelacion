# Día 19 · Producto punto y dualidad

## Practica este tema · producto punto

### Ejercicio 1 (directo)
**Enunciado:** Calcula $(1, 2) \cdot (4, -2)$. ¿Qué dice el resultado sobre el ángulo?

**Paso 1:** Multiplicar componente por componente y sumar los resultados.
$$(1, 2) \cdot (4, -2) = (1)(4) + (2)(-2) = 4 - 4 = 0$$

**Paso 2:** Interpretar el signo del resultado.
Como el producto punto es igual a $0$, los dos vectores son perpendiculares (ortogonales) entre sí, es decir, forman un ángulo exacto de $90^\circ$.

**Respuesta:** El resultado es $0$, lo que indica que los vectores son perpendiculares (forman un ángulo de $90^\circ$).

---

### Ejercicio 2 (robótica)
**Enunciado:** Un robot mira en la dirección $u = (0.6, 0.8)$, que mide $1$. Una meta está en $(3, 4)$ respecto al robot y un obstáculo en $(4, -3)$. Calcula $u \cdot \text{meta}$ y $u \cdot \text{obstáculo}$. ¿Cuál está delante y cuál al costado?

**Paso 1:** Calcular el producto punto con la meta.
$$u \cdot \text{meta} = (0.6, 0.8) \cdot (3, 4) = (0.6)(3) + (0.8)(4) = 1.8 + 3.2 = 5$$

**Paso 2:** Calcular el producto punto con el obstáculo.
$$u \cdot \text{obstáculo} = (0.6, 0.8) \cdot (4, -3) = (0.6)(4) + (0.8)(-3) = 2.4 - 2.4 = 0$$

**Paso 3:** Determinar la posición relativa.
* Como $u \cdot \text{meta} = 5$ (positivo y máximo en esa dirección), la meta está justo delante del robot (a $5$ unidades de distancia).
* Como $u \cdot \text{obstáculo} = 0$, el obstáculo es perpendicular a la dirección en la que mira el robot, por lo que está al costado.

**Respuesta:** $u \cdot \text{meta} = 5$ (está delante del robot) y $u \cdot \text{obstáculo} = 0$ (está al costado).

---

### Ejercicio 3 (IA)
**Enunciado:** En la atención, una consulta $q = (1, 0, 1)$ se compara con tres claves: $k_1 = (1, 1, 0)$, $k_2 = (0, 1, 1)$ y $k_3 = (2, 0, 2)$. Calcula los tres productos punto. Después aplica softmax: $e^s$ dividido entre la suma de los tres $e^s$. ¿Qué clave recibe casi toda la atención?

**Paso 1:** Calcular los tres productos punto ($s_1, s_2, s_3$).
$$s_1 = q \cdot k_1 = (1)(1) + (0)(1) + (1)(0) = 1 + 0 + 0 = 1$$
$$s_2 = q \cdot k_2 = (1)(0) + (0)(1) + (1)(1) = 0 + 0 + 1 = 1$$
$$s_3 = q \cdot k_3 = (1)(2) + (0)(0) + (1)(2) = 2 + 0 + 2 = 4$$

**Paso 2:** Calcular las exponenciales ($e^s$) de cada puntuación.
$$e^{s_1} = e^1 \approx 2.7183$$
$$e^{s_2} = e^1 \approx 2.7183$$
$$e^{s_3} = e^4 \approx 54.5982$$

**Paso 3:** Sumar las exponenciales y dividir cada una entre el total (Softmax).
$$\text{Suma total} = 2.7183 + 2.7183 + 54.5982 = 60.0348$$

* Atención para $k_1$: $\frac{2.7183}{60.0348} \approx 0.0453$ ($4.53\%$)
* Atención para $k_2$: $\frac{2.7183}{60.0348} \approx 0.0453$ ($4.53\%$)
* Atención para $k_3$: $\frac{54.5982}{60.0348} \approx 0.9094$ ($90.94\%$)

**Respuesta:** Los productos punto son $s_1 = 1$, $s_2 = 1$ y $s_3 = 4$. Tras aplicar softmax ($0.045$, $0.045$ y $0.909$), la clave $k_3 = (2, 0, 2)$ recibe casi toda la atención (aproximadamente el $91\%$).

---

## Problemas para el archivo del día

### Problema 1
**Enunciado:** Calcula $(3, -1) \cdot (2, 5)$.

**Paso 1:** Multiplicar las primeras componentes y las segundas componentes, luego sumar.
$$(3, -1) \cdot (2, 5) = (3)(2) + (-1)(5) = 6 - 5 = 1$$

**Respuesta:** $1$

---

### Problema 2
**Enunciado:** ¿Qué ángulo forman $(1, 0)$ y $(1, 1)$? Usa $\cos \theta = \frac{v \cdot w}{|v| \cdot |w|}$.

**Paso 1:** Calcular el producto punto $v \cdot w$.
$$v \cdot w = (1, 0) \cdot (1, 1) = (1)(1) + (0)(1) = 1 + 0 = 1$$

**Paso 2:** Calcular las magnitudes (normas) $|v|$ y $|w|$.
$$|v| = \sqrt{1^2 + 0^2} = \sqrt{1} = 1$$
$$|w| = \sqrt{1^2 + 1^2} = \sqrt{2} \approx 1.4142$$

**Paso 3:** Sustituir en la fórmula del coseno y despejar $\theta$.
$$\cos \theta = \frac{1}{1 \cdot \sqrt{2}} = \frac{1}{\sqrt{2}} \approx 0.7071$$
$$\theta = \arccos\left(\frac{1}{\sqrt{2}}\right) = 45^\circ \text{ (o } \frac{\pi}{4} \text{ radianes)}$$

**Respuesta:** Forman un ángulo de $45^\circ$.

---

### Problema 3
**Enunciado:** Proyecta $(4, 2)$ sobre $(1, 0)$ y sobre $(0, 1)$. ¿Qué representan esos dos números?

**Paso 1:** Calcular la proyección escalar sobre $(1, 0)$ (como la norma de $(1, 0)$ es $1$, equivale al producto punto).
$$\text{Proy}_{(1,0)}(4, 2) = \frac{(4, 2) \cdot (1, 0)}{|(1, 0)|} = \frac{(4)(1) + (2)(0)}{1} = 4$$

**Paso 2:** Calcular la proyección escalar sobre $(0, 1)$ (como la norma de $(0, 1)$ es $1$, equivale al producto punto).
$$\text{Proy}_{(0,1)}(4, 2) = \frac{(4, 2) \cdot (0, 1)}{|(0, 1)|} = \frac{(4)(0) + (2)(1)}{1} = 2$$

**Paso 3:** Interpretar qué representan.
Esos dos números ($4$ y $2$) representan las coordenadas cartesianas $(x, y)$ del vector original $(4, 2)$, es decir, cuánto mide su sombra sobre el eje horizontal ($x$) y sobre el eje vertical ($y$).

**Respuesta:** Las proyecciones son $4$ y $2$. Representan las coordenadas $x$ e $y$ del vector original sobre los ejes estándar.

---

### Problema 4
**Enunciado:** Escribe $L(x, y) = 2x + 5y$ como un vector. ¿Cuánto vale $L(1, 1)$? ¿Qué vectores cumplen $L(x, y) = 0$? Compáralo con el núcleo del jueves.

**Paso 1:** Escribir la transformación lineal $L(x, y)$ como un vector fila (dualidad).
$$L(x, y) = 2x + 5y = (2, 5) \cdot (x, y)$$
Por lo tanto, el vector asociado es $v = (2, 5)$.

**Paso 2:** Evaluar $L(1, 1)$.
$$L(1, 1) = (2, 5) \cdot (1, 1) = 2(1) + 5(1) = 2 + 5 = 7$$

**Paso 3:** Hallar los vectores que cumplen $L(x, y) = 0$.
$$2x + 5y = 0 \implies 2x = -5y \implies x = -\frac{5}{2}y$$

Si hacemos $y = 2t$ (con $t \in \mathbb{R}$), entonces $x = -5t$. Los vectores tienen la forma $t(-5, 2)$, es decir, todos los múltiplos escalares del vector $(-5, 2)$.

**Paso 4:** Comparar con el núcleo (kernel).
El conjunto de vectores donde $L(x, y) = 0$ es exactamente el **núcleo** de la transformación lineal (una recta que pasa por el origen). Geométricamente, todos esos vectores son perpendiculares al vector $(2, 5)$, ya que su producto punto con él es $0$.

**Respuesta:**
* **Vector asociado:** $(2, 5)$
* **Valor de $L(1, 1)$:** $7$
* **Vectores con $L(x, y) = 0$:** Todos los múltiplos de $(-5, 2)$, es decir, $t(-5, 2)$.
* **Comparación:** Ese conjunto de soluciones es el núcleo de $L$ y corresponde a la recta perpendicular al vector $(2, 5)$.
