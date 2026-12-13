# `lecturas` — CLI para lecturas de sensores en CSV

Interfaz de línea de comandos para validar y resumir lecturas de sensores en archivos CSV.

## Comandos

```text
usage: lecturas [-h] [--version] {validar,resumen} ...

CLI para lecturas de sensores en CSV.

positional arguments:
  {validar,resumen}
    validar          Valida un archivo CSV de lecturas
    resumen          Muestra el resumen de lecturas de un archivo CSV

options:
  -h, --help         show this help message and exit
  --version          show program's version number and exit
```

## Opciones de resumen

* `--sensor NOMBRE`: filtra las lecturas por un sensor específico (por defecto incluye todos).
* `--formato {texto,json}`: elige el formato de salida del reporte (por defecto `texto`).
* `--ventana SEGUNDOS`: define la ventana temporal en segundos, debe ser mayor que cero (por defecto `60`).

## Códigos de salida

* **`0` (Éxito):** el comando finalizó correctamente o se mostró la ayuda/versión.
  * Ejemplo: `python lecturas.py --help`
* **`1` (Error de tarea):** la orden está bien escrita, pero falló la ejecución (por ejemplo, el archivo no existe).
  * Ejemplo: `python lecturas.py validar no_existe.csv`
* **`2` (Error de uso):** faltan argumentos obligatorios, subcomando inválido o valor fuera de rango.
  * Ejemplo: `python lecturas.py resumen datos/lecturas.csv --ventana 0`
