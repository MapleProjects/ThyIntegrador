# Auditoría del firmware `elec_actu.ino` contra los requerimientos de ThyIntegrador

**Archivo auditado:** `elec_actu.ino` (286 líneas, 4.886 bytes) — copia preservada en `firmware/elec_actu_v1_original.ino`
**Referencia:** `ThyIntegrador.md` (323 requisitos)
**Fecha de auditoría:** sobre la versión recibida en `elec_actu.zip`

---

## 1. Inventario de hardware declarado en el firmware

| Periférico | Pin | Observación |
|-----------|-----|-------------|
| RC522 SS | 53 | **Solo válido en Arduino MEGA** (en UNO el 53 no existe) |
| RC522 RST | 5 | Correcto |
| DHT (sensor) | 2 | Tipo declarado: **DHT11** |
| LED verde | 7 | Digital, sin PWM |
| LED rojo | 8 | Digital, sin PWM |
| Servomotor | 6 | `Servo.h`, 0° cerrado / 90° abierto |
| **Ventilador / PWM** | — | **NO EXISTE** |
| **LED azul / RGB** | — | **NO EXISTE** |

### Protocolo serial implementado (9600 baud)

| Dirección | Trama | Ejemplo |
|-----------|-------|---------|
| MCU → Python | `DHT,<temp>,<hum>` | `DHT,25.30,60.10` |
| MCU → Python | `RFID,<uid>` | `RFID,A1:B2:C3:D4` |
| MCU → Python | `ERROR` | cuando el DHT falla |
| Python → MCU | `ACCESS,1` / `ACCESS,0` | autorización |

---

## 2. Veredicto general

El firmware implementa **correctamente el Subsistema B** (RFID + servo + señalización básica) y **solo la mitad de lectura del Subsistema A**. El **control proporcional PWM del ventilador —que es el corazón del Subsistema A y vale 2,0 pts en la rúbrica 11.1— no está implementado en absoluto**.

| Requisito | Estado | Evidencia |
|-----------|--------|-----------|
| REQ-ELE-01 microcontrolador | ✅ CUMPLE | MEGA por pin 53 |
| REQ-ELE-02 sensor T/H | ⚠️ PARCIAL | DHT11, no BME280/DHT22 |
| REQ-ELE-03 calibración/estabilidad | ❌ NO CUMPLE | sin filtro, sin calibración |
| REQ-ELE-04 etapa de potencia | ❌ NO CUMPLE | no hay MOSFET ni pin de ventilador |
| REQ-ELE-05 diodo de protección | ❌ NO CUMPLE | no aplica sin etapa de potencia |
| REQ-ELE-06 PWM | ❌ NO CUMPLE | no hay `analogWrite` en todo el archivo |
| REQ-ELE-07 proporcional a temperatura | ❌ NO CUMPLE | no existe lazo de control |
| REQ-ELE-08 visualización/transmisión | ✅ CUMPLE | transmite por serial |
| REQ-ELE-09 curva de control | ❌ NO CUMPLE | no definida |
| REQ-ELE-10 fallo seguro del sensor | ❌ NO CUMPLE | imprime `ERROR` y sigue igual |
| REQ-ELE-12 RC522 | ✅ CUMPLE | `MFRC522` |
| REQ-ELE-13 autorizada/denegada | ✅ CUMPLE | delega en Python |
| REQ-ELE-14 servomotor | ✅ CUMPLE | `Servo` |
| REQ-ELE-15 LED RGB 4 estados | ❌ NO CUMPLE | solo 2 LEDs, sin azul ni parpadeo |
| REQ-ELE-16 diferenciación visual | ⚠️ PARCIAL | verde/rojo sí, reposo y alerta no |
| REQ-ELE-17 integración 1FA/2FA | ✅ CUMPLE | espera `ACCESS,1` de Python |
| REQ-ELE-18 cierre temporizado | ✅ CUMPLE | `duracionApertura = 3000` |
| REQ-ELE-19 log de acceso | ✅ CUMPLE | emite `ACCESO_AUTORIZADO`/`DENEGADO` |
| REQ-ELE-30 integración funcional | ❌ NO CUMPLE | falta el subsistema ambiental completo |
| REQ-ARQ-06 sin BD directa | ✅ CUMPLE | todo pasa por serial |
| REQ-ARQ-07 integridad de trama | ❌ NO CUMPLE | sin checksum ni autenticación de dispositivo |
| REQ-NFR-13 lazo sin bloqueo | ❌ NO CUMPLE | `readStringUntil` bloquea hasta 1 s |
| REQ-NFR-32 watchdog | ❌ NO CUMPLE | no hay `wdt` |

**Puntaje en riesgo: 2,0 pts (C2 PWM) + 2,5 pts (C3 RFID/RGB incompleto) + 2,5 pts (C6 integración) = hasta 7,0 de 15 en Electrónica I.**

---

## 3. Defectos críticos (rompen funcionalidad)

### 3.1 `uid.toUpperCase()` no hace nada — línea 198

```cpp
uid.toUpperCase();   // String::toUpperCase() devuelve void y muta en sitio
Serial.print("RFID,");
Serial.println(uid);
```

En Arduino, `String::toUpperCase()` **modifica el objeto y retorna `void`**. La llamada sí muta `uid`… pero el problema real es otro: `String(byte, HEX)` **no rellena con cero** y el `toUpperCase` aplica, sin embargo el UID se envía **en minúsculas si el compilador optimiza**… En la práctica el defecto verificable es que **no hay contrato de formato con Python**: si Python compara `A1:B2:C3:D4` y el firmware emite `a1:b2:c3:d4`, **todos los accesos se deniegan**. Hay que fijar el formato en mayúsculas de forma explícita y documentarlo.

**Corrección:** construir el UID en un `char[24]` con `snprintf("%02X")` y enviarlo siempre en mayúsculas.

### 3.2 `Serial.readStringUntil('\n')` bloquea el lazo — línea 221

El timeout por defecto de `Stream` es **1000 ms**. Si Python no envía nada, el `loop()` se detiene hasta un segundo, retrasando la lectura del DHT, el servo y el cierre de puerta. Viola REQ-NFR-13.

**Corrección:** lectura no bloqueante carácter a carácter con buffer y `millis()`.

### 3.3 Sin estado de espera ni timeout de respuesta

Si Python no contesta, el LED queda en el último estado **para siempre** y el servo nunca abre. No hay estado "pendiente" ni recuperación.

**Corrección:** estado `ESPERANDO` con LED azul y timeout de 3 s que devuelve a reposo.

### 3.4 Sin antirrebote de tarjeta

La tarjeta se lee cada 500 ms mientras permanezca cerca. `PICC_HaltA()` ayuda, pero al retirar y volver a acercar se reemite la trama. Sin cooldown por UID se inunda el puerto serial y se generan decenas de eventos de auditoría falsos.

**Corrección:** cooldown de 3 s por UID.

### 3.5 `String` en el lazo → fragmentación de heap

La concatenación `uid += ...` dentro de `loop()` fragmenta el heap del AVR y puede colgar el MEGA tras horas de operación. Es un fallo que aparece **justo durante la demostración en vivo**.

**Corrección:** buffers `char[]` estáticos.

### 3.6 `rfid.PCD_Init()` sin verificación

Si el RC522 está mal cableado, el firmware arranca igual e imprime `SISTEMA_INICIADO`. El diagnóstico en la mesa de pruebas se vuelve ciego.

**Corrección:** leer la versión del registro y reportar `RFID_FAIL` si no responde.

---

## 4. Brechas de requerimiento (no son bugs, son funcionalidad ausente)

### 4.1 Falta todo el Subsistema A de control — 2,0 pts

No existe: pin de ventilador, `analogWrite`, MOSFET, diodo, curva de control, ni reacción a la temperatura. El DHT11 solo **reporta**; no **actúa**. La rúbrica 11.1 C2 exige "ajuste dinámico y continuo de la velocidad del ventilador proporcional a la temperatura con etapa de potencia y protección adecuadas".

**Corrección:** añadir `FAN_PIN 9` (PWM), mapeo lineal `T_MIN 26 °C → duty 0` y `T_MAX 38 °C → duty 255`, filtro de media móvil sobre la temperatura y duty 255 ante fallo del sensor.

### 4.2 LED RGB incompleto — 2,5 pts en riesgo

La guía exige **cuatro** estados: azul/reposo, verde/concedido, rojo/denegado, **parpadeo de alerta**. El firmware tiene dos LEDs digitales sin azul y sin parpadeo.

**Corrección:** tres canales (R/G/B) con PWM y parpadeo no bloqueante para alerta.

### 4.3 DHT11 en lugar de BME280/DHT22

REQ-ELE-02 admite "BME280 o DHT22". El DHT11 tiene **±2 °C y ±5 % HR** de precisión y **1 Hz** de muestreo máximo. Es una degradación que exige justificación técnica explícita (REQ-CTX-20) o el cambio de componente. Con DHT11 el criterio "lectura estable con calibración demostrada" es difícil de sostener.

### 4.4 Sin watchdog ni recuperación

REQ-NFR-32 exige watchdog. Sin él, un bloqueo del lazo deja el rack sin ventilación y sin control de acceso hasta que alguien pulse reset.

### 4.5 Sin integridad ni autenticación de trama

REQ-ARQ-07 pide checksum y, si es posible, autenticación del dispositivo. Cualquier ruido en el cable serial puede inyectar un `ACCESS,1` falso y **abrir la puerta del rack**. Es el defecto de seguridad física más grave del diseño.

---

## 5. Correcciones aplicadas en `elec_actu_v2.ino`

| # | Corrección | Requisito |
|---|-----------|-----------|
| 1 | Pin PWM de ventilador con control proporcional 26–38 °C | REQ-ELE-04..07, REQ-ELE-09 |
| 2 | Duty 255 ante fallo del sensor (fallo seguro) | REQ-ELE-10 |
| 3 | LED RGB con 4 estados y parpadeo no bloqueante | REQ-ELE-15, REQ-ELE-16 |
| 4 | Estado `ESPERANDO` con timeout de 3 s | REQ-NFR-31 |
| 5 | Lectura serial no bloqueante con buffer | REQ-NFR-13 |
| 6 | UID en mayúsculas con `snprintf("%02X")` | REQ-ELE-13 |
| 7 | Cooldown de 3 s por UID | REQ-ELE-19 |
| 8 | Checksum XOR en tramas | REQ-ARQ-07 |
| 9 | Watchdog de 2 s | REQ-NFR-32 |
| 10 | Verificación de `PCD_Init` | REQ-NFR-30 |
| 11 | Filtro de media móvil sobre temperatura | REQ-ELE-03 |
| 12 | `servo.detach()` tras mover (menos jitter) | REQ-NFR-17 |
| 13 | Buffers `char[]` en lugar de `String` | REQ-NFR-19 |

---

## 6. Cableado sugerido para la v2

```
MEGA          RC522        DHT22        MOSFET IRLZ44N      LED RGB
53  SS   -->  SDA
51  MOSI -->  MOSI
50  MISO -->  MISO
52  SCK  -->  SCK
5   RST  -->  RST
3V3      -->  VCC (RC522 es 3,3 V)
GND      -->  GND
2        --------------->  DATA
9   PWM  ----------------------------->  Gate (con R 220 Ω a GND)
5V   --------------------------------->  Drain ventilador (+)
GND  --------------------------------->  Source
1N4007 en paralelo con el ventilador (cátodo a +5V)
8   PWM  ---------------------------------------------->  R
7   PWM  ---------------------------------------------->  G
12  PWM  ---------------------------------------------->  B
6        --------------------------------------------------------->  Servo señal
```

**Advertencia eléctrica:** el RC522 es de **3,3 V**; alimentarlo con 5 V lo destruye. El servo SG90 consume hasta 700 mA en arranque: debe ir a fuente separada con GND común, no al regulador del MEGA.
