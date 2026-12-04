# Mediciones · Semana 3 (`e0-circ02-multimetro`)

Circuito en serie: pila de `9 V`, resistencia de `390 Ω` y LED rojo.

| # | Magnitud | Valor medido | Valor calculado | Diferencia |
| :--- | :--- | :--- | :--- | :--- |
| **M1** | Voltaje en el LED | `1.96 V` | `2.00 V` | `-0.04 V` |
| **M2** | Voltaje en la resistencia | `7.04 V` | `7.00 V` | `+0.04 V` |
| **M3** | Corriente del lazo | `18.1 mA` | `17.9 mA` | `+0.2 mA` |

* **Comprobación de Kirchhoff:** $V_{\text{LED}} + V_R = 1.96\text{ V} + 7.04\text{ V} = 9.00\text{ V}$ (coincide con la fuente de `9 V`).
* **Error porcentual de corriente (M3 vs 17.9 mA):** `1.12 %` (`error_porcentual(18.1, 17.9)`).
