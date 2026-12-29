# Evaluación de la electrónica del ProyectoIntegradorV3

**Repo:** `MapleProjects/ProyectoIntegradorV3` (privado)
**Archivo analizado:** `Codigo Arduino/main/main.ino` (422 líneas)
**Fecha:** 29 de diciembre de 2026

---

## 1. Búsqueda de la placa en EasyEDA

Revisé los tres repositorios relacionados y **no hay ningún archivo de PCB**:

| Repo | Archivos totales | Archivos de PCB |
|---|---|---|
| `ProyectoIntegradorV3` | 241 | **0** |
| `Proyecto-Integrador-3-IIS` | — | **0** |
| `ThyIntegrador` | 20 | 33 (los que generé hoy) |

Busqué por extensión (`.epro`, `.esch`, `.epcb`, `.kicad_pcb`, `.brd`, `.sch`), por nombre (`easyeda`, `pcb`, `gerber`) y en releases. **No hay placa en el repositorio.**

Si la placa está en EasyEDA, vive en la nube de EasyEDA y no se sincronizó al repo. Para evaluarla necesito que exportes el proyecto desde EasyEDA (Archivo → Exportar → EasyEDA Pro o Gerbers) y lo subas.

---

## 2. Lo que sí encontré: el firmware V3

Es **mucho más completo** que el `elec_actu.ino` que me pasaron antes. Comparación directa:

| Característica | `elec_actu.ino` (el que me dieron) | `main.ino` del V3 |
|---|---|---|
| Líneas | 286 | **422** |
| Sensor de temperatura | DHT11 | DHT11 |
| **Sensor de gas** | ❌ | ✅ `PIN_GAS A1` |
| **Sensor de luz (LDR)** | ❌ | ✅ `PIN_LDR A2` |
| **Tira LED WS2812B** | ❌ | ✅ 60 LEDs en pin 44 |
| **Segundo servo (rack)** | ❌ | ✅ `PIN_SERVO_RACK 8` |
| **Buzzer de alarma** | ❌ | ✅ `PIN_BUZZER 11` |
| **Botón de salida** | ❌ | ✅ `PIN_BUTTON_EXIT 3` |
| **LEDs RGB de puerta** | ❌ | ✅ pines 22, 23, 24 |
| **LEDs RGB de rack** | ❌ | ✅ pines 25, 26, 27 |
| Control PWM del ventilador | ❌ | ⚠️ solo ON/OFF |
| Protocolo serial | `DHT,t,h` / `RFID,uid` | `DATA:t,h,gas,luz` + comandos |

---

## 3. Mapa de pines del V3

| Pin | Función | Timer | Conflicto |
|---|---|---|---|
| 2 | DHT11 | T3 | — |
| 3 | Botón de salida | T3 | — |
| 8 | Servo rack | T4 | — |
| 9 | Servo puerta | T2 | — |
| 10 | Ventilador | T2 | — |
| 11 | Buzzer | T1 | — |
| 22, 23, 24 | LED RGB puerta | — | Digital, sin PWM |
| 25, 26, 27 | LED RGB rack | — | Digital, sin PWM |
| 44 | Tira WS2812B | T5 | **Servo.h usa T5** |
| 49 | RST del RC522 | — | — |
| 53 | SS del RC522 | — | — |
| A1 | Sensor de gas | — | — |
| A2 | LDR | — | — |

### 3.1 El conflicto del pin 44

`Servo.h` en el MEGA 2560 toma el **Timer5** (pines 44, 45, 46) para generar los pulsos del servo. El pin 44 es justamente donde está la tira WS2812B.

**No es un problema real** porque NeoPixel usa bit-banging con interrupciones deshabilitadas, no el PWM del timer. Pero sí significa que:

- El pin 44 **no puede usarse con `analogWrite()`** mientras haya servos activos.
- Si en el futuro se añade un tercer servo, `Servo.h` tomaría el Timer1 y el buzzer del pin 11 dejaría de funcionar con `tone()`.

### 3.2 Los LEDs RGB no tienen PWM

Los seis pines de los LEDs RGB (22-27) están declarados como `OUTPUT` digitales. Eso significa que **solo pueden encenderse a brillo máximo o apagarse**, sin mezcla de colores.

Para hacer amarillo (rojo + verde) funciona. Para hacer naranja o cualquier tono intermedio, no. Si el proyecto necesita estados de color diferenciados, hay que mover esos LEDs a pines PWM.

---

## 4. El problema principal: el ventilador no es proporcional

```cpp
} else if (command.startsWith("FAN_ON")) {
    analogWrite(PIN_FAN, 255); // PWM máximo para más potencia
} else if (command.startsWith("FAN_OFF")) {
    analogWrite(PIN_FAN, 0);
}
```

El ventilador **solo tiene dos estados**: encendido al 100 % o apagado. No hay control proporcional.

Verificado: **cero ocurrencias de `map()`** en las 422 líneas. No hay curva de temperatura, no hay histéresis, no hay zona muerta.

Esto incumple directamente el criterio C2 de la rúbrica de Electrónica I:

> "Ajuste dinámico y continuo de la velocidad del ventilador proporcional a la temperatura con etapa de potencia y protección adecuadas" — **2,0 puntos**

### 4.1 Cómo arreglarlo

Son unas 15 líneas. El sensor ya reporta temperatura cada ciclo:

```cpp
// Constantes de la curva de control
const float TEMP_MIN = 26.0;   // por debajo: ventilador apagado
const float TEMP_MAX = 38.0;   // por encima: 100 %
const int   PWM_MIN  = 0;
const int   PWM_MAX  = 255;

void controlarVentilador(float tempC) {
  if (tempC < -100) {              // fallo del sensor
    analogWrite(PIN_FAN, PWM_MAX); // fallo seguro: ventilar al máximo
    return;
  }
  int duty = map((int)(tempC * 10), (int)(TEMP_MIN * 10), (int)(TEMP_MAX * 10),
                 PWM_MIN, PWM_MAX);
  duty = constrain(duty, PWM_MIN, PWM_MAX);
  analogWrite(PIN_FAN, duty);
}
```

Y llamarlo desde el `loop()` después de leer el DHT.

---

## 5. Otros hallazgos

### 5.1 El sensor de gas no tiene umbral de alarma

```cpp
int gasVal = analogRead(PIN_GAS);
```

Se lee y se envía por serial, pero **no hay comparación con un umbral**. El comando `ALARM_ON` existe, pero lo dispara Python, no el firmware. Si se cae la conexión serial, no hay alarma local.

**Recomendación:** añadir un umbral en el firmware que active el buzzer de forma autónoma.

### 5.2 El LDR se invierte en el firmware

```cpp
int lightVal = 1023 - analogRead(PIN_LDR);
```

Está documentado con un comentario, lo cual está bien. Pero la lógica de inversión debería estar en Python, no en el firmware: si mañana cambian el sensor, hay que reflashear.

### 5.3 El DHT11 reporta `-999` como error

```cpp
if (isnan(humidity) || isnan(tempC)) {
    tempC = -999;
    humidity = -999;
}
```

Es un centinela razonable, pero **no hay recuperación**. Si el sensor falla una vez, el firmware sigue enviando `-999` hasta el siguiente ciclo exitoso. Con el control proporcional propuesto, `-999` activaría el fallo seguro (ventilador al máximo), que es el comportamiento correcto.

### 5.4 Sin watchdog

Cero ocurrencias de `wdt_enable` o similar. Si el lazo se bloquea, el rack queda sin ventilación y sin control de acceso hasta que alguien pulse reset.

---

## 6. Comparación con la placa que diseñé

| Aspecto | V3 (firmware) | ThyIntegrador (mi placa) |
|---|---|---|
| Componentes | 17 pines en uso | 13 componentes |
| Sensores | Temp, gas, luz | Solo temperatura |
| Actuadores | 2 servos, ventilador, buzzer, tira LED | 1 servo, ventilador, LED RGB |
| Control PWM ventilador | ❌ ON/OFF | ✅ Proporcional 26-38 °C |
| Watchdog | ❌ | ✅ |
| Checksum de trama | ❌ | ✅ |
| DRC | N/A (sin placa) | 0 violaciones |

**El V3 es más ambicioso en hardware. Mi placa es más rigurosa en control.**

---

## 7. Qué haría falta para unificar

Si el objetivo es que la placa sirva para el V3, hay que rediseñarla con:

| Añadir | Pin | Nota |
|---|---|---|
| Conector para sensor de gas | A1 | Analógico |
| Conector para LDR | A2 | Analógico |
| Conector para tira WS2812B | 44 | Datos, no PWM |
| Conector para segundo servo | 8 | — |
| Conector para buzzer | 11 | — |
| Conector para botón de salida | 3 | Con pull-up |
| 6 LEDs RGB discretos | 22-27 | O cambiar a pines PWM |

Eso son **7 conectores más** y una placa de unos 140 × 90 mm.

---

## 8. Lo que necesito para evaluar la placa de EasyEDA

1. **Exportar desde EasyEDA:** Archivo → Exportar → EasyEDA Pro (`.epro`) o Gerbers (`.zip`).
2. **Subirlo al repo** `ProyectoIntegradorV3` en una carpeta `hardware/`.
3. **O pasarme el enlace** del proyecto compartido de EasyEDA.

Con eso puedo revisar: número de capas, clearance, ancho de pistas, DRC, y si es fabricable a mano.
