### Frontera B1: Simulación de espacio compartido (Texto vs Video)

```python
import math

# Supongamos un espacio simplificado de 3 dimensiones:
# [movimiento, animal, naturaleza]
vec_texto_perro = (0.8, 0.9, 0.4)   # frase: "perro corriendo"
vec_video_perro = (0.82, 0.88, 0.41)  # video: perro corriendo en el parque
vec_texto_auto = (0.9, 0.0, 0.1)    # frase: "auto en autopista"


def similitud_coseno(u, v):
    # Mide qué tan alineados apuntan dos vectores
    # (1 = misma dirección, 0 = perpendicular)
    punto = sum(a * b for a, b in zip(u, v))
    norma_u = math.sqrt(sum(a * a for a in u))
    norma_v = math.sqrt(sum(b * b for b in v))
    return round(punto / (norma_u * norma_v), 4)


print("Similitud texto 'perro' vs video 'perro':",
      similitud_coseno(vec_texto_perro, vec_video_perro))
print("Similitud texto 'perro' vs texto 'auto' :",
      similitud_coseno(vec_texto_perro, vec_texto_auto))
```

### Reflexión: ¿Por qué "perro corriendo" y "auto en autopista" dan una similitud de 0.6614?

Aunque un perro y un auto son objetos distintos, la similitud coseno no da cercana a `0` porque ambos comparten un valor alto en la **primera dimensión (movimiento)**:
* **Perro corriendo:** `(0.8, 0.9, 0.4)`
* **Auto en autopista:** `(0.9, 0.0, 0.1)`

Al calcular el producto punto, la dimensión del movimiento aporta 0.72 de un total de 0.76, casi todo, y eso evita que el resultado se anule. Esto demuestra que los *embeddings* no solo miden si dos objetos son iguales, sino si comparten **atributos o acciones** en el espacio vectorial.
