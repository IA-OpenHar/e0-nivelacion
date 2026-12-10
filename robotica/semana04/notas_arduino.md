# Notas de Arduino · Semana 04 (Blink y Multímetro)

## Código base de Blink (explicación línea por línea)
* `void setup()`: Se ejecuta una sola vez al encender o reiniciar la placa Arduino.
* `pinMode(LED_BUILTIN, OUTPUT);`: Configura el pin del LED integrado como salida de voltaje.
* `void loop()`: Se repite en un ciclo infinito mientras el Arduino tenga energía.
* `digitalWrite(LED_BUILTIN, HIGH);`: Envía 5 V al pin para encender el LED.
* `delay(1000);`: Pausa el programa durante 1000 milisegundos (1 segundo) manteniendo el estado actual.
* `digitalWrite(LED_BUILTIN, LOW);`: Cambia el pin a 0 V (GND) para apagar el LED.

## Circuito externo en Tinkercad (Pin 8, LED rojo y 220 Ω)
* **Conexión:** Pin 8 → Resistencia de 220 Ω → Ánodo del LED rojo (pata doblada) → Cátodo del LED (pata recta) → GND.
* **Tiempos configurados:** `delay(200)` en `HIGH` (encendido) y `delay(800)` en `LOW` (apagado).
* **Mediciones con el multímetro (cuando el LED está encendido):**
  * **Voltaje en el LED (en paralelo):** ~1.96 V (cercano a 1.8 V – 2.0 V).
  * **Corriente en el circuito (en serie):** ~13.8 mA (cálculo teórico: $(5\text{ V} - 1.96\text{ V}) / 220\,\Omega \approx 13.8\text{ mA}$).
