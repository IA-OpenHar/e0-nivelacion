# # B1 · 3B1B Cap. 3: Transformaciones lineales y matrices

## Calentamiento
* **Sistema:** $a(1, 1) + b(1, -1) = (3, 1) \implies a + b = 3,\; a - b = 1$
* **Resultado:** $a = 2,\; b = 1$

## Problemas T1–T6
1. **Matriz $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$:**
   * $A(1, 1) = (2, 3)$ y $A(4, -1) = (8, -3)$.
   * **Efecto:** Escala el eje $x$ por $2$ y el eje $y$ por $3$.
2. **Base transformada ($\hat{\imath} \to (1,1),\; \hat{\jmath} \to (-1,1)$):**
   * **Matriz:** $M = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$
   * **Imagen de $(3, 2)$:** $M(3, 2) = 3(1, 1) + 2(-1, 1) = (1, 5)$
3. **Rotación $90^\circ$ antihoraria:**
   * $\hat{\imath} \to (0, 1),\; \hat{\jmath} \to (-1, 0) \implies R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$
   * **Imagen de $(2, 1)$:** $R(2, 1) = (-1, 2)$
4. **Cizalla $C = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$:**
   * $C(0, 2) = (2, 2)$ y $C(3, 0) = (3, 0)$.
   * **Cuadrícula:** Las rectas horizontales quedan fijas y las verticales se inclinan a $x' = x + y$.
5. **Linealidad:**
   * $f(x, y) = (x + 1, y)$ **no es lineal** porque $f(0, 0) = (1, 0) \neq (0, 0)$.
   * $g(x, y) = (2x, x + y)$ **sí es lineal** porque $g(0, 0) = (0, 0)$ y preserva rectas paralelas y equiespaciadas.
6. **Robótica y dependencia lineal:**
   * **Marco del mundo:** $R(2, 0) = (0, 2)$.
   * **Colapso:** En $\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$, las columnas son múltiplos, por lo que todo el plano colapsa en la recta $y = 2x$.

## Frontera: Perplejidad
* **Mejor modelo:** Modelo B ($\text{PPL} = 4 < 8$, $\text{NLL} \approx 1.386 < 2.079$).
* **Tokenizadores:** Distintos vocabularios cambian la longitud y frecuencia de los tokens, invalidando la comparación directa.
