# Semana 05 · Servomotor: control de posición por ángulo (`e0-circ07-servo`)

## 1. Código Arduino utilizado

```cpp
#include <Servo.h>

Servo miServo;

void setup() {
  miServo.attach(9);
  Serial.begin(9600);
}

void loop() {
  int lectura = analogRead(A0);
  int angulo = map(lectura, 0, 1023, 0, 180);

  miServo.write(angulo);

  Serial.print("Lectura A0: ");
  Serial.print(lectura);
  Serial.print(" | Angulo: ");
  Serial.println(angulo);

  delay(15);
}
```

---

## 2. Mediciones en Tinkercad (3 posiciones)

Circuito armado con potenciómetro en `A0` y microservo en el pin `9` (`544 µs` a `2400 µs`, período de `20 000 µs` / `50 Hz`):

| Posición | Lectura `A0` (0–1023) | Ángulo mandado (`write`) | Ángulo observado en Tinkercad | Pulso calculado (`µs`) |
| :--- | :---: | :---: | :---: | :---: |
| **1 (Mínimo)** | 0 | 0° | 0° | 544 µs |
| **2 (Centro)** | 512 | 90° | 90° | 1472 µs |
| **3 (Máximo)** | 1023 | 180° | 180° | 2400 µs |

* **Fórmula usada:** $\text{pulso\_us} = 544 + \text{ángulo} \times \frac{2400 - 544}{180}$

---

## 3. Observaciones clave
* **Pines 9 y 10 sin PWM:** Al incluir `<Servo.h>`, Arduino utiliza el Timer 1 interno para generar los pulsos de 50 Hz (cada 20 ms), lo que desactiva `analogWrite` en los pines 9 y 10.
* **Control en lazo cerrado:** El servo compara su posición actual mediante su potenciómetro interno contra el ancho de pulso recibido para corregir y mantener el ángulo exacto.
