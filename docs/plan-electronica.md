# Plan de ejecución — Parte electrónica

**Alcance:** firmware, diseño de PCB, fabricación y soldadura. No incluye software, infraestructura ni maqueta.
**Inicio:** miércoles 30 de diciembre de 2026 · **Entrega:** lunes 4 de enero de 2027, por la mañana
**Horas:** 40 h · **Precio:** USD 150 + materiales

---

## 1. Decisión sobre el sensor: se queda el DHT11

El cliente ya tiene un DHT11 y la guía admite "BME280 o DHT22". Usar DHT11 es una **desviación** que hay que justificar por escrito (REQ-CTX-20) y compensar técnicamente, porque el criterio C1 de la rúbrica pide "lectura estable con calibración y estabilidad demostrada" y vale 2,0 puntos.

### 1.1 Justificación que va en el informe

> Se emplea el sensor DHT11 por disponibilidad previa del componente en el inventario del equipo, evitando el costo y el tiempo de importación de un BME280. Para compensar su menor resolución (±2 °C, ±5 % HR) se implementa un filtro de media móvil de 8 muestras, una calibración por offset contra termómetro de referencia y una cadencia de muestreo de 2,5 s, respetando el límite de 1 Hz del sensor. La precisión resultante es suficiente para el lazo de control proporcional, cuyo rango de operación es de 26 a 38 °C.

### 1.2 Cómo se compensa la precisión

| Problema del DHT11 | Mitigación | Dónde se demuestra |
|---|---|---|
| Resolución 1 °C en temperatura | Media móvil de 8 muestras → resolución efectiva ~0,3 °C | Prueba 1 |
| ±2 °C de exactitud absoluta | Offset de calibración contra termómetro de mercurio o digital de referencia | Prueba 1 |
| ±5 % HR | Se reporta como valor indicativo, no se usa en el lazo de control | Prueba 1 |
| Máximo 1 lectura/s | Cadencia de 2,5 s (margen 2,5×) | Prueba 1 |
| Lecturas `NaN` esporádicas | Reintento inmediato + descarte de la muestra | Prueba 1 |
| Sin histéresis natural | Zona muerta de 1 °C en la curva de control | Prueba 2 |

**Procedimiento de calibración (30 min, día 1):**
1. Poner el DHT11 junto a un termómetro de referencia en el mismo ambiente.
2. Esperar 10 minutos de estabilización.
3. Tomar 20 lecturas y promediar.
4. Calcular `offset = referencia − promedio_medido`.
5. Grabar el offset en el firmware como constante `CAL_OFFSET`.
6. Repetir la medición y verificar que el error baja de ±2 °C a ±0,5 °C.

Esa tabla y ese procedimiento son la evidencia de "calibración demostrada".

---

## 2. Pinout definitivo

El firmware v1 tiene un problema que hay que corregir antes de diseñar la PCB: **los pines PWM no están asignados**. El MEGA 2560 tiene 15 pines PWM repartidos en 6 timers, y hay que evitar los que usa la librería `Servo`.

### 2.1 Mapa de timers del MEGA 2560

| Timer | Pines PWM | Uso |
|---|---|---|
| Timer0 | 4, 13 | **Reservado** por `millis()` — no tocar |
| Timer1 | 11, 12 | Libre |
| Timer2 | 9, 10 | Libre |
| Timer3 | 2, 3, 5 | Libre (2 y 5 se usan como digital) |
| Timer4 | 6, 7, 8 | Libre |
| Timer5 | 44, 45, 46 | **Ocupado por `Servo.h`** — no tocar |

### 2.2 Asignación final

| Función | Pin | Tipo | Timer | Nota |
|---|---|---|---|---|
| RC522 SS | 53 | Digital | — | Solo existe en MEGA |
| RC522 RST | 5 | Digital | — | |
| RC522 SPI | 50, 51, 52 | SPI | — | MISO, MOSI, SCK |
| DHT11 DATA | 2 | Digital | — | Con pull-up 10 kΩ |
| **Ventilador PWM** | **9** | **PWM** | Timer2 | **Nuevo** |
| **LED RGB — Rojo** | **11** | **PWM** | Timer1 | **Nuevo** |
| **LED RGB — Verde** | **12** | **PWM** | Timer1 | **Nuevo** |
| **LED RGB — Azul** | **3** | **PWM** | Timer3 | **Nuevo** |
| Servomotor | 6 | PWM | Timer4 | Se mantiene |
| Alimentación RC522 | 3V3 | — | — | **Nunca 5 V** |

**Cambios respecto al firmware v1:** se eliminan los LEDs discretos de los pines 7 y 8 y se reemplazan por un LED RGB de cátodo común en 11, 12 y 3. El ventilador entra en el pin 9.

### 2.3 Etapa de potencia del ventilador

```
MEGA pin 9 ──[ 220 Ω ]── Gate IRLZ44N
                          │
GND ──────────────────────┼── Source
                          │
+5 V ──[ Ventilador ]─────┼── Drain
              │           │
              └──[ 1N4007 ]──┘   (cátodo a +5 V, ánodo a Drain)
```

- **IRLZ44N** es un MOSFET de canal N *logic level*: abre con 5 V del GPIO, no necesita driver.
- **1N4007** en paralelo con el ventilador, cátodo al positivo: absorbe el pico inductivo al apagar.
- **Resistencia de 220 Ω** en el gate: limita la corriente de conmutación.
- **Resistencia de 10 kΩ** del gate a GND: evita que el MOSFET abra por ruido cuando el pin está flotando (durante el arranque).

**Si el ventilador es de 12 V:** alimentarlo de fuente externa y unir el GND con el del MEGA. El MOSFET conmuta igual.

### 2.4 LED RGB de cátodo común

```
MEGA pin 11 ──[ 220 Ω ]── Ánodo Rojo
MEGA pin 12 ──[ 220 Ω ]── Ánodo Verde
MEGA pin 3  ──[ 220 Ω ]── Ánodo Azul
Cátodo común ──────────── GND
```

Cuatro estados según la guía:

| Estado | R | G | B | Condición |
|---|---|---|---|---|
| Reposo | 0 | 0 | 255 | Sistema en espera |
| Acceso concedido | 0 | 255 | 0 | UID autorizado + 2FA válido |
| Acceso denegado | 255 | 0 | 0 | UID no autorizado o 2FA inválido |
| Alerta | 255 | 255 | 0 | Parpadeo 2 Hz ante puerta forzada o fallo |

---

## 3. BOM definitivo (sin BME280)

### 3.1 Ya lo tienen — no se compra

| Componente | Cantidad | Estado |
|---|---|---|
| Arduino MEGA 2560 | 1 | En uso |
| Lector RFID RC522 | 1 | En uso |
| Sensor DHT11 | 1 | En uso |
| Servomotor SG90 | 1 | En uso |
| Protoboard y cables dupont | — | En uso |

### 3.2 Falta comprar

| Componente | Cant. | USD unit. | USD total |
|---|---|---|---|
| MOSFET IRLZ44N | 1 | 1,50 | 1,50 |
| Diodo 1N4007 | 2 | 0,10 | 0,20 |
| LED RGB cátodo común (5 mm) | 1 | 0,50 | 0,50 |
| Resistencia 220 Ω 1/4 W | 4 | 0,05 | 0,20 |
| Resistencia 10 kΩ 1/4 W | 2 | 0,05 | 0,10 |
| Ventilador DC 5 V (o 12 V) | 1 | 4,00 | 4,00 |
| Placa virgen PCB 10×15 cm | 1 | 2,50 | 2,50 |
| Ácido férrico o persulfato | 1 | 3,00 | 3,00 |
| Estaño 60/40, flux, malla | 1 | 4,00 | 4,00 |
| Terminales y headers | — | 2,00 | 2,00 |
| Borne de alimentación | 1 | 1,50 | 1,50 |
| **TOTAL** | | | **19,50** |

**Sin BME280.** El ahorro respecto al plan anterior es de USD 3,50.

---

## 4. Cronograma de la electrónica

### Día 1 — Miércoles 30 de diciembre · Desbloqueo y firmware

| Hora | Tarea | Evidencia |
|---|---|---|
| 08:00–09:00 | Comprar componentes de la lista 3.2 | Factura |
| 09:00–10:00 | Calibrar el DHT11 contra referencia | Tabla de 20 lecturas + offset |
| 10:00–13:00 | Firmware v2: PWM proporcional, LED RGB, watchdog, checksum | Código compilado |
| 14:00–17:00 | Prueba en protoboard del lazo PWM con ventilador real | Oscilograma o captura de duty |
| 17:00–19:00 | Prueba del LED RGB con los 4 estados | Video corto |

**Entregable del día:** firmware v2 funcionando en protoboard con ventilador y LED RGB.

### Día 2 — Jueves 31 de diciembre · Diseño de PCB

| Hora | Tarea | Evidencia |
|---|---|---|
| 08:00–11:00 | Esquemático en KiCad con todos los componentes | PDF del esquemático |
| 11:00–15:00 | Ruteo de pistas, una capa si es posible | Captura del PCB |
| 15:00–16:00 | DRC y corrección de violaciones | Reporte DRC en cero |
| 16:00–18:00 | Exportar Gerbers y máscara de fabricación | Archivos Gerber |
| 18:00–19:00 | Imprimir la máscara en papel y verificar escala | Foto de la plantilla |

**Entregable del día:** diseño completo con DRC limpio y Gerbers listos.

### Día 3 — Viernes 1 de enero · Fabricación

| Hora | Tarea | Evidencia |
|---|---|---|
| 08:00–10:00 | Transferir la máscara a la placa virgen | Foto del planchado |
| 10:00–12:00 | Atacar con ácido férrico | Foto del revelado |
| 12:00–13:00 | Neutralizar, limpiar y secar | Foto de la placa limpia |
| 14:00–16:00 | Perforar con taladro de banco | Foto de la placa perforada |
| 16:00–18:00 | Prueba de continuidad en todas las pistas | Tabla de continuidad |
| 18:00–19:00 | Estañar pistas y proteger | Foto final |

**Entregable del día:** placa fabricada, perforada y verificada eléctricamente.

### Día 4 — Sábado 2 de enero · Soldadura y montaje

| Hora | Tarea | Evidencia |
|---|---|---|
| 08:00–10:00 | Soldar zócalos y headers | Foto de la placa |
| 10:00–12:00 | Soldar resistencias, diodo y MOSFET | Foto de detalle |
| 12:00–13:00 | Soldar LED RGB y bornera | Foto de detalle |
| 14:00–16:00 | Montar el MEGA y conectar el RC522 | Foto del conjunto |
| 16:00–18:00 | Prueba de humo: encendido sin componentes | Medición de voltajes |
| 18:00–19:00 | Prueba funcional completa en la placa | Video de los 4 estados |

**Entregable del día:** placa soldada y funcionando con el firmware v2.

### Día 5 — Domingo 3 de enero · Pruebas y evidencias

| Hora | Tarea | Evidencia |
|---|---|---|
| 08:00–10:00 | Prueba 1: lectura de variables ambientales | Captura serial + tabla |
| 10:00–12:00 | Prueba 2: control proporcional PWM | Oscilograma + tabla de duty |
| 12:00–13:00 | Prueba 3: acceso RFID autorizado y denegado | Video + log |
| 14:00–16:00 | Prueba 6: consultas parametrizadas (con el software) | Captura |
| 16:00–18:00 | Fichas de prueba con capturas | 4 fichas completas |
| 18:00–19:00 | Revisión de soldaduras y limpieza | Foto final |

**Entregable del día:** las 4 pruebas de electrónica ejecutadas con evidencia.

### Mañana del lunes 4 — Cierre

| Hora | Tarea |
|---|---|
| 07:00–09:00 | Ensayo de la demostración en vivo |
| 09:00–10:00 | Entrega del prototipo y las fichas |

---

## 5. Cómo se maneja el trabajo con el cliente

### 5.1 Lo que el cliente debe entregar el día 1

1. **El Arduino MEGA, el RC522, el DHT11 y el servo** — si no los tiene en mano el miércoles 30, el firmware no se puede probar contra hardware real.
2. **Los USD 19,50 de materiales** o los componentes comprados.
3. **Confirmación del voltaje del ventilador** (5 V o 12 V) antes de comprar.
4. **La maqueta o carcasa** — no está en el alcance, la consigue el cliente.

### 5.2 Puntos de control

| Momento | Qué se muestra | Qué decide el cliente |
|---|---|---|
| Miércoles 30, 19:00 | Firmware en protoboard | Aprueba el comportamiento del lazo |
| Jueves 31, 19:00 | Esquemático y PCB en KiCad | Aprueba el diseño antes de fabricar |
| Viernes 1, 19:00 | Placa fabricada | Verifica que no hay pistas cortadas |
| Sábado 2, 19:00 | Placa soldada funcionando | Aprueba el montaje |
| Domingo 3, 19:00 | Fichas de prueba | Recibe las evidencias |

**Regla:** si el cliente no aprueba el diseño del jueves, no se fabrica el viernes. Fabricar sin aprobación es tirar 12 horas.

### 5.3 Qué pasa si algo falla

| Riesgo | Probabilidad | Plan B |
|---|---|---|
| La placa no sale bien del ácido | Media | Repetir el viernes por la tarde (hay 4 h de margen) |
| El ventilador no arranca con el MOSFET | Baja | Verificar el gate; si es de 12 V, fuente externa |
| El DHT11 da lecturas erráticas | Media | Filtro más agresivo + reintento; documentar |
| El RC522 no responde | Baja | Verificar 3,3 V y soldaduras del header |
| Falta tiempo para la PCB | Media | **Entregar en protoboard con el diseño documentado**: se pierden 2,5 pts de fabricación pero se conservan los 1,5 de diseño |

### 5.4 Lo que NO se hace

- Maqueta, carcasa o estructura física.
- Software, base de datos, RADIUS o replicación.
- Informe técnico completo (solo la sección de electrónica).
- Compras: el cliente provee los materiales o adelanta el dinero.

---

## 6. Puntaje que se cubre

| Criterio de la rúbrica 11.1 | Pts | Cómo se cubre |
|---|---|---|
| C1 · Adquisición de variables ambientales | 2,0 | DHT11 calibrado con media móvil y offset |
| C2 · Control proporcional PWM | 2,0 | MOSFET + diodo + curva 26–38 °C |
| C3 · RFID, servomotor y señalización RGB | 2,5 | RC522 + SG90 + LED RGB de 4 estados |
| C4 · Diseño esquemático y PCB | 1,5 | KiCad con DRC limpio |
| C5 · Fabricación y montaje | 2,5 | Placa fabricada y soldada |
| C6 · Integración funcional | 2,5 | Depende del software del cliente |
| C7 · Documentación técnica | 2,0 | Parcial: solo la sección de electrónica |
| **Total alcanzable** | **15,0** | **~12,5 sin el software** |

Con el DHT11 bien calibrado y documentado, el C1 se sostiene. Sin la calibración, ese criterio queda en riesgo.
