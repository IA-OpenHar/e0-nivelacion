# Notas de Arduino · Semana 04 (Blink y Multímetro)

## Código base de Blink (explicación línea por línea)
* `void setup()`: Se ejecuta una sola vez al encender o reiniciar la placa.
* `pinMode(LED_BUILTIN, OUTPUT);`: Configura el pin del LED integrado (pin 13) como salida digital.
* `void loop()`: Se repite en un ciclo infinito mientras el Arduino tenga energía.
* `digitalWrite(LED_BUILTIN, HIGH);`: Envía 5 V al pin para encender el LED.
* `delay(1000);`: Pausa el programa durante 1000 milisegundos (1 segundo) manteniendo el estado actual.
* `digitalWrite(LED_BUILTIN, LOW);`: Cambia el pin a 0 V (GND) para apagar el LED.

## Circuito externo en Tinkercad (Pin 8, LED rojo y 220 Ω)
* **Conexión:** Pin 8 -> Resistencia de 220 Ω -> Ánodo del LED rojo (pata doblada) -> Cátodo del LED (pata recta) -> GND.
* **Tiempos configurados:** `delay(200)` en `HIGH` (encendido) y `delay(800)` en `LOW` (apagado).
* **Voltaje con el multímetro en paralelo (cuando el LED está encendido):** ~1.96 V (cercano a 1.8 V - 2.0 V).
* **Corriente en el circuito (en serie):** ~13.8 mA (cálculo teórico: `(5 V - 1.96 V) / 220 Ω`).

## Circuito 2 · Entradas digitales con pulsador (`INPUT_PULLUP`)
* **Circuito en Tinkercad:** `e0-circ04-pulsador`
* **Conexión del pulsador:** Conectado en diagonal entre el pin digital `2` (configurado con `INPUT_PULLUP`) y `GND`, sin resistencia externa.
* **Conexión del LED:** Pin digital `8` en serie con resistencia de 220 Ω y LED hacia `GND`.
* **Voltaje en pin 2 (botón suelto / `HIGH`):** `5.00 V`
* **Voltaje en pin 2 (botón apretado / `LOW`):** `0.00 V`
* **Corriente del LED encendido (pin 8):** 220 Ω, medido `11.1 mA`, menor que el ideal (`13.8 mA`) por la caída en el pin (resistencia interna del Arduino al entregar corriente). Con botón suelto (LED apagado) marca `0.00 A`.

### Código usado en Tinkercad (`setup` y `loop`)
```cpp
void setup() {
  pinMode(2, INPUT_PULLUP);
  pinMode(8, OUTPUT);
}

void loop() {
  int estado = digitalRead(2);
  if (estado == LOW) {
    digitalWrite(8, HIGH);
  } else {
    digitalWrite(8, LOW);
  }
}
```

## Práctica 3 · Entrada analógica con potenciómetro (`e0-circ05-potenciometro`)

* **Valor del potenciómetro en Tinkercad:** 250 kΩ (el voltaje en `A0` depende de la proporción del giro, no de la resistencia total).
* **Conexiones:** Extremos a `5V` y `GND`, cursor central a `A0`, y LED con resistencia de 220 Ω en el pin digital `8`.

### Código Arduino (C++)

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(8, OUTPUT);
}

void loop() {
  int lectura = analogRead(A0);
  float voltaje = lectura * (5.0 / 1023.0);

  Serial.print("Lectura: ");
  Serial.print(lectura);
  Serial.print(" | Voltaje: ");
  Serial.print(voltaje, 3);
  Serial.println(" V");

  if (lectura > 512) {
    digitalWrite(8, HIGH);
  } else {
    digitalWrite(8, LOW);
  }

  delay(200);
}
```

### Mediciones (Monitor en serie vs. Multímetro)

| Posición de la perilla | Lectura del monitor (`0–1023`) | Voltaje calculado (`V`) | Voltaje medido con multímetro (`V`) |
| :--- | :---: | :---: | :---: |
| **Mínimo** (izquierda) | `0` | `0.000 V` | `0.00 V` |
| **Mitad** (centro) | `512` | `2.502 V` | `2.50 V` |
| **Prueba intermedia** | `675` | `3.299 V` | `3.30 V` |
| **Máximo** (derecha) | `1023` | `5.000 V` | `5.00 V` |

---

## Cierre semana 4

| Práctica | Función de Arduino usada | Qué mediste | Número obtenido |
| :--- | :--- | :--- | :--- |
| **Blink** | `pinMode()`, `digitalWrite()`, `delay()` | Voltaje en pin digital y caída en el LED | `5.00 V` (HIGH) / `1.96 V` en LED |
| **Pulsador** | `INPUT_PULLUP`, `digitalRead()` | Estado lógico al soltar y al presionar | `1` (suelto, `5.0 V`) / `0` (presionado, `0.0 V`) |
| **Potenciómetro** | `analogRead()`, `Serial.begin()`, `Serial.print()` | Lectura analógica y voltaje del cursor en `A0` | `0`, `512` (`2.50 V`), `1023` (`5.00 V`) |

Con la lectura exactamente en 512, el LED queda apagado porque la condición es lectura > 512.

**Lo que todavía no me queda claro:** Cómo filtrar el ruido eléctrico cuando la lectura del potenciómetro oscila entre dos valores seguidos en el borde de un umbral.
