# El modelo de datos de Git

## 1. Las cuatro piezas en mis palabras
* **Blob:** Es únicamente el contenido de un archivo guardado por Git, sin incluir su nombre ni su ruta.
* **Tree:** Es el equivalente a una carpeta; contiene una lista de nombres y permisos que apuntan a blobs (archivos) o a otros trees (subcarpetas).
* **Commit:** Es una fotografía (snapshot) del proyecto en un momento dado. Apunta a un *tree* principal, guarda el autor, la fecha, el mensaje y apunta a su commit padre (o dos padres si es un *merge*).
* **Referencias:** Son etiquetas legibles para humanos (como `main`, `HEAD` o `origin/main`) que funcionan como punteros hacia el hash de un commit específico.

---

## 2. Respuestas a las preguntas

**1. ¿Qué número sale de `git hash-object README.md` y dónde lo volviste a ver?**
* **Hash:** `[PEGA AQUÍ EL HASH QUE SALIÓ EN TU TERMINAL]`
* **Dónde aparece:** Ese mismo hash aparece en la salida de `git ls-tree HEAD README.md` (y también dentro de `git cat-file -p 'HEAD^{tree}'` junto al nombre `README.md`), porque el *tree* enlaza el nombre del archivo con el *blob* de su contenido.

**2. ¿Cuántas líneas `parent` tiene `3dc2f99` y a qué commits apuntan?**
* **Cantidad:** Tiene **2 líneas `parent`** (porque es el commit de *merge* del Pull Request #1).
* **Commits a los que apunta:** 
  * Padre 1: `6338f32` (el commit de la rama main antes del merge)
  * Padre 2: `64d8874` (Documentar pruebas de frecuencia en README)


**3. Si cambias una letra del README, ¿cambia el hash del blob? ¿Y el del commit siguiente? ¿Por qué?**
* **¿Cambia el hash del blob?** **Sí**, porque Git calcula el hash directamente a partir del contenido del archivo; cualquier cambio mínimo genera un hash completamente distinto.
* **¿Cambia el hash del commit siguiente?** **Sí**, en cadena. Al cambiar el *blob*, cambia el hash del *tree* que lo contiene, y como el *commit* incluye el hash de ese *tree* (además del nuevo mensaje y fecha), el nuevo commit también tendrá un hash distinto.

---

## 3. Árbol de mis últimos 5 commits

```text
[0156176] Agregar ejercicios de tuplas del cap. 10 (HEAD -> main, origin/main)
    │
    ▼
[444998c] Renombrar ejemplo.txt a ejemplo_txt
    │
    ▼
[6ca48d0] Corregir PEP 8 en dinamica_problemas
    │
    ▼
[8633fe8] Agregar problemas de dinamica
    │
    ▼
[47a7676] Agregar autoevaluacion del dia 10 de matematica
    │
    ▼
[3dc2f99] Merge pull request #1 from IA-OpenMar/proyecto/frecuencia
    ├──▶ [47a7676] (padre 1 en main)
    └──▶ [64d8874] Documentar pruebas de frecuencia en README (padre 2, rama del PR #1)
```
