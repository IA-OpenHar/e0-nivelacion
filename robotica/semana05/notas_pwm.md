# Notas de práctica: PWM en Arduino UNO (Día 19)

## 1. Circuito y conexiones (`e0-circ06-pwm`)
- **Potenciómetro:** Terminal 1 a `5V`, pin central a `A0`, Terminal 2 a `GND`.
- **LED y resistencia:** Ánodo conectado a resistencia de `220 Ω` hacia el **pin `~9`** (PWM); cátodo conectado a `GND`.
- **Multímetro (modo Voltaje):** Punta roja (`V`) conectada al **pin `~9`** y punta negra (`COM`) a `GND`.

## 2. Código Arduino utilizado

```cpp
const int PIN_POT = A0;
const int PIN_LED = 9; // Pin con capacidad PWM (~)

void setup() {
  Serial.begin(9600);
}

void loop() {
  int lectura = analogRead(PIN_POT);             // Lee 0 a 1023
  int valor_pwm = map(lectura, 0, 1023, 0, 255); // Convierte a 0 a 255

  analogWrite(PIN_LED, valor_pwm);

  Serial.print("Lectura A0: ");
  Serial.print(lectura);
  Serial.print(" | PWM (0-255): ");
  Serial.println(valor_pwm);

  delay(100);
}
```

## 3. Mediciones de voltaje (Pin 9 respecto a GND)

| Posición de la perilla | Valor `PWM` (`0-255`) | Ciclo de trabajo (`%`) | Cálculo teórico ($5 \cdot \frac{\text{valor}}{255}$) | Voltaje medido en Tinkercad | Estado del LED |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Mínimo** | `0` | `0 %` | `0.00 V` | `0.00 V` | Apagado |
| **Intermedio (ej. captura)** | `72` | `28.2 %` | `1.41 V` | `1.41 V` | Brillo tenue continuo |
| **Mitad** | `128` | `50.2 %` | `2.51 V` | `2.50 V` | Brillo medio continuo |
| **Máximo** | `255` | `100 %` | `5.00 V` | `4.99 V` | Brillo máximo |

## 4. Conclusiones
1. **Control suave:** A diferencia del pin `8` (donde el LED solo enciende o apaga), el pin `~9` con `analogWrite()` permite regular la intensidad del brillo sin saltos ni parpadeos perceptibles.
2. **Promedio de señal:** El Arduino UNO conmuta el pin `9` entre `0 V` y `5 V` a unos `490 Hz`. El multímetro promedia esa onda cuadrada, coincidiendo con la fórmula teórica $5 \cdot \text{valor} / 255$.
