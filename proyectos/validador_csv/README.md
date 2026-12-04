# Validador de CSV de lecturas de sensores

## Qué hace
Valida archivos CSV con lecturas de sensores de robótica antes de procesarlos o graficarlos. Separa las filas válidas de las corruptas indicando el número de fila y el motivo exacto del error sin detener el análisis del resto del archivo.

## Cómo usarlo
Desde la carpeta `proyectos/validador_csv` (con el entorno virtual activo), ejecuta:

```bash
python validador.py datos/lecturas.csv
```

Códigos de salida: `0` si no hay errores, `1` si hay filas inválidas y `2` si falta el argumento, no existe el archivo o el encabezado es inválido.

## Ejemplo de salida
Al ejecutar el programa con el archivo de ejemplo `datos/lecturas.csv`:

```text
Filas válidas: 5
Errores: 3
  - fila 4: valor no es un número
  - fila 6: sensor vacío
  - fila 7: tiempo_s negativo
  ultrasonido: 3
  ldr: 2
```

Las dos últimas líneas muestran cuántas filas válidas registró cada sensor. La numeración de cada error cuenta solo las filas de datos (sin incluir el encabezado, por lo que `fila 4` equivale a la línea `5` del archivo).

## Formato del CSV
El archivo debe tener encabezado con las siguientes tres columnas (en cualquier orden):
* `tiempo_s`: tiempo de la lectura en segundos (número finito mayor o igual a `0`).
* `sensor`: nombre del sensor (texto no vacío tras quitar espacios).
* `valor`: medición registrada (número finito).

**¿Qué cuenta como error?**
* Encabezado vacío o al que le falte alguna de las tres columnas obligatorias (detiene la lectura).
* `tiempo_s` vacío, no numérico (`NaN`, `inf` o texto) o negativo (`< 0`).
* `sensor` vacío o compuesto solo por espacios.
* `valor` vacío o no numérico (`NaN`, `inf` o texto).

## Cómo correr las pruebas
Desde la raíz del proyecto (`e0`), ejecuta `pytest` y verifica estilo PEP 8:

```bash
python -m pytest proyectos/validador_csv -v
python -m pycodestyle proyectos/validador_csv
```
