# Tablero de cobertura — qué falta por cubrir

**Base:** 323 requisitos en `docs/requerimientos.md`
**Estado a la fecha:** solo existe firmware v1 del Subsistema B. Todo lo demás está por construir.

Leyenda: ✅ hecho · ⚠️ parcial · ❌ falta · 🔒 bloqueado (falta insumo)

---

## 1. Resumen ejecutivo

| Bloque | Requisitos | ✅ | ⚠️ | ❌ | % cubierto |
|--------|-----------|----|----|----|-----------|
| Electrónica I (REQ-ELE) | 30 | 8 | 2 | 20 | 27 % |
| Seguridad Informática (REQ-SEG) | 68 | 0 | 12 | 56 | 18 % |
| Arquitectura (REQ-ARQ) | 13 | 2 | 0 | 11 | 15 % |
| Stack (REQ-RES) | 26 | 0 | 0 | 26 | 0 % |
| Proceso (REQ-PRC) | 22 | 1 | 0 | 21 | 5 % |
| Pruebas (REQ-PRB) | 18 | 0 | 0 | 18 | 0 % |
| Entregables (REQ-DOC) | 20 | 1 | 0 | 19 | 5 % |
| No funcionales (REQ-NFR) | 33 | 0 | 0 | 33 | 0 % |
| **TOTAL** | **323** | **12** | **2** | **309** | **~4 %** |

**Conclusión:** el proyecto está en la fase de diseño. Falta prácticamente todo el software, la infraestructura y la PCB.

> **Actualización tras auditar `proyecto_seguridad.zip`:** el equipo sí tiene una aplicación de consola funcional (`main.py`, 689 líneas) que cubre parcialmente el bloque A y B de Seguridad Informática. Ver `docs/auditoria-codigo-recibido.md`. Los bloques C, D, E, F y G siguen en 0 %.

---

## 2. Electrónica I — 30 requisitos

### 2.1 Subsistema A: monitoreo ambiental y control PWM

| Req | Qué exige | Estado | Qué falta exactamente |
|-----|-----------|--------|----------------------|
| REQ-ELE-01 | Microcontrolador | ✅ | MEGA (pin 53 del RC522) |
| REQ-ELE-02 | Sensor T/H | ⚠️ | Usa **DHT11**; la guía pide BME280 o DHT22. Cambiar o justificar |
| REQ-ELE-03 | Calibración y estabilidad | ❌ | Filtro de media móvil + comparación con instrumento de referencia |
| REQ-ELE-04 | Etapa de potencia (MOSFET/transistor) | ❌ | **No existe.** Falta MOSFET IRLZ44N + resistencia de gate |
| REQ-ELE-05 | Diodo de protección 1N4007 | ❌ | No existe |
| REQ-ELE-06 | Control PWM | ❌ | **No hay `analogWrite` en el firmware** |
| REQ-ELE-07 | PWM proporcional a temperatura | ❌ | Falta la curva de control completa |
| REQ-ELE-08 | Visualización o transmisión | ✅ | Transmite `DHT,t,h` por serial |
| REQ-ELE-09 | Curva de control documentada | ❌ | Definir T_MIN/T_MAX, zona muerta, histéresis |
| REQ-ELE-10 | Fallo seguro del sensor | ❌ | Hoy imprime `ERROR` y sigue igual |
| REQ-ELE-11 | Mejoras opcionales | ❌ | Opcional |

### 2.2 Subsistema B: control de acceso

| Req | Qué exige | Estado | Qué falta exactamente |
|-----|-----------|--------|----------------------|
| REQ-ELE-12 | Lector RC522 | ✅ | Implementado |
| REQ-ELE-13 | Autorizada vs denegada | ✅ | Delega en Python vía `ACCESS,1/0` |
| REQ-ELE-14 | Servomotor | ✅ | SG90 en pin 6 |
| REQ-ELE-15 | LED RGB 4 estados | ❌ | **Solo hay verde y rojo.** Falta azul (reposo) y parpadeo (alerta) |
| REQ-ELE-16 | Diferenciación visual clara | ⚠️ | 2 de 4 estados |
| REQ-ELE-17 | Integración 1FA/2FA | ✅ | Espera autorización de Python |
| REQ-ELE-18 | Cierre temporizado | ✅ | 3000 ms |
| REQ-ELE-19 | Log de acceso | ✅ | Emite `ACCESO_AUTORIZADO`/`DENEGADO` |
| REQ-ELE-20 | Mejoras opcionales | ❌ | Opcional |
| REQ-ELE-21 | Puerta forzada | ❌ | Opcional |

### 2.3 PCB

| Req | Qué exige | Estado | Qué falta exactamente |
|-----|-----------|--------|----------------------|
| REQ-ELE-22 | Esquemático formal en EDA | ❌ | **Nada.** Diseñar en KiCad/EasyEDA |
| REQ-ELE-23 | Ruteo y distribución | ❌ | Nada |
| REQ-ELE-24 | DRC verificado sin cruces | ❌ | Nada |
| REQ-ELE-25 | Fabricación | ❌ | Nada |
| REQ-ELE-26 | Montaje y soldadura | ❌ | Nada |
| REQ-ELE-27 | Operatividad eléctrica | ❌ | Nada |
| REQ-ELE-28 | Al menos una PCB funcional | ❌ | Nada |
| REQ-ELE-29 | Pruebas operativas | ❌ | Nada |
| REQ-ELE-30 | Integración funcional de ambos subsistemas | ❌ | Imposible sin el Subsistema A |

**Puntaje en riesgo en Electrónica I: 2,0 (C2 PWM) + 2,5 (C3 RGB) + 1,5 (C4 diseño) + 2,5 (C5 fabricación) + 2,5 (C6 integración) = 11,0 de 15 pts.**

---

## 3. Seguridad Informática — 68 requisitos, 0 % cubierto

### 3.1 A. Identidades y autenticación (REQ-SEG-01..15)

| Req | Estado | Detalle |
|-----|--------|---------|
| REQ-SEG-01 | ⚠️ | `main.py` existe pero usa `mysql-connector-python`, no el conector `mariadb` |
| REQ-SEG-02 | ⚠️ | Solo crea un usuario de prueba; no hay CRUD real |
| REQ-SEG-03 | ❌ | Roles hardcodeados (`ROL_USUARIO = 3`), sin administración |
| REQ-SEG-04 | ✅ | Registro y validación de tarjetas RFID funcionan |
| REQ-SEG-05 | ⚠️ | Valida `activa` de tarjeta y `activo` de usuario |
| REQ-SEG-06 | ✅ | `bcrypt` con `gensalt()` |
| REQ-SEG-07 | ✅ | Salt automático por usuario |
| REQ-SEG-08..11 | ❌ | **Sin 2FA TOTP.** Campo `autenticacion` fijo en `'1FA'` |
| REQ-SEG-12..15 | ❌ | Sin secreto cifrado, sin anti-replay, sin bloqueo, sin recuperación |

### 3.2 B. Base de datos y aplicación (REQ-SEG-16..24)

| Req | Estado | Detalle |
|-----|--------|---------|
| REQ-SEG-16 | ❌ | Usuario `<usuario>`/`<contraseña>` con acceso total a un MySQL público |
| REQ-SEG-17 | ✅ | **Todas las consultas usan `%s` con tuplas.** Bien hecho |
| REQ-SEG-18 | ✅ | Resistente a SQLi por parametrización |
| REQ-SEG-19 | ⚠️ | Solo `try/except ValueError`; sin validar longitud ni rango |
| REQ-SEG-20 | ❌ | Sin RBAC: no hay verificación de permisos en ninguna parte |
| REQ-SEG-21 | ⚠️ | Login por RFID funciona; no hay login de aplicación |
| REQ-SEG-22 | ❌ | Una sola cuenta de BD para todo |
| REQ-SEG-23 | ❌ | Sin hardening; puerto 3306 expuesto a internet |
| REQ-SEG-24 | ⚠️ | Los errores se imprimen con detalle (`print("Error MySQL:", error)`) |

### 3.3 C. SSH (REQ-SEG-25..32)

| Falta | Detalle |
|-------|---------|
| Par de llaves | Sin generar |
| `PasswordAuthentication no` | Sin configurar |
| `PermitRootLogin no` | Sin configurar |
| Puerto no estándar | Sin definir |
| fail2ban | Sin instalar |
| Firewall | Sin configurar |

### 3.4 D. RADIUS / 802.1X (REQ-SEG-33..40)

| Falta | Detalle |
|-------|---------|
| FreeRADIUS instalado | No |
| Módulo SQL apuntando a MariaDB | No |
| Tablas RADIUS | No existen |
| AP compatible con 802.1X | 🔒 **Dependencia externa crítica** |
| VLAN de invitados aislada | No |

### 3.5 E. Disponibilidad (REQ-SEG-41..49)

| Falta | Detalle |
|-------|---------|
| Servidor en nube | 🔒 Sin aprovisionar |
| Replicación MariaDB | No configurada |
| Runbook de contingencia | No escrito |
| RTO/RPO medidos | No medidos |
| Conmutación demostrada | No probada |
| Respaldo y restauración | No probados |

### 3.6 F. Pruebas de seguridad (REQ-SEG-50..55)

Ninguna ejecutada. Falta definir herramienta de carga (JMeter/Locust/k6), escenario y umbrales.

### 3.7 G. Auditoría (REQ-SEG-56..68)

| Falta | Detalle |
|-------|---------|
| Tabla de auditoría | No existe |
| Logging estructurado JSON | No implementado |
| Rotación y retención | No definidas |
| Verificación de no-secretos | No ejecutada |
| Anonimización | No aplicada |

---

## 4. Arquitectura, stack y proceso

| Bloque | Falta |
|--------|-------|
| REQ-ARQ-01..04, 08..13 | Modelo de datos, capa de aplicación, servicio web local, replicación |
| REQ-ARQ-05, 06 | ✅ cumple: serial como interfaz, sin BD directa |
| REQ-ARQ-07 | ❌ Sin checksum ni autenticación de trama |
| REQ-RES-01..26 | Falta comprar/confirmar: BME280 o DHT22, MOSFET, 1N4007, LED RGB, insumos PCB, AP 802.1X, instancia cloud |
| REQ-PRC-01..04 | Diseño: arquitectura híbrida, esquemáticos, ruteo, modelo relacional |
| REQ-PRC-05..06 | Fabricación y pruebas unitarias |
| REQ-PRC-07..12 | Software: app, hashing, 2FA, consultas, middleware, logs |
| REQ-PRC-13..17 | Infraestructura: servidores, SSH, RADIUS, nube, replicación |
| REQ-PRC-18..21 | Pruebas integrales, simulación de fallo, auditoría, informe |

---

## 5. Requisitos no funcionales — 33, ninguno cubierto

Los más urgentes:

| Req | Qué exige | Estado |
|-----|-----------|--------|
| REQ-NFR-01 | Ningún secreto en logs/repo/informe | ❌ |
| REQ-NFR-13 | Lazo de control sin bloqueo | ❌ `readStringUntil` bloquea 1 s |
| REQ-NFR-14..18 | Cableado ordenado, etiquetado, accesibilidad, seguridad eléctrica | ❌ |
| REQ-NFR-19 | Código modular | ❌ |
| REQ-NFR-26 | Trazabilidad requisito→prueba→rúbrica | ✅ (documento de requerimientos) |
| REQ-NFR-29..33 | Encendido seguro, watchdog, recuperación tras corte | ❌ |

---

## 6. Entregables — 4, ninguno completo

| Entregable | Estado | Qué falta |
|-----------|--------|-----------|
| 1. Prototipo físico funcional | ❌ | PCB, cableado, montaje, etiquetado |
| 2. Informe técnico formal | ❌ | Los 8 apartados mínimos (REQ-DOC-02) |
| 3. Repositorio de código | ⚠️ | Estructura creada, contenido vacío |
| 4. Portafolio y demo en vivo | ❌ | 12 fichas de prueba, capturas, logs anonimizados |

---

## 7. Las 12 pruebas: ninguna ejecutada

| N° | Prueba | Estado | Bloqueada por |
|----|--------|--------|---------------|
| 1 | Lectura de variables ambientales | ⚠️ | Funciona con DHT11, falta calibración |
| 2 | Control proporcional PWM | ❌ | **No existe el control** |
| 3 | Acceso RFID autorizado/denegado | ⚠️ | Funciona, falta LED azul y log persistente |
| 4 | Validación 2FA TOTP | ❌ | No hay aplicación |
| 5 | Autenticación de usuarios y RBAC | ❌ | No hay aplicación |
| 6 | Consultas SQL parametrizadas | ❌ | No hay código |
| 7 | SSH por llaves | ❌ | No configurado |
| 8 | RADIUS 802.1X | ❌ | 🔒 Falta AP compatible |
| 9 | Restricción de red de invitados | ❌ | 🔒 Depende de 8 |
| 10 | Caída del servidor y contingencia | ❌ | 🔒 Falta servidor en nube |
| 11 | Prueba de disponibilidad | ❌ | No hay servicio que probar |
| 12 | Generación y análisis de logs | ❌ | No hay logs |

---

## 8. Bloqueos externos (no dependen del código)

| Bloqueo | Impacto | Alternativa |
|---------|---------|-------------|
| 🔒 AP sin soporte 802.1X | 2,0 pts + pruebas 8 y 9 | `hostapd` + `wpa_supplicant` en un equipo Linux |
| 🔒 Sin cuenta/instancia en nube | 3,0 pts + prueba 10 | VPS gratuito o máquina virtual simulando "nube" |
| 🔒 Sin insumos de PCB | 2,5 pts | Presupuesto para manufactura profesional |
| 🔒 Sin osciloscopio | Evidencia de prueba 2 | Analizador lógico barato o captura de duty por software |
| 🔒 Sin tarjetas RFID | Prueba 3 | Comprar llaveros MIFARE 13,56 MHz |

---

## 9. Plan de cierre por prioridad

### Semana 1 — desbloquear lo crítico
1. Comprar/confirmar: BME280 o DHT22, MOSFET IRLZ44N, 1N4007, LED RGB, ventilador DC.
2. Verificar si el AP del laboratorio soporta 802.1X (define si hay plan B).
3. Aprovisionar la instancia en nube.
4. Completar el firmware: PWM + LED RGB (ver `docs/auditoria-firmware-v1.md`).

### Semana 2 — PCB
5. Esquemático en KiCad con DRC.
6. Ruteo y fabricación.
7. Montaje y prueba de continuidad.

### Semana 3–4 — aplicación
8. `schema.sql` normalizado + `grants.sql`.
9. App Python: CRUD, Argon2id, 2FA TOTP, RBAC, consultas parametrizadas.
10. Middleware serial y logging estructurado.

### Semana 5–6 — infraestructura
11. SSH por llaves, firewall, fail2ban.
12. FreeRADIUS + MariaDB + 802.1X + VLAN invitados.
13. Replicación nube→local y runbook.

### Semana 7–8 — cierre
14. Ejecutar las 12 pruebas con ficha y evidencia.
15. Informe técnico (8 apartados).
16. Portafolio y ensayo de la demo en vivo.

---

## 10. Lo que hay que pedirles a los chicos

El ZIP ya llegó (estaba en `~/Descargas/proyecto_seguridad.zip`). Lo que falta pedir:

1. **El `schema.sql` de la base `seguridad`** — el código usa tablas `usuarios`, `tarjetas_rfid`,
   `eventos_acceso`, `intentos_login`, `lecturas_sensor`, pero no enviaron el DDL.
2. **Fotos del prototipo físico** (cableado, PCB si ya existe).
3. **Captura de `SHOW SLAVE STATUS`** si ya intentaron replicación.
4. **Salida de `freeradius -X`** si ya intentaron RADIUS.
5. **Confirmación del modelo de AP** del laboratorio (define si hay plan B con `hostapd`).
6. **Que cambien la contraseña de MySQL hoy** — `<usuario>`/`<contraseña>` en un servidor público es una brecha abierta.
