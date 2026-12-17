# Notas de simulación: Sensor ultrasónico (Día 21)

* **Circuito en Tinkercad:** `e0-circ08-ultrasonico`
* **Sensor utilizado:** PING))) de 3 pines (`GND` -> `GND`, `5V` -> `5V`, `SIG` -> pin digital `7`, usando el mismo pin para disparar y escuchar).

## Código utilizado en Arduino

```cpp
const int PIN_SIG = 7;

void setup() {
  Serial.begin(9600);
}

void loop() {
  // 1. Poner pin 7 como SALIDA para enviar el pulso de disparo
  pinMode(PIN_SIG, OUTPUT);
  digitalWrite(PIN_SIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PIN_SIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PIN_SIG, LOW);

  // 2. Cambiar pin 7 a ENTRADA para escuchar el eco
  pinMode(PIN_SIG, INPUT);
  long duracion_us = pulseIn(PIN_SIG, HIGH, 30000);

  // 3. Calcular distancia en cm (velocidad = 0.0343 cm/µs, ida y vuelta / 2)
  float distancia_cm = duracion_us * 0.0343 / 2.0;

  // 4. Imprimir resultados en el Monitor en serie
  Serial.print("Duracion (us): ");
  Serial.print(duracion_us);
  Serial.print(" | Distancia (cm): ");
  Serial.println(distancia_cm);

  // 5. Esperar 60 ms antes del siguiente disparo
  delay(60);
}
```

## Tres posiciones medidas en simulación

| Posición | Distancia en Tinkercad (cm) | Duración impresa (`pulseIn`, µs) | Distancia calculada (`duracion_a_distancia_cm`, cm) |
| :--- | :--- | :--- | :--- |
| 1 (Cerca) | `113.4` cm | `6593` µs | `113.07` cm |
| 2 (Media) | `300.7` cm | `17465` µs | `299.52` cm |
| 3 (Lejos) | `336.3` cm | `19532` µs | `334.97` cm |

## Observaciones
* Se utilizó el sensor PING))) de 3 pines (`SIG` en el pin digital `7`), alternando `pinMode` entre `OUTPUT` (pulso de 10 µs) e `INPUT` (`pulseIn` con timeout de 30 000 µs).
* La distancia calculada con `duracion_us * 0.0343 / 2` coincide con la medida del simulador con una desviación menor al 0.4 % debido a la velocidad del sonido interna usada por Tinkercad (~344.4 m/s frente a 343 m/s).
* Se incluye un `delay(60)` entre mediciones según la hoja de datos para evitar que ecos residuales interfieran con el siguiente disparo.
