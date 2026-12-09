# Notas del editor · Clase 3 (Vim y VS Code)

## Cómo se sale de Vim
* **Volver al modo normal (desde modo inserción o visual):** Presionar la tecla `Esc`.
* **Guardar los cambios y salir:** Escribir `:wq` y presionar `Enter`.
* **Salir sin guardar cambios (forzar salida):** Escribir `:q!` y presionar `Enter`.

## Los 56 atajos de VS Code que más usé
1. **`Cmd + P`**: Abrir rápidamente cualquier archivo de `py4e/cap05` escribiendo parte de su nombre sin tocar el mouse.
2. **`Ctrl + G`**: Saltar directamente al número de línea exacto reportado por `pycodestyle`.
3. **`Shift + Cmd + K`**: Borrar la línea entera donde está el cursor.
4. **`Cmd + K` y luego `Cmd + X`**: Borra los espacios sobrantes de todo el archivo.
5. **`Option + ↑ / ↓`**: Mover líneas de código hacia arriba o abajo para reordenar bloques sin cortar y pegar.
6. **``Ctrl + \``**: Abrir y cerrar la terminal integrada para ejecutar `pycodestyle` y `pytest` continuamente.

## Resultado de limpieza PEP 8 en `py4e/cap05`
* **Avisos iniciales:** 31 avisos de `pycodestyle`.
* **Avisos finales:** **0 avisos** (`python -m pycodestyle py4e/cap05 | wc -l` devuelve `0` y todas las pruebas de `pytest` pasan).
