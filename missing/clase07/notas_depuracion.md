# Notas de depuración y perfiles (MS clase 7)

## 1. Error encontrado en `promedio_movil.py`
* **Causa:** El bucle tenía `range(len(valores) - ventana)` en lugar de `range(len(valores) - ventana + 1)`, por lo que dejaba fuera el último bloque.
* **Cómo se vio en `pdb`:** Al ejecutar con 5 elementos (`[1.0, 2.0, 3.0, 4.0, 5.0]`) y `ventana = 2`, el depurador se detuvo solo 3 veces (`i = 0, 1, 2`) en vez de 4, llegando hasta el bloque `[3.0, 4.0]` y omitiendo `[4.0, 5.0]`.
* **Solución:** Se sumó `+ 1` al límite del `range`.

## 2. Perfil de búsqueda (`perfil_busqueda.py`)
* **Lista:** `0.3168 s` en 200 búsquedas.
* **Conjunto:** `0.000026 s` en 200 búsquedas.
* **Diferencia:** El conjunto fue unas **12,372 veces más rápido**.
* **Por qué ocurre:** Un `set` utiliza una tabla hash que calcula directamente la posición en memoria del elemento en tiempo constante (O(1)), mientras que una `list` debe recorrer los 100,000 elementos uno por uno hasta encontrarlo al final (O(n)).
