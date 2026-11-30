# B1 · Repaso dirigido de logaritmos aplicados + vectores

## Parte A · R1 · Escalas en decibeles

**1. 80 dB frente a 50 dB. ¿Cuántas veces?**
* **Paso 1:** $80 - 50 = 30\text{ dB}$
* **Paso 2:** Cada $10\text{ dB}$ es $\times 10$, así que $30\text{ dB}$ son $3$ veces $\times 10$.
* **Paso 3:** $10 \cdot 10 \cdot 10 = 10^3 = 1000\text{ veces}$

**2. 65 dB frente a 45 dB. ¿Cuántas veces?**
* **Paso 1:** $65 - 45 = 20\text{ dB}$
* **Paso 2:** $20\text{ dB}$ son $2$ veces $\times 10$.
* **Paso 3:** $10 \cdot 10 = 10^2 = 100\text{ veces}$

---

## Parte A · R2 · NLL y perplejidad

**3. Tres tokens con 0.25 cada uno. ¿Perplejidad?**
* **Intuición:** El modelo duda como si eligiera entre **4** opciones igual de probables ($1 / 0.25 = 4$).
* **Paso 1 (logaritmos):** $\ln(0.25) + \ln(0.25) + \ln(0.25) \approx -4.159$
* **Paso 2 (NLL promedio):** $-(-4.159) / 3 \approx 1.386$
* **Paso 3 (perplejidad):** $e^{1.386} = 4$

**4. Dos tokens con 0.8 y 0.4. Calcula $\sum \ln$, NLL promedio y perplejidad (3 decimales).**
* **$\sum \ln$:** $\ln(0.8) + \ln(0.4) \approx -1.139$
* **NLL promedio:** $-(-1.139) / 2 \approx 0.570$
* **Perplejidad:** $e^{0.570} \approx 1.768$

---

## Parte A · R3 · Porcentajes de velocidad

**5. 40 tokens/s con una mejora de 60 %. ¿Cuánto tarda en 2000 tokens antes y después?**
* **Paso 1 (nueva velocidad):** $40 \cdot 1.60 = 64\text{ tokens/s}$
* **Paso 2 (antes):** $2000 / 40 = 50\text{ s}$
* **Paso 3 (después):** $2000 / 64 = 31.25\text{ s}$

**6. ¿Qué porcentaje de tiempo ahorraste en el anterior? ¿Es 60 %?**
* **Cálculo:** $\frac{50 - 31.25}{50} = \frac{18.75}{50} = 0.375 \rightarrow 37.5\%$
* **Respuesta:** Ahorraste un **37.5 %** de tiempo. **No es 60 %**, porque ir un $60\%$ más rápido deja el tiempo en $1 / 1.6 = 62.5\%$ del original.

---

## Parte B · Vectores

**7. Con $v = (3, 1)$ y $w = (-1, 2)$, calcula $v + w$, $2v$ y $v - w$.**
* $v + w = (3 + (-1),\; 1 + 2) = (2, 3)$
* $2v = (2 \cdot 3,\; 2 \cdot 1) = (6, 2)$
* $v - w = (3 - (-1),\; 1 - 2) = (4, -1)$

**8. Calcula $|v|$ (3 decimales).**
* $|v| = \sqrt{3^2 + 1^2} = \sqrt{10} \approx 3.162$

**9. Un robot avanza 3 m al este y luego 4 m al norte. Escribe su desplazamiento como vector y su distancia al punto de partida.**
* **Vector de desplazamiento:** $(3, 4)$
* **Distancia al punto de partida:** $\sqrt{3^2 + 4^2} = \sqrt{25} = 5\text{ m}$

**10. Frontera: con estos vectores de juguete en 2D, $\text{rey} = (5, 3)$, $\text{hombre} = (4, 1)$, $\text{mujer} = (4, 3)$ y $\text{reina} = (5, 5)$, calcula $\text{rey} - \text{hombre} + \text{mujer}$. ¿A qué palabra llegas?**
* **Cálculo:** $(5, 3) - (4, 1) + (4, 3) = (5 - 4 + 4,\; 3 - 1 + 3) = (5, 5)$
* **Resultado:** Llegas a la palabra **reina**.

---

> ### Frontera de hoy · B1: el significado como dirección
> Un modelo de lenguaje convierte cada token en un vector de cientos o miles de números (un *embedding*). El ejemplo clásico es de la familia word2vec (Mikolov y otros, 2013): $\text{rey} - \text{hombre} + \text{mujer}$ da un vector cercano a $\text{reina}$. Restar "hombre" y sumar "mujer" mueve el significado en una dirección fija.
>
> Tu V4 lo hace en 2D con números inventados para que se vea; en un modelo real son miles de dimensiones, pero la suma y la resta son las mismas de hoy.
>
> **Insight:** sumar vectores es mover; en un modelo, mover es cambiar el significado.
