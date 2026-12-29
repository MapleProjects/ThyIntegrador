# Requerimientos — Smart Data Center (Proyecto Integrador Electrónica I + Seguridad Informática)

> Documento derivado del PDF `Proyecto_Integrador_Seg_Inf_Electronica_I_Sep.pdf` (v2.0, 9 páginas).
> Cada requisito cita la línea del texto fuente para trazabilidad. Ver `00-mapa-documento.md` para el índice de lectura.

## Convenciones

| Campo | Significado |
|-------|-------------|
| **ID** | `REQ-<bloque>-<n>`. Bloques: `CTX` (contexto/objetivos), `ELE` (Electrónica I), `SEG` (Seguridad Informática), `INT` (articulación interdisciplinaria), `ARQ` (arquitectura), `RES` (stack/herramientas), `PRC` (proceso/etapas), `PRB` (pruebas), `EVA` (evaluación), `DOC` (entregables/documentación), `NFR` (no funcional), `RST` (restricción), `SUP` (supuesto), `DEP` (dependencia), `RIS` (riesgo). |
| **Prioridad** | `MUST` = obligatorio explícito en la guía · `SHOULD` = exigido por rúbrica o por coherencia técnica · `MAY` = mejora opcional con puntaje complementario. |
| **Verificación** | Cómo se demuestra el cumplimiento (prueba de la matriz, evidencia, inspección). |

---

## Índice

1. [Contexto y alcance del sistema](#1-contexto-y-alcance-del-sistema-fuente-líneas-1100)
2. [Electrónica I](#2-requisitos-del-componente-electrónica-i-15-puntos--fuente-líneas-101127)
3. [Seguridad Informática](#3-requisitos-del-componente-seguridad-informática-15-puntos--fuente-líneas-128158)
4. [Articulación interdisciplinaria](#4-requisitos-de-articulación-interdisciplinaria--fuente-líneas-169181)
5. [Arquitectura tecnológica](#5-requisitos-de-arquitectura-tecnológica--fuente-líneas-182202)
6. [Stack tecnológico](#6-requisitos-de-stack-tecnológico--fuente-líneas-203245)
7. [Etapas de implementación](#7-requisitos-de-proceso-etapas-de-implementación--fuente-líneas-246263)
8. [Matriz de pruebas](#8-requisitos-de-verificación-matriz-de-pruebas--fuente-líneas-266372)
9. [Criterios de aceptación y pesos](#9-criterios-de-aceptación-y-pesos--fuente-líneas-373477)
10. [Entregables](#10-requisitos-de-entregables--fuente-líneas-478491)
11. [Requisitos no funcionales](#11-requisitos-no-funcionales)
12. [Restricciones, supuestos y riesgos](#12-restricciones-supuestos-dependencias-y-riesgos)
13. [Glosario](#13-glosario-técnico)
14. [Criterios de aceptación por asignatura](#14-criterios-de-aceptación-por-asignatura)
15. [Matriz de trazabilidad](#15-matriz-de-trazabilidad)
16. [Requisitos derivados de la relectura](#16-requisitos-derivados-de-la-pasada-recursiva-de-cobertura)
17. [Resumen cuantitativo](#17-resumen-cuantitativo-del-documento-de-requerimientos)

---

## 1. Contexto y alcance del sistema (fuente: líneas 1–100)

### 1.1 Identificación y metadatos del proyecto (líneas 1–32)

| Dato | Valor |
|------|-------|
| Título | Diseño e implementación de un prototipo de Data Center inteligente con monitoreo ambiental, control de acceso electrónico y mecanismos de seguridad informática |
| Nombre corto | Smart Data Center: monitoreo, automatización y seguridad de infraestructura tecnológica |
| Carrera | Tecnología Superior en Administración de Infraestructura y Plataformas Tecnológicas |
| Asignaturas principales | Electrónica I (15 pts) y Seguridad Informática (15 pts) |
| Asignaturas articuladoras | Gestión de Bases de Datos, Data Center y Cloud Computing |
| Docente responsable | Ing. Jonnathan F. Nivicela A. |
| Coordinación de carrera | Ing. Ma. Belén Toledo I. |
| Laboratorio / sede | Campus Balzay |
| Periodo académico | Septiembre 2026 – Febrero 2027 |
| Fecha de presentación | 14 de septiembre de 2026 |
| Versión del documento | 2.0 |

**REQ-CTX-01 (MUST)** — El proyecto debe entregarse como **un solo prototipo integrado** que cubra simultáneamente las dos asignaturas principales; no se admiten dos proyectos separados. *Verificación:* demostración única en vivo con ambos componentes operando (línea 8–24).

**REQ-CTX-02 (MUST)** — El prototipo debe articular explícitamente las tres asignaturas articuladoras (Gestión de Bases de Datos, Data Center, Cloud Computing) sin duplicar puntaje: su aporte es de sustento técnico del diseño (líneas 25–26, 384–386).

### 1.2 Necesidades de negocio que el sistema debe satisfacer (líneas 33–46)

Cada necesidad del antecedente se convierte en un requisito de alto nivel verificable:

| ID | Necesidad declarada (línea) | Requisito de alto nivel | Prioridad |
|----|-----------------------------|-------------------------|-----------|
| REQ-CTX-03 | "supervisar continuamente las variables ambientales (temperatura y humedad) para evitar fallas por sobrecalentamiento" (37–38) | Monitoreo ambiental continuo de temperatura y humedad con capacidad de reacción automática | MUST |
| REQ-CTX-04 | "controlar rigurosamente el acceso físico a los racks mediante mecanismos electrónicos de autenticación" (38–39) | Control de acceso físico electrónico al rack/puerta con autenticación | MUST |
| REQ-CTX-05 | "administrar de forma segura las identidades y privilegios del personal técnico" (39–40) | Gestión de identidades, roles y privilegios con almacenamiento seguro de credenciales | MUST |
| REQ-CTX-06 | "proteger los servicios digitales contra ataques informáticos" (40–41) | Endurecimiento de la aplicación y de la base de datos frente a ataques (SQLi, fuerza bruta, acceso no autorizado) | MUST |
| REQ-CTX-07 | "garantizar una alta disponibilidad" (41) | Esquema de alta disponibilidad con servidor secundario y conmutación ante fallos | MUST |
| REQ-CTX-08 | "trazabilidad integral de todos los eventos del sistema" (41–42) | Auditoría centralizada de eventos físicos, lógicos y de red | MUST |

**REQ-CTX-09 (MUST)** — La solución debe ser **seguridad en capas**: física (acceso al rack), ambiental (temperatura/humedad), lógica (aplicación/BD) y de red (802.1X, firewall, SSH). Ninguna capa puede quedar sin implementar (líneas 44–46).

### 1.3 Objetivos (líneas 56–76)

**REQ-CTX-10 (MUST)** — Objetivo general: diseñar e implementar un prototipo **funcional** de Data Center inteligente que integre (a) monitoreo ambiental con control proporcional, (b) control de acceso electrónico, (c) gestión centralizada de identidades y (d) mecanismos de seguridad, disponibilidad y auditoría (58–61).

Derivación de los 4 objetivos específicos en requisitos de primer nivel:

| ID | Objetivo específico (línea) | Requisitos derivados |
|----|-----------------------------|----------------------|
| REQ-CTX-11 | Dos subsistemas electrónicos integrados **en PCB**: adquisición ambiental con control PWM de ventilación y control de acceso físico por RFID + servomotor + LED RGB (63–65) | REQ-ELE-01 … REQ-ELE-30 |
| REQ-CTX-12 | Aplicación administrativa en **Python** vinculada a **MariaDB** con **1FA/2FA TOTP**, protección criptográfica de credenciales y consultas parametrizadas (66–68) | REQ-SEG-01 … REQ-SEG-20 |
| REQ-CTX-13 | Seguridad perimetral, acceso remoto **SSH con llaves asimétricas** y **802.1X con FreeRADIUS integrado con MariaDB** (69–71) | REQ-SEG-21 … REQ-SEG-40 |
| REQ-CTX-14 | Continuidad y trazabilidad: **replicación** nube↔local, pruebas controladas de disponibilidad y **registro centralizado de logs** (72–75) | REQ-SEG-41 … REQ-SEG-60 |

### 1.4 Alcance del prototipo y criterio de flexibilidad (líneas 77–100)

**REQ-CTX-15 (MUST)** — El entregable físico es un **prototipo funcional** de circuitos, PCB y servicios ensamblados, identificados y documentados. **No se exige** maqueta arquitectónica, estética ni decorativa de alto costo (78–81).

**REQ-CTX-16 (MUST)** — El alojamiento puede ser de bajo costo (cajas plásticas adaptadas, cartón, cartulina dúplex, contenedores modulares), pero debe valorarse positivamente: **orden del cableado, etiquetado visible, accesibilidad de componentes, seguridad eléctrica y facilidad de mantenimiento** (82–85). → Se detalla en REQ-NFR-10 … REQ-NFR-14.

**REQ-CTX-17 (MUST)** — Criterio transversal de flexibilidad: las arquitecturas, modelos de componentes, tablas, campos, circuitos y herramientas de la guía son **recomendaciones de referencia, no especificaciones cerradas**. Se admiten alternativas equivalentes, hardware ampliado, tablas/campos adicionales y herramientas complementarias **solo si se cumplen las cinco condiciones (a)–(e)** (87–96):

| Condición | Requisito derivado |
|-----------|--------------------|
| (a) cumplir plenamente objetivos y requisitos funcionales obligatorios | REQ-CTX-18 |
| (b) mantener estándares de seguridad, estabilidad e interoperabilidad | REQ-CTX-19 |
| (c) justificar técnicamente cada decisión en el informe técnico | REQ-CTX-20 |
| (d) no omitir ni eliminar ninguna funcionalidad mínima | REQ-CTX-21 |
| (e) documentar con precisión la arquitectura final implementada | REQ-CTX-22 |

**REQ-CTX-18 (MUST)** — Toda sustitución de componente debe demostrar equivalencia funcional frente al requisito original (p. ej. ESP32 en lugar de Arduino UNO, siempre que mantenga adquisición ambiental, PWM y control de acceso).

**REQ-CTX-19 (MUST)** — La alternativa elegida no puede degradar seguridad, estabilidad ni interoperabilidad respecto de la referencia (p. ej. cambiar MariaDB por PostgreSQL exige replicación, roles y RADIUS-SQL equivalentes).

**REQ-CTX-20 (MUST)** — Cada decisión de sustitución debe quedar registrada en el informe técnico con justificación (sección de decisiones de diseño).

**REQ-CTX-21 (MUST)** — Ninguna funcionalidad mínima puede eliminarse aunque se amplíe el alcance.

**REQ-CTX-22 (MUST)** — La arquitectura final implementada debe documentarse con precisión (diagrama + descripción de capas + inventario de componentes).

**REQ-CTX-23 (MAY)** — Funcionalidad avanzada o mejora técnica adicional otorga **puntaje complementario**, sin exceder el tope de 15 pts por asignatura y **sin eximir** del cumplimiento de los requisitos mínimos (97–99, 384–389).

### 1.5 Descomposición recursiva de los objetivos específicos (líneas 56–76)

Cada objetivo específico se descompone en sub-requisitos atómicos verificables. Esta es la base de la recursión: un objetivo → N requisitos → M criterios de verificación.

**OE-1 · Dos subsistemas electrónicos integrados en PCB (líneas 63–65)**

| ID | Sub-requisito | Prioridad |
|----|---------------|-----------|
| REQ-CTX-24 | Existen **dos** subsistemas electrónicos diferenciados e identificables (ambiental y acceso), no uno solo | MUST |
| REQ-CTX-25 | Ambos subsistemas están **integrados en placa de circuito impreso (PCB)** fabricada, no solo en protoboard | MUST |
| REQ-CTX-26 | El subsistema ambiental adquiere variables ambientales y ejecuta **control PWM de ventilación** | MUST |
| REQ-CTX-27 | El subsistema de acceso ejecuta control de acceso físico mediante **RFID + servomotor + señalización LED RGB** | MUST |

**OE-2 · Aplicación administrativa Python + MariaDB (líneas 66–68)**

| ID | Sub-requisito | Prioridad |
|----|---------------|-----------|
| REQ-CTX-28 | La aplicación administrativa está escrita en **Python** y vinculada a **MariaDB** | MUST |
| REQ-CTX-29 | Implementa autenticación multifactor **1FA + 2FA TOTP** | MUST |
| REQ-CTX-30 | Aplica **protección criptográfica de credenciales** (hash adaptativo con salt) | MUST |
| REQ-CTX-31 | Usa **consultas parametrizadas** en todo acceso a datos | MUST |

**OE-3 · Seguridad perimetral, SSH por llaves y 802.1X (líneas 69–71)**

| ID | Sub-requisito | Prioridad |
|----|---------------|-----------|
| REQ-CTX-32 | Se configuran **mecanismos de seguridad perimetral** (firewall/segmentación) | MUST |
| REQ-CTX-33 | El acceso remoto administrativo es **SSH con llaves asimétricas** | MUST |
| REQ-CTX-34 | La autenticación de red inalámbrica es **802.1X mediante FreeRADIUS integrado con MariaDB** | MUST |

**OE-4 · Continuidad operativa y trazabilidad (líneas 72–75)**

| ID | Sub-requisito | Prioridad |
|----|---------------|-----------|
| REQ-CTX-35 | Existe **replicación de base de datos** entre servidor principal en la nube y servidor secundario local GNU/Linux | MUST |
| REQ-CTX-36 | Se ejecutan **pruebas controladas de disponibilidad** | MUST |
| REQ-CTX-37 | Existe **registro centralizado de eventos (logs)** | MUST |

**REQ-CTX-38 (MUST)** — Los cuatro objetivos específicos son acumulativos: el incumplimiento de uno no se compensa con la excelencia en otro, porque cada uno alimenta criterios distintos de las rúbricas 11.1 y 11.2.

---

## 2. Requisitos del componente Electrónica I (15 puntos) — fuente líneas 101–127

### 2.1 Subsistema A — Monitoreo ambiental y control proporcional (líneas 103–116)

**REQ-ELE-01 (MUST)** — Debe existir un **microcontrolador** que gobierne el subsistema ambiental. Referencia: Arduino UNO o MEGA; se admite opción equivalente **fundamentada** (línea 104).

**REQ-ELE-02 (MUST)** — El microcontrolador debe adquirir **temperatura y humedad** de forma **continua** mediante sensor ambiental. Referencia: BME280 o DHT22 (líneas 104–105).

**REQ-ELE-03 (MUST)** — La adquisición debe ser **estable y calibrada**: lectura sin saltos erráticos, con calibración demostrada (rúbrica 11.1, criterio 1, 2,0 pts, líneas 393–399).

**REQ-ELE-04 (MUST)** — Debe existir una **etapa de potencia** con transistor o MOSFET que permita gobernar un **ventilador DC** (líneas 105–106).

**REQ-ELE-05 (MUST)** — La etapa de potencia debe incluir **diodo de protección** (referencia 1N4007) contra la fuerza contraelectromotriz del ventilador (líneas 105–106, 213).

**REQ-ELE-06 (MUST)** — La velocidad del ventilador se controla por **PWM** (modulación por ancho de pulso) (línea 106).

**REQ-ELE-07 (MUST)** — El ciclo de trabajo PWM debe ser **proporcional a la temperatura** medida: a mayor temperatura, mayor velocidad; ajuste **dinámico y continuo**, no por umbrales discretos (líneas 106–107, rúbrica 400–403).

**REQ-ELE-08 (MUST)** — Debe existir **visualización local** de las lecturas **o** transmisión de lecturas hacia el sistema supervisor (línea 107). Se recomienda implementar ambas.

**REQ-ELE-09 (SHOULD)** — La curva de control debe estar definida explícitamente (temperatura mínima → PWM mínimo, temperatura máxima → PWM 100 %, zona muerta, histéresis) y documentada en el informe.

**REQ-ELE-10 (SHOULD)** — Debe existir un comportamiento seguro ante fallo del sensor (PWM a valor seguro, alerta visual y registro de evento) para no dejar el rack sin ventilación.

**REQ-ELE-11 (MAY)** — Mejoras admitidas: pantalla OLED/LCD local, registro histórico de temperatura/humedad, alertas por umbral.

### 2.2 Subsistema B — Control electrónico de acceso (líneas 117–123)

**REQ-ELE-12 (MUST)** — Debe existir un **lector RFID RC522** (o equivalente) que identifique **tarjetas/llaveros** por UID (línea 117).

**REQ-ELE-13 (MUST)** — El sistema debe distinguir entre **tarjetas autorizadas** y **no autorizadas** según el UID registrado (matriz de pruebas N°3, líneas 289–304).

**REQ-ELE-14 (MUST)** — Debe existir un **servomotor** (referencia SG90) que actúe como **cerradura electromecánica** del rack/puerta, simulando la apertura y el cierre (líneas 118–119).

**REQ-ELE-15 (MUST)** — Debe existir **señalización visual con LED RGB** con al menos cuatro estados (líneas 119–122):

| Estado | Color / patrón | Condición |
|--------|----------------|-----------|
| Reposo | Azul | Sistema en espera, sin lectura |
| Acceso concedido | Verde | UID autorizado + 2FA válido |
| Acceso denegado | Rojo | UID no autorizado o 2FA inválido |
| Alerta | Parpadeo | Condición de alarma (puerta forzada, intentos repetidos, fallo) |

**REQ-ELE-16 (MUST)** — La diferenciación visual entre estados debe ser **clara** (rúbrica 11.1, criterio 3, 2,5 pts, líneas 404–409).

**REQ-ELE-17 (MUST)** — El subsistema de acceso debe **integrarse con la aplicación administrativa** para validar accesos **1FA y 2FA (TOTP)** (líneas 122–123). El microcontrolador **no** valida credenciales por sí solo.

**REQ-ELE-18 (MUST)** — El servomotor debe **retornar a posición cerrada** tras la concesión (apertura temporizada), evitando dejar el rack abierto indefinidamente.

**REQ-ELE-19 (SHOULD)** — Debe registrarse cada evento de acceso (UID, resultado, timestamp) en el sistema supervisor (matriz N°3, evidencia "log registrado", línea 304).

**REQ-ELE-20 (MAY)** — Mejoras opcionales admitidas explícitamente: **teclado matricial**, **pantalla OLED/LCD**, **sensor de puerta abierta** (líneas 122–123).

**REQ-ELE-21 (MAY)** — Si se añade sensor de puerta, debe generar evento de "puerta forzada" y activar el patrón de parpadeo de alerta.

### 2.3 Diseño y fabricación de PCB (líneas 124–127)

**REQ-ELE-22 (MUST)** — Es **obligatorio** el **diseño esquemático formal** en software EDA (KiCad / EasyEDA) (línea 124).

**REQ-ELE-23 (MUST)** — Es obligatorio el **ruteo de pistas** y la **distribución de componentes** en la placa (línea 124).

**REQ-ELE-24 (MUST)** — El diseño debe pasar las **reglas de diseño (DRC) verificadas** en el software EDA, sin cruces erróneos (rúbrica 11.1, criterio 4, 1,5 pts, líneas 410–415).

**REQ-ELE-25 (MUST)** — La PCB debe **fabricarse** por método químico, CNC o manufactura profesional (línea 125).

**REQ-ELE-26 (MUST)** — La PCB debe **perforarse, montarse y soldarse** con soldaduras **limpias y firmes** y montaje sólido de componentes (rúbrica 11.1, criterio 5, 2,5 pts, líneas 416–419).

**REQ-ELE-27 (MUST)** — Debe demostrarse **operatividad eléctrica comprobada** de la placa fabricada (continuidad, voltajes, ausencia de cortos) (línea 419).

**REQ-ELE-28 (MUST)** — Se exige **al menos una PCB funcional** para los subsistemas electrónicos desarrollados (línea 126). Se recomienda una placa por subsistema.

**REQ-ELE-29 (MUST)** — Deben ejecutarse **pruebas operativas** sobre la placa montada (línea 126).

**REQ-ELE-30 (MUST)** — La integración funcional debe demostrar **operación conjunta** de monitoreo ambiental y acceso físico, con **comunicación serial/red fluida** hacia el sistema supervisor (rúbrica 11.1, criterio 6, 2,5 pts, líneas 420–424).

---

## 3. Requisitos del componente Seguridad Informática (15 puntos) — fuente líneas 128–158

### 3.1 A. Gestión de identidades y autenticación (líneas 129–134)

**REQ-SEG-01 (MUST)** — Debe desarrollarse una **aplicación administrativa en Python** vinculada a **MariaDB** (línea 130).

**REQ-SEG-02 (MUST)** — La aplicación debe permitir **administrar usuarios**: alta, baja, modificación, consulta y estado (activo/inactivo/bloqueado) (línea 130).

**REQ-SEG-03 (MUST)** — La aplicación debe permitir **administrar roles** y asignarlos a usuarios (línea 130).

**REQ-SEG-04 (MUST)** — La aplicación debe permitir **administrar tarjetas RFID** (registro de UID, asignación a usuario, revocación, estado) (línea 130).

**REQ-SEG-05 (MUST)** — La aplicación debe administrar **estados** de usuarios, tarjetas y accesos (línea 130).

**REQ-SEG-06 (MUST)** — Las contraseñas se almacenan con **algoritmos adaptativos**: **Argon2id o bcrypt con salt automático** (líneas 131–132). Prohibido texto claro, MD5, SHA-1 o SHA-256 simple.

**REQ-SEG-07 (MUST)** — El **salt debe ser único por usuario** y generado automáticamente (rúbrica 11.2, criterio 2, líneas 440–444).

**REQ-SEG-08 (MUST)** — Debe implementarse **2FA TOTP** compatible con aplicaciones autenticadoras tipo **Google Authenticator** (líneas 132–134).

**REQ-SEG-09 (MUST)** — El flujo de autenticación debe ser **1FA → 2FA**: primero credencial (usuario+contraseña), luego código temporal (matriz N°4, líneas 305–310).

**REQ-SEG-10 (MUST)** — Un **token expirado o inválido debe ser rechazado** explícitamente (matriz N°4, evidencia "denegación ante token expirado", línea 310).

**REQ-SEG-11 (MUST)** — El flujo 2FA debe estar **operativo** y **rechazar accesos inválidos** (rúbrica 11.2, criterio 1, 2,5 pts, líneas 435–439).

**REQ-SEG-12 (SHOULD)** — El secreto TOTP debe enrolarse una sola vez, mostrarse como QR/otpauth URI y almacenarse **cifrado** en la base de datos, nunca en claro.

**REQ-SEG-13 (SHOULD)** — Debe existir **anti-replay** del código TOTP (un mismo código no puede reutilizarse dentro de su ventana de validez).

**REQ-SEG-14 (SHOULD)** — Debe existir **política de bloqueo** por intentos fallidos (ver REQ-SEG-38) y registro de cada intento.

**REQ-SEG-15 (SHOULD)** — Debe existir un mecanismo de **recuperación/regeneración** de secreto TOTP controlado por rol administrativo y auditado.

### 3.2 B. Seguridad de bases de datos y aplicaciones (líneas 135–138)

**REQ-SEG-16 (MUST)** — Aplicar el **principio de menor privilegio** en MariaDB: la cuenta usada por la aplicación **no** puede ser `root` ni tener `GRANT`, `DROP` o `FILE` innecesarios (línea 135–136).

**REQ-SEG-17 (MUST)** — **Uso estricto de consultas SQL parametrizadas/preparadas** en el 100 % de las operaciones (líneas 136–137). Prohibida la concatenación de cadenas para formar SQL.

**REQ-SEG-18 (MUST)** — Las consultas parametrizadas deben ser **resistentes a SQLi**: un payload como `' OR '1'='1` se trata como **dato literal** sin alterar la lógica (matriz N°6, líneas 317–321).

**REQ-SEG-19 (MUST)** — Debe existir **validación de entradas** (tipo, longitud, formato, rango) en todos los formularios y en la capa de servicio (línea 137).

**REQ-SEG-20 (MUST)** — Debe implementarse **control de acceso basado en roles (RBAC)**: cada rol ve y ejecuta solo lo permitido (línea 138).

**REQ-SEG-21 (MUST)** — El inicio de sesión debe funcionar con credenciales correctas, erróneas y con distintos roles asignados, mostrando el panel respectivo **sin almacenar texto plano** (matriz N°5, líneas 311–316).

**REQ-SEG-22 (SHOULD)** — Debe existir separación de cuentas de BD por función (aplicación, RADIUS, replicación, auditoría) con privilegios mínimos diferenciados.

**REQ-SEG-23 (SHOULD)** — Debe existir **hardening de MariaDB**: `local_infile=0`, sin usuarios anónimos, sin base `test`, bind-address restringido, TLS para conexiones remotas.

**REQ-SEG-24 (SHOULD)** — Los errores mostrados al usuario no deben revelar detalles internos (stack traces, nombres de tablas, versiones).

### 3.3 C. Administración segura mediante SSH (líneas 139–142)

**REQ-SEG-25 (MUST)** — La gestión remota de los servidores GNU/Linux debe hacerse **exclusivamente** mediante **pares de llaves asimétricas** (pública/privada) (líneas 140–141).

**REQ-SEG-26 (MUST)** — El acceso SSH **con contraseña debe estar deshabilitado** (`PasswordAuthentication no`, `ChallengeResponseAuthentication no`) (línea 141).

**REQ-SEG-27 (MUST)** — Debe **restringirse el ingreso no autorizado a cuentas privilegiadas**: `PermitRootLogin no`, `AllowUsers`/`AllowGroups` explícito, `sudo` auditado (línea 142).

**REQ-SEG-28 (MUST)** — La verificación debe demostrar: sesión establecida con llave privada autorizada y **`Permission denied (publickey)`** al intentar con contraseña (matriz N°7, líneas 322–326).

**REQ-SEG-29 (MUST)** — Debe configurarse **puerto SSH asegurado** (no el 22 por defecto) (rúbrica 11.2, criterio 3, líneas 454–456).

**REQ-SEG-30 (SHOULD)** — La llave privada debe protegerse con passphrase y permisos `600`; las llaves públicas en `authorized_keys` con `700/600`.

**REQ-SEG-31 (SHOULD)** — Debe existir protección contra fuerza bruta (fail2ban o equivalente) y registro de intentos fallidos.

**REQ-SEG-32 (SHOULD)** — Debe existir **seguridad perimetral**: firewall (ufw/nftables/security group) con política por defecto deny y solo puertos necesarios abiertos (línea 69).

### 3.4 D. Autenticación de red mediante RADIUS (líneas 143–146)

**REQ-SEG-33 (MUST)** — Desplegar y configurar **FreeRADIUS integrado con MariaDB** mediante su módulo SQL (líneas 143–144).

**REQ-SEG-34 (MUST)** — La validación de usuarios y políticas de red debe operar bajo **802.1X / WPA2-Enterprise** con un **punto de acceso compatible** (líneas 144–145).

**REQ-SEG-35 (MUST)** — Debe existir **diferenciación de perfiles**: usuarios autorizados (red corporativa) vs **red de invitados** (líneas 145–146).

**REQ-SEG-36 (MUST)** — La evidencia debe incluir **`Access-Accept` en `freeradius -X`** y asociación exitosa del cliente al SSID institucional (matriz N°8, líneas 327–336).

**REQ-SEG-37 (MUST)** — Debe demostrarse **aislamiento y segmentación** entre usuarios corporativos e invitados: tráfico bloqueado por firewall/VLAN aislada (matriz N°9, líneas 338–345).

**REQ-SEG-38 (SHOULD)** — El esquema RADIUS debe soportar EAP-TTLS/PAP o PEAP/MSCHAPv2 con las tablas `radcheck`, `radreply`, `radusergroup`, `radacct` y accounting activo.

**REQ-SEG-39 (SHOULD)** — Debe existir un **secreto compartido** robusto entre AP y RADIUS, y `radtest` documentado como prueba de humo.

**REQ-SEG-40 (SHOULD)** — Los usuarios de RADIUS deben poder gestionarse desde la misma base MariaDB que administra la aplicación (fuente única de identidad).

### 3.5 E. Disponibilidad y contingencia (líneas 147–150)

**REQ-SEG-41 (MUST)** — Implementar un **esquema híbrido**: servidor **principal en la nube** + servidor **secundario local GNU/Linux** (líneas 147–149).

**REQ-SEG-42 (MUST)** — Configurar **replicación de base de datos MariaDB** del principal al secundario (línea 149).

**REQ-SEG-43 (MUST)** — Establecer **procedimientos de contingencia** documentados (runbook de conmutación) (línea 150).

**REQ-SEG-44 (MUST)** — Definir y **medir métricas RTO/RPO** (línea 150).

**REQ-SEG-45 (MUST)** — **Demostrar la conmutación ante fallos**: detención forzada del servicio principal y conmutación a la réplica local, con **continuidad de operaciones y datos actualizados** (matriz N°10, líneas 347–353).

**REQ-SEG-46 (MUST)** — La replicación debe ser **funcional nube→local** y la conmutación demostrada con métricas de recuperación (rúbrica 11.2, criterio 5, 3,0 pts, líneas 462–466).

**REQ-SEG-47 (SHOULD)** — La replicación debe monitorearse (`SHOW SLAVE STATUS` / `Seconds_Behind_Master`) con alerta ante retraso o error.

**REQ-SEG-48 (SHOULD)** — Debe existir **respaldo** (dump/mariabackup) con restauración probada y política de retención.

**REQ-SEG-49 (SHOULD)** — La conmutación debe poder ejecutarse en un tiempo objetivo declarado (p. ej. RTO ≤ 5 min) y con pérdida de datos acotada (RPO declarado).

### 3.6 F. Pruebas controladas de seguridad (líneas 151–153)

**REQ-SEG-50 (MUST)** — Ejecutar **pruebas controladas de concurrencia y carga** para validar la resiliencia del servicio (líneas 151–152).

**REQ-SEG-51 (MUST)** — Ejecutar **pruebas de inyección SQL en formularios** (línea 152).

**REQ-SEG-52 (MUST)** — **Validar las políticas de bloqueo** (línea 153).

**REQ-SEG-53 (MUST)** — Las pruebas de carga deben reportar **latencia, tasa de éxito y tiempos de respuesta** (matriz N°11, líneas 354–362).

**REQ-SEG-54 (MUST)** — Las pruebas deben ejecutarse de forma **ética y controlada**, analizando latencia, disponibilidad de recursos y umbrales de servicio (rúbrica 11.2, criterio 6, 1,0 pt, líneas 467–469).

**REQ-SEG-55 (SHOULD)** — Documentar herramienta usada (JMeter, Locust, k6, ab), escenario, número de usuarios concurrentes, duración y resultados.

### 3.7 G. Auditoría de eventos mediante logs (líneas 154–157)

**REQ-SEG-56 (MUST)** — Registro **estructurado** de: **accesos físicos**, **intentos de inicio de sesión exitosos y fallidos**, **transacciones administrativas** y **eventos de red** (líneas 154–156).

**REQ-SEG-57 (MUST)** — **Prohibición expresa** de registrar en los archivos de log: **contraseñas en texto claro**, **semillas TOTP** y **llaves privadas** (líneas 156–157).

**REQ-SEG-58 (MUST)** — La evidencia debe ser **trazas estructuradas sin secretos**, inspeccionando logs de aplicación, base de datos, RADIUS y sistema (matriz N°12, líneas 363–371).

**REQ-SEG-59 (MUST)** — La bitácora debe ser **integral** (física + lógica + red) y servir para **análisis de incidentes** (rúbrica 11.2, criterio 7, 2,5 pts, líneas 470–474).

**REQ-SEG-60 (SHOULD)** — Formato recomendado: JSON estructurado con campos `timestamp`, `event_type`, `actor`, `source_ip`, `result`, `correlation_id`; rotación y retención definidas.

**REQ-SEG-61 (SHOULD)** — Los logs deben ser **a prueba de manipulación** (append-only, permisos restringidos, hash encadenado o envío a colector central).

**REQ-SEG-62 (SHOULD)** — Debe existir **anonimización** de datos personales en los logs entregados como evidencia (entregable 4, línea 489).

---

## 4. Requisitos de articulación interdisciplinaria — fuente líneas 169–181

### 4.1 Aporte de Gestión de Bases de Datos (líneas 170–172)

**REQ-INT-01 (MUST)** — El modelo relacional debe estar **normalizado** (mínimo 3FN) y documentado con diagrama entidad-relación (línea 170).

**REQ-INT-02 (MUST)** — El esquema debe estar **optimizado**: índices en claves foráneas y columnas de búsqueda, tipos de dato adecuados, sin redundancia (línea 170).

**REQ-INT-03 (MUST)** — Deben configurarse **permisos y roles granulares** en MariaDB (GRANT por tabla/columna/operación) (línea 171).

**REQ-INT-04 (MUST)** — Debe aplicarse **hardening de MariaDB** (ver REQ-SEG-23) (línea 171).

**REQ-INT-05 (MUST)** — Debe diseñarse una **tabla (o conjunto de tablas) de auditoría de eventos** con los campos necesarios para reconstruir un incidente (línea 172).

### 4.2 Aporte de Data Center (líneas 174–176)

**REQ-INT-06 (MUST)** — Debe existir **distribución física** definida del prototipo, con criterios de ubicación de componentes (línea 174).

**REQ-INT-07 (MUST)** — Debe existir **canalización y peinado ordenado** del cableado de **red y energía** (línea 174–175).

**REQ-INT-08 (MUST)** — Debe existir **dimensionamiento de refrigeración** coherente con el volumen del prototipo y la capacidad del ventilador (línea 175).

**REQ-INT-09 (MUST)** — Debe existir **monitoreo térmico del rack** (que es precisamente el Subsistema A) (línea 175).

**REQ-INT-10 (MUST)** — Debe existir un criterio de **continuidad operativa** del centro de datos documentado (línea 176).

### 4.3 Aporte de Cloud Computing (líneas 178–180)

**REQ-INT-11 (MUST)** — Debe documentarse el **aprovisionamiento** del servidor principal en nube pública (proveedor, instancia, SO, recursos) (línea 178).

**REQ-INT-12 (MUST)** — Debe documentarse la **configuración y seguridad** del servidor en nube (grupos de seguridad, firewall, SSH por llaves, actualizaciones) (línea 179).

**REQ-INT-13 (MUST)** — Debe existir **conectividad híbrida segura** entre la nube y la sede local (VPN/WireGuard/SSH tunnel/TLS) (línea 179).

**REQ-INT-14 (MUST)** — Debe existir **sincronización de datos** nube→local (replicación MariaDB) (línea 180).

---

## 5. Requisitos de arquitectura tecnológica — fuente líneas 182–202

### 5.1 Capa de persistencia y datos (líneas 185–187)

**REQ-ARQ-01 (MUST)** — **MariaDB** es el núcleo central de: identidades, credenciales cifradas con algoritmos adaptativos, llaves RFID, permisos RBAC y bitácoras de auditoría (líneas 185–187).

**REQ-ARQ-02 (MUST)** — Las credenciales almacenadas deben estar **cifradas/hasheadas con algoritmos adaptativos**; ningún secreto en claro en la base (línea 186).

**REQ-ARQ-03 (SHOULD)** — El modelo de datos mínimo debe incluir: `usuarios`, `roles`, `usuario_rol`, `tarjetas_rfid`, `accesos`, `eventos_auditoria`, `lecturas_ambientales`, `dispositivos`, tablas RADIUS (`radcheck`, `radreply`, `radusergroup`, `radacct`).

### 5.2 Capa de aplicación y middleware (líneas 188–192)

**REQ-ARQ-04 (MUST)** — La aplicación en **Python** gestiona: lógica de autenticación **1FA/2FA (TOTP)**, **validación de privilegios** y **procesamiento de solicitudes de acceso** (líneas 188–190).

**REQ-ARQ-05 (MUST)** — La comunicación con el hardware debe ser por **interfaces seriales seguras** o **servicios web locales** (línea 190).

**REQ-ARQ-06 (MUST)** — **Prohibido** que los microcontroladores se conecten **directamente a la base de datos** (líneas 191–192). Todo acceso a datos pasa por la aplicación.

**REQ-ARQ-07 (SHOULD)** — El canal serial debe tener al menos verificación de integridad (checksum/CRC) y, si es posible, autenticación del dispositivo (token compartido) para evitar inyección de tramas.

**REQ-ARQ-08 (SHOULD)** — Si se usa servicio web local, debe exponerse solo en `localhost`/red interna, con autenticación y sin endpoints de escritura anónimos.

### 5.3 Autenticación de red AAA (líneas 193–195)

**REQ-ARQ-09 (MUST)** — **FreeRADIUS** consulta usuarios y permisos almacenados en **MariaDB** mediante su **módulo SQL** (líneas 193–194).

**REQ-ARQ-10 (MUST)** — La autenticación de clientes inalámbricos es **802.1X** a través de un **punto de acceso institucional** (línea 195).

### 5.4 Infraestructura híbrida y gestión segura (líneas 196–199)

**REQ-ARQ-11 (MUST)** — El servidor principal en la nube **sincroniza datos hacia** el servidor secundario local GNU/Linux mediante **replicación de bases de datos** (líneas 196–198).

**REQ-ARQ-12 (MUST)** — **Ambos servidores** se administran **exclusivamente por SSH con autenticación basada en llaves criptográficas** (líneas 198–199).

**REQ-ARQ-13 (SHOULD)** — La dirección de replicación debe ser explícita (nube = master, local = slave) y documentada con el diagrama de flujo.

---

## 6. Requisitos de stack tecnológico — fuente líneas 203–245

La guía declara estos recursos como **referencia**, admitiendo equivalentes técnicamente justificados (REQ-CTX-17). Aun así, el stack mínimo debe cubrir las siguientes capacidades:

### 6.1 Hardware electrónico y PCB (líneas 208–218)

| ID | Requisito | Referencia admitida |
|----|-----------|---------------------|
| REQ-RES-01 | Microcontrolador con suficientes GPIO/PWM y ADC | Arduino UNO / MEGA / equivalente fundamentado |
| REQ-RES-02 | Sensor ambiental de temperatura y humedad | BME280 (I²C) o DHT22 (digital) |
| REQ-RES-03 | Ventilador DC | 5 V o 12 V según etapa de potencia |
| REQ-RES-04 | Elemento de conmutación de potencia | MOSFET (p. ej. IRLZ44N) o transistor BJT (TIP120/2N2222) |
| REQ-RES-05 | Diodo de protección | 1N4007 o equivalente |
| REQ-RES-06 | Lector RFID 13,56 MHz | RC522 (SPI) |
| REQ-RES-07 | Servomotor de simulación de cerradura | SG90 o equivalente |
| REQ-RES-08 | LED RGB con resistencias limitadoras | Cátodo/ánodo común |
| REQ-RES-09 | Insumos de PCB | Placa virgen, ácido/CNC, estaño, flux, terminales |

**REQ-RES-10 (MUST)** — Todo componente sustituido debe declararse en el informe con su equivalente y la justificación técnica (REQ-CTX-20).

### 6.2 Software y desarrollo (líneas 219–233)

| ID | Requisito | Referencia admitida |
|----|-----------|---------------------|
| REQ-RES-11 | Lenguaje de la aplicación administrativa | **Python 3** |
| REQ-RES-12 | Hashing de contraseñas | `bcrypt` o `argon2-cffi` |
| REQ-RES-13 | Generación/validación TOTP | `pyotp` |
| REQ-RES-14 | Conector de base de datos | `mariadb` connector (o `mysqlclient`/`PyMySQL` justificado) |
| REQ-RES-15 | Comunicación serial | `pyserial` |
| REQ-RES-16 | Motor de base de datos | **MariaDB Server** |
| REQ-RES-17 | Diseño esquemático y PCB | **KiCad** o **EasyEDA** |
| REQ-RES-18 | IDE/entorno embebido | Arduino IDE o PlatformIO |

**REQ-RES-19 (SHOULD)** — El repositorio debe incluir `requirements.txt` (o `pyproject.toml`) con versiones fijadas y un `README` de instalación reproducible.

### 6.3 Infraestructura y redes (líneas 234–245)

| ID | Requisito | Referencia admitida |
|----|-----------|---------------------|
| REQ-RES-20 | Servidor principal en nube pública | AWS / GCP / Azure / VPS |
| REQ-RES-21 | Servidor secundario local | GNU/Linux Ubuntu o Debian |
| REQ-RES-22 | Servidor AAA | **FreeRADIUS** con módulo SQL |
| REQ-RES-23 | Servidor SSH | **OpenSSH** |
| REQ-RES-24 | Punto de acceso | AP compatible con 802.1X / WPA2-Enterprise (o WPA3-Enterprise) |

**REQ-RES-25 (MUST)** — El AP debe soportar **802.1X** real contra un RADIUS externo; un AP de laboratorio sin soporte Enterprise no cumple REQ-SEG-34.

**REQ-RES-26 (SHOULD)** — Si no se dispone de AP físico, se admite `hostapd` + `wpa_supplicant` en un equipo GNU/Linux como AP 802.1X equivalente, documentando la sustitución.

---

## 7. Requisitos de proceso: etapas de implementación — fuente líneas 246–263

Las cinco etapas son la **secuencia mínima de trabajo** y cada una produce artefactos verificables.

### 7.1 Etapa 1 — Diseño y modelado (líneas 247–249)

**REQ-PRC-01 (MUST)** — Definir la **arquitectura híbrida** (diagrama de despliegue nube + local + hardware).
**REQ-PRC-02 (MUST)** — Elaborar **diagramas esquemáticos** en software EDA.
**REQ-PRC-03 (MUST)** — Realizar el **ruteo de la placa PCB**.
**REQ-PRC-04 (MUST)** — Diseñar el **modelo relacional normalizado** en MariaDB.

### 7.2 Etapa 2 — Fabricación y pruebas electrónicas (líneas 250–252)

**REQ-PRC-05 (MUST)** — **Fabricar, perforar, montar y soldar** la PCB.
**REQ-PRC-06 (MUST)** — Ejecutar **pruebas unitarias** de: adquisición de sensores, control PWM y módulo RFID/servomotor/LED.

### 7.3 Etapa 3 — Software e integración de seguridad (líneas 253–255)

**REQ-PRC-07 (MUST)** — Programar el **sistema administrativo en Python**.
**REQ-PRC-08 (MUST)** — Implementar **hashing seguro** de contraseñas.
**REQ-PRC-09 (MUST)** — Implementar el **módulo 2FA (TOTP)**.
**REQ-PRC-10 (MUST)** — Implementar **consultas parametrizadas**.
**REQ-PRC-11 (MUST)** — Implementar el **middleware de comunicación serial/red**.
**REQ-PRC-12 (MUST)** — Implementar los **logs**.

### 7.4 Etapa 4 — Infraestructura, servicios de red y alta disponibilidad (líneas 256–259)

**REQ-PRC-13 (MUST)** — Configurar los **servidores GNU/Linux**.
**REQ-PRC-14 (MUST)** — **Endurecer SSH por llaves**.
**REQ-PRC-15 (MUST)** — Integrar **FreeRADIUS con MariaDB** para 802.1X.
**REQ-PRC-16 (MUST)** — **Desplegar el servidor en la nube**.
**REQ-PRC-17 (MUST)** — Configurar la **replicación hacia el servidor local**.

### 7.5 Etapa 5 — Pruebas integrales, contingencia y documentación (líneas 260–262)

**REQ-PRC-18 (MUST)** — Ejecutar **rigurosamente la matriz de pruebas** (las 12 pruebas de la sección 10).
**REQ-PRC-19 (MUST)** — **Simular el fallo** del servidor principal.
**REQ-PRC-20 (MUST)** — **Auditar las bitácoras**.
**REQ-PRC-21 (MUST)** — **Consolidar el informe técnico final**.

**REQ-PRC-22 (SHOULD)** — Cada etapa debe cerrar con evidencia fechada (foto, captura, log, medición) que alimente el portafolio del entregable 4.

---

## 8. Requisitos de verificación: matriz de pruebas — fuente líneas 266–372

Cada prueba de la guía se convierte en un **requisito de verificación** con procedimiento y evidencia obligatoria. Ninguna prueba puede omitirse: la rúbrica de la Etapa 5 exige "ejecución rigurosa de la matriz de pruebas" (REQ-PRC-18).

### REQ-PRB-01 · Lectura de variables ambientales (líneas 273–280)
- **Objetivo:** comprobar la adquisición de datos térmicos y de humedad.
- **Procedimiento:** lectura y procesamiento de variables en el microcontrolador.
- **Evidencia esperada:** salida en monitor serial / display con **valores coherentes**.
- **Criterio de aceptación:** valores dentro de rango físico razonable (p. ej. 15–40 °C, 20–90 % HR en ambiente de laboratorio), sin `NaN`, sin saltos de más de 5 °C entre muestras consecutivas.
- **Requisitos cubiertos:** REQ-ELE-02, REQ-ELE-03, REQ-ELE-08.

### REQ-PRB-02 · Control proporcional de ventilador (PWM) (líneas 281–288)
- **Objetivo:** verificar el ajuste **gradual** de velocidad ante variaciones de temperatura.
- **Procedimiento:** aplicar **gradiente térmico controlado** y medir el **ciclo de trabajo**.
- **Evidencia esperada:** **variación dinámica de RPM** y **oscilograma/PWM registrado**.
- **Criterio de aceptación:** al menos 3 puntos de operación distintos con duty cycle monótonamente creciente respecto de la temperatura; captura de osciloscopio o analizador lógico.
- **Requisitos cubiertos:** REQ-ELE-04, REQ-ELE-05, REQ-ELE-06, REQ-ELE-07, REQ-ELE-09.

### REQ-PRB-03 · Acceso RFID autorizado y denegado (líneas 289–304)
- **Objetivo:** validar apertura física y rechazo según UID registrado.
- **Procedimiento:** aproximación de tarjetas **autorizadas** y **no autorizadas** al lector.
- **Evidencia esperada:** **giro del servomotor**, **cambio de color en LED RGB** y **log registrado**.
- **Criterio de aceptación:** autorizada → servo abre + LED verde + registro; no autorizada → servo permanece cerrado + LED rojo + registro de denegación.
- **Requisitos cubiertos:** REQ-ELE-12, REQ-ELE-13, REQ-ELE-14, REQ-ELE-15, REQ-ELE-16, REQ-ELE-18, REQ-ELE-19.

### REQ-PRB-04 · Validación de 2FA (TOTP) (líneas 305–310)
- **Objetivo:** verificar el segundo factor de autenticación basado en tiempo.
- **Procedimiento:** ingresar código temporal desde la app autenticadora **tras el 1FA**.
- **Evidencia esperada:** **confirmación de token válido** y **denegación ante token expirado**.
- **Criterio de aceptación:** token vigente → acceso; token de ventana anterior/futura → rechazo; token reutilizado → rechazo (REQ-SEG-13).
- **Requisitos cubiertos:** REQ-SEG-08, REQ-SEG-09, REQ-SEG-10, REQ-SEG-11, REQ-ELE-17.

### REQ-PRB-05 · Autenticación de usuarios de aplicación (líneas 311–316)
- **Objetivo:** comprobar inicio de sesión con contraseñas seguras y RBAC.
- **Procedimiento:** login con credenciales **correctas**, **erróneas** y con **roles asignados**.
- **Evidencia esperada:** **acceso concedido al panel respectivo** y **sin almacenar texto plano**.
- **Criterio de aceptación:** cada rol accede solo a su panel; inspección de la tabla de usuarios muestra hash con prefijo identificable (`$argon2id$` o `$2b$`) y salt distinto por usuario.
- **Requisitos cubiertos:** REQ-SEG-01, REQ-SEG-06, REQ-SEG-07, REQ-SEG-20, REQ-SEG-21.

### REQ-PRB-06 · Consultas SQL parametrizadas (líneas 317–321)
- **Objetivo:** demostrar mitigación efectiva contra inyecciones SQL.
- **Procedimiento:** inyección de payloads (ej. `' OR '1'='1`) en campos de entrada.
- **Evidencia esperada:** **rechazo del payload como dato literal sin alteración lógica**.
- **Criterio de aceptación:** el payload no devuelve registros no autorizados, no genera error SQL visible y queda registrado como intento fallido.
- **Requisitos cubiertos:** REQ-SEG-17, REQ-SEG-18, REQ-SEG-19, REQ-SEG-24.

### REQ-PRB-07 · Acceso SSH seguro por llaves (líneas 322–326)
- **Objetivo:** verificar acceso remoto restringido **exclusivamente** a pares de claves.
- **Procedimiento:** conexión con llave privada autorizada e intento con contraseña.
- **Evidencia esperada:** **sesión establecida por llave** y **`Permission denied` por contraseña**.
- **Criterio de aceptación:** `ssh -i id_ed25519 user@host` entra; `ssh user@host` con password falla; `root` no puede entrar directamente.
- **Requisitos cubiertos:** REQ-SEG-25, REQ-SEG-26, REQ-SEG-27, REQ-SEG-28, REQ-SEG-29.

### REQ-PRB-08 · Autenticación Wi-Fi RADIUS (802.1X) (líneas 327–336)
- **Objetivo:** comprobar autenticación empresarial mediante FreeRADIUS y MariaDB.
- **Procedimiento:** conectar dispositivo cliente al SSID institucional ingresando credenciales.
- **Evidencia esperada:** **paquetes `Access-Accept` en `freeradius -X`** y **asociación exitosa**.
- **Criterio de aceptación:** credenciales válidas → Access-Accept + IP asignada; credenciales inválidas → Access-Reject; evidencia de la traza RADIUS.
- **Requisitos cubiertos:** REQ-SEG-33, REQ-SEG-34, REQ-SEG-36, REQ-SEG-38, REQ-SEG-39.

### REQ-PRB-09 · Restricción de red de invitados (líneas 338–345)
- **Objetivo:** verificar aislamiento y segmentación entre usuarios corporativos e invitados.
- **Procedimiento:** intento de acceso a segmento interno/administrativo desde red invitado.
- **Evidencia esperada:** **tráfico bloqueado por políticas de firewall / VLAN aislada**.
- **Criterio de aceptación:** `ping`/`nmap`/`curl` desde invitado hacia el segmento interno falla; desde corporativo funciona.
- **Requisitos cubiertos:** REQ-SEG-35, REQ-SEG-37, REQ-SEG-32.

### REQ-PRB-10 · Caída del servidor principal y contingencia (líneas 347–353)
- **Objetivo:** evaluar replicación y continuidad del servicio en el servidor secundario.
- **Procedimiento:** **detención forzada** del servicio principal y **conmutación a la réplica local**.
- **Evidencia esperada:** **continuidad de operaciones con datos actualizados** y **medición RTO/RPO**.
- **Criterio de aceptación:** tras la caída, la aplicación sigue operando contra el secundario; se reporta RTO medido y RPO medido (datos perdidos en segundos/transacciones).
- **Requisitos cubiertos:** REQ-SEG-41, REQ-SEG-42, REQ-SEG-43, REQ-SEG-44, REQ-SEG-45, REQ-SEG-46, REQ-SEG-47, REQ-SEG-49.

### REQ-PRB-11 · Prueba controlada de disponibilidad (líneas 354–362)
- **Objetivo:** analizar el comportamiento del servidor ante peticiones concurrentes.
- **Procedimiento:** generación de **ráfagas controladas** mediante herramientas de carga.
- **Evidencia esperada:** **estadísticas de latencia, tasa de éxito y tiempos de respuesta**.
- **Criterio de aceptación:** reporte con percentiles (p50/p95/p99), throughput, tasa de error y consumo de recursos; declaración del umbral de servicio.
- **Requisitos cubiertos:** REQ-SEG-50, REQ-SEG-53, REQ-SEG-54, REQ-SEG-55.

### REQ-PRB-12 · Generación y análisis de logs (líneas 363–371)
- **Objetivo:** verificar trazabilidad de eventos garantizando **no exponer secretos**.
- **Procedimiento:** inspección de logs de **aplicación, base de datos, RADIUS y sistema**.
- **Evidencia esperada:** **trazas estructuradas sin contraseñas, semillas TOTP ni llaves privadas**.
- **Criterio de aceptación:** grep de verificación sobre los logs no encuentra patrones de contraseña, `secret`, `BEGIN PRIVATE KEY` ni semillas base32 de 32 caracteres; cada evento tiene timestamp, actor y resultado.
- **Requisitos cubiertos:** REQ-SEG-56, REQ-SEG-57, REQ-SEG-58, REQ-SEG-59, REQ-SEG-60, REQ-SEG-61, REQ-SEG-62.

### REQ-PRB-13 (MUST) — Cobertura completa de la matriz
Las **12 pruebas** deben ejecutarse y documentarse con evidencia; una prueba no ejecutada se considera requisito incumplido (REQ-PRC-18).

---

## 9. Criterios de aceptación y pesos — fuente líneas 373–477

### 9.1 Reglas de evaluación (líneas 373–389)

**REQ-EVA-01 (MUST)** — La evaluación es **independiente por asignatura**: 15 pts Electrónica I + 15 pts Seguridad Informática = **30 pts** (líneas 375–377).

**REQ-EVA-02 (MUST)** — Las asignaturas articuladoras **no asignan puntaje duplicado**; solo sustentan técnicamente el diseño y la integración global (líneas 384–386).

**REQ-EVA-03 (MUST)** — El puntaje adicional por mejoras **nunca excede 15 pts por asignatura** ni **sustituye** requisitos obligatorios (líneas 386–389).

### 9.2 Rúbrica 11.1 — Electrónica I (15,0 pts) (líneas 391–432)

| Criterio | Pts | Descriptor verificable | Requisitos que lo satisfacen | Prueba |
|----------|-----|------------------------|------------------------------|--------|
| Implementación y adquisición de variables ambientales mediante sensores | 2,0 | Conexión correcta y lectura estable de temperatura y humedad con **calibración y estabilidad demostrada** | REQ-ELE-01, REQ-ELE-02, REQ-ELE-03, REQ-ELE-08 | PRB-01 |
| Procesamiento de variables y control proporcional del actuador mediante PWM | 2,0 | Ajuste **dinámico y continuo** de velocidad proporcional a la temperatura con **etapa de potencia y protección adecuadas** | REQ-ELE-04, REQ-ELE-05, REQ-ELE-06, REQ-ELE-07, REQ-ELE-09, REQ-ELE-10 | PRB-02 |
| Implementación del control de acceso RFID, servomotor y señalización RGB | 2,5 | Lectura **precisa** de tarjetas, accionamiento electromecánico del servomotor y **diferenciación visual clara** por estados RGB | REQ-ELE-12 … REQ-ELE-19 | PRB-03 |
| Diseño esquemático, distribución y diseño PCB | 1,5 | Diagrama esquemático **completo**, ruteo estructurado, **sin cruces erróneos**, **DRC verificadas** en EDA | REQ-ELE-22, REQ-ELE-23, REQ-ELE-24 | Inspección EDA |
| Fabricación, montaje y funcionamiento de PCB | 2,5 | Placa **física fabricada**, soldaduras **limpias y firmes**, montaje sólido, **operatividad eléctrica comprobada** | REQ-ELE-25, REQ-ELE-26, REQ-ELE-27, REQ-ELE-28, REQ-ELE-29 | Inspección + medición |
| Integración funcional, pruebas y validación del sistema electrónico | 2,5 | **Operación conjunta** de monitoreo ambiental y acceso físico con **comunicación serial/red fluida** al supervisor | REQ-ELE-30, REQ-ARQ-05, REQ-ARQ-06, REQ-ARQ-07 | PRB-01 + PRB-03 |
| Documentación técnica, diagramas y evidencias | 2,0 | Informe con esquemáticos claros, diseño PCB, descripción de componentes, **mediciones y análisis de resultados** | REQ-DOC-01 … REQ-DOC-08 | Revisión documental |
| **TOTAL ELECTRÓNICA I** | **15,0** | Cumplimiento integral de objetivos de hardware y control electrónico | — | — |

### 9.3 Rúbrica 11.2 — Seguridad Informática (15,0 pts) (líneas 433–477)

| Criterio | Pts | Descriptor verificable | Requisitos que lo satisfacen | Prueba |
|----------|-----|------------------------|------------------------------|--------|
| Autenticación 1FA/2FA y administración de usuarios | 2,5 | Gestión de usuarios y roles en Python/MariaDB con flujo **2FA (TOTP) operativo** y **rechazo de accesos inválidos** | REQ-SEG-01 … REQ-SEG-15 | PRB-04, PRB-05 |
| Protección MariaDB, contraseñas y prevención de inyección SQL | 2,5 | Hashing **bcrypt/Argon2id con salt único**, usuario con **menor privilegio** y **consultas parametrizadas resistentes a SQLi** | REQ-SEG-06, REQ-SEG-07, REQ-SEG-16 … REQ-SEG-24 | PRB-05, PRB-06 |
| Administración segura de servidores mediante SSH y llaves | 1,5 | SSH con **clave asimétrica**, **login por contraseña deshabilitado** y **puertos asegurados** | REQ-SEG-25 … REQ-SEG-32 | PRB-07 |
| Configuración FreeRADIUS y control de acceso inalámbrico | 2,0 | **802.1X operativo** con FreeRADIUS integrado a MariaDB y **segmentación efectiva** respecto a invitados | REQ-SEG-33 … REQ-SEG-40 | PRB-08, PRB-09 |
| Disponibilidad, replicación y contingencia de servidores | 3,0 | **Replicación funcional nube-local**, **conmutación demostrada** y **métricas RTO/RPO** | REQ-SEG-41 … REQ-SEG-49 | PRB-10 |
| Pruebas controladas de disponibilidad y resistencia ante solicitudes concurrentes | 1,0 | Ejecución **ética y controlada** de concurrencia analizando latencia, disponibilidad de recursos y umbrales | REQ-SEG-50 … REQ-SEG-55 | PRB-11 |
| Auditoría de eventos mediante logs y análisis de incidentes | 2,5 | **Bitácora integral estructurada** de accesos físicos, lógicos y de red, **sin contraseñas ni secretos** | REQ-SEG-56 … REQ-SEG-62 | PRB-12 |
| **TOTAL SEGURIDAD INFORMÁTICA** | **15,0** | Cumplimiento integral de objetivos de seguridad física, lógica y de red | — | — |

**REQ-EVA-04 (MUST)** — El criterio de mayor peso en Seguridad Informática es **Disponibilidad, replicación y contingencia (3,0 pts)**: es el de mayor riesgo técnico y debe priorizarse en el cronograma.

**REQ-EVA-05 (MUST)** — Los tres criterios de 2,5 pts en Electrónica (acceso RFID, fabricación de PCB, integración funcional) suman **7,5 pts = 50 %** de la nota: no pueden quedar para el final.

---

## 10. Requisitos de entregables — fuente líneas 478–491

### REQ-DOC-01 (MUST) — Entregable 1: Prototipo físico funcional (líneas 479–481)
- Debe estar **estructurado, identificado y cableado de forma ordenada**.
- Debe **integrar la(s) placa(s) PCB** diseñadas y montadas.
- Criterio de aceptación: el prototipo se enciende, opera ambos subsistemas y permite identificar cada bloque sin desarmarlo.

### REQ-DOC-02 (MUST) — Entregable 2: Informe técnico formal (líneas 482–484)
Debe contener, como mínimo, **siete** apartados:
1. Antecedentes.
2. Arquitectura técnica detallada.
3. Diagramas esquemáticos.
4. Diagramas de pistas PCB.
5. Modelado de MariaDB.
6. Configuración de servicios.
7. Plan de contingencia.
8. Análisis de pruebas.

**REQ-DOC-03 (MUST)** — El informe debe incluir además las **mediciones y el análisis de resultados** exigidos por la rúbrica 11.1 (líneas 426–429) y las **justificaciones técnicas** de sustituciones (REQ-CTX-20).

### REQ-DOC-04 (MUST) — Entregable 3: Repositorio de código fuente (líneas 485–487)
Paquete **estructurado** con:
- **Firmware del microcontrolador** (`.ino` / PlatformIO).
- **Scripts en Python**.
- **Consultas SQL** (DDL del esquema, GRANTs, tablas RADIUS).
- **Archivos de configuración sanitizados**.

**REQ-DOC-05 (MUST)** — El repositorio **no debe contener secretos expuestos**: sin contraseñas, sin llaves privadas, sin semillas TOTP, sin `secrets.h` con credenciales reales (línea 487). Se admiten plantillas `.env.example`.

**REQ-DOC-06 (SHOULD)** — El repositorio debe incluir `README.md` con arquitectura, instalación, ejecución y mapa de la matriz de pruebas.

### REQ-DOC-07 (MUST) — Entregable 4: Portafolio de evidencias y demostración en vivo (líneas 488–490)
- **Compendio de capturas**.
- **Registros/logs anonimizados** de la matriz de pruebas.
- **Demostración funcional presencial** ante los docentes evaluadores.

**REQ-DOC-08 (MUST)** — Los logs entregados deben estar **anonimizados** (REQ-SEG-62) y las capturas deben corresponder a las 12 pruebas de la matriz.

### REQ-DOC-09 (MUST) — Bibliografía mínima citada (líneas 494–502)
El informe debe referenciar al menos: Stallings *Computer Security: Principles and Practice* (2012), OWASP *Password Storage Cheat Sheet* (2023) y Biryukov/Dinu/Khovratovich sobre Argon2 (IEEE EuroS&P 2016).

### REQ-DOC-10 (MUST) — Fecha de presentación (línea 506)
La entrega y demostración se realizan el **14 de septiembre de 2026**. Todo el cronograma debe planificarse hacia atrás desde esa fecha.

---

## 11. Requisitos no funcionales

Derivados de las exigencias transversales del documento (seguridad en capas, disponibilidad, trazabilidad, orden físico, documentación).

### 11.1 Seguridad (transversal)

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-01 | Ningún secreto (contraseña, semilla TOTP, llave privada, secreto RADIUS) puede aparecer en logs, repositorio, capturas ni informe | líneas 156–157, 487 |
| REQ-NFR-02 | Toda credencial almacenada usa hash adaptativo con salt único; toda credencial de terceros (RADIUS, BD) se cifra en reposo | líneas 131–132, 186 |
| REQ-NFR-03 | Todo acceso administrativo es trazable con actor, timestamp y resultado | líneas 154–156 |
| REQ-NFR-04 | Superficie de ataque mínima: solo puertos necesarios abiertos, servicios innecesarios deshabilitados | línea 69 |
| REQ-NFR-05 | Defensa en profundidad: el fallo de una capa no debe comprometer las demás (p. ej. acceso físico concedido no otorga acceso a BD) | líneas 44–46 |

### 11.2 Disponibilidad y continuidad

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-06 | El sistema debe sobrevivir a la caída del servidor principal con conmutación al secundario local | líneas 147–150 |
| REQ-NFR-07 | RTO y RPO deben estar **declarados y medidos**, no estimados | línea 150 |
| REQ-NFR-08 | La réplica debe monitorearse y alertar ante retraso o ruptura | REQ-SEG-47 |
| REQ-NFR-09 | Debe existir respaldo restaurable con prueba documentada | REQ-SEG-48 |

### 11.3 Rendimiento y capacidad

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-10 | El sistema debe sostener **peticiones concurrentes** sin degradación inaceptable, con umbral de servicio declarado | líneas 354–362 |
| REQ-NFR-11 | La latencia debe reportarse en percentiles (p50/p95/p99) junto con tasa de éxito | REQ-SEG-53 |
| REQ-NFR-12 | La adquisición ambiental debe ser **continua** (cadencia definida, p. ej. 1 lectura cada 2 s) sin bloquear el lazo de control | línea 105 |
| REQ-NFR-13 | El lazo de control PWM debe reaccionar en el siguiente ciclo de lectura (sin retardos por I/O bloqueante) | línea 106 |

### 11.4 Mantenibilidad y orden físico

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-14 | Cableado **ordenado y peinado**, con canalización diferenciada para red y energía | líneas 82–85, 174–175 |
| REQ-NFR-15 | **Etiquetado visible** de cables, conectores y bloques del prototipo | línea 83 |
| REQ-NFR-16 | **Accesibilidad** de componentes para reemplazo sin desmontar el prototipo | línea 84 |
| REQ-NFR-17 | **Seguridad eléctrica**: aislamiento, fusible/protección, ausencia de conductores expuestos | línea 84 |
| REQ-NFR-18 | **Facilidad de mantenimiento técnico**: el prototipo debe poder abrirse y diagnosticarse | línea 85 |
| REQ-NFR-19 | Código organizado en módulos (firmware, capa de datos, servicios, UI) con nombres consistentes | REQ-DOC-04 |

### 11.5 Usabilidad y operación

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-20 | La aplicación administrativa debe permitir operar usuarios, roles, tarjetas y estados sin tocar SQL a mano | línea 130 |
| REQ-NFR-21 | Los estados del sistema deben ser **legibles a simple vista** en el prototipo (LED RGB) y en la aplicación | líneas 119–122 |
| REQ-NFR-22 | Los mensajes de error no deben revelar detalles internos | REQ-SEG-24 |

### 11.6 Interoperabilidad

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-23 | El hardware se comunica con la aplicación por interfaz serial o servicio web local, nunca directo a la BD | líneas 190–192 |
| REQ-NFR-24 | FreeRADIUS consume la misma base MariaDB que la aplicación (identidad única) | líneas 193–194 |
| REQ-NFR-25 | La replicación usa el protocolo nativo de MariaDB (binlog), sin exportaciones manuales | línea 149 |

### 11.7 Documentación y trazabilidad del proyecto

| ID | Requisito | Fuente |
|----|-----------|--------|
| REQ-NFR-26 | Cada requisito debe poder rastrearse a una prueba y a un criterio de rúbrica | líneas 266–477 |
| REQ-NFR-27 | Cada etapa debe cerrar con evidencia fechada | REQ-PRC-22 |
| REQ-NFR-28 | El informe debe declarar explícitamente las sustituciones y sus justificaciones | líneas 87–96 |

---

## 12. Restricciones, supuestos, dependencias y riesgos

### 12.1 Restricciones (no negociables)

| ID | Restricción | Fuente |
|----|-------------|--------|
| REQ-RST-01 | La aplicación administrativa debe ser **Python** y la base **MariaDB** (o equivalente justificado bajo REQ-CTX-17) | líneas 66–68, 130 |
| REQ-RST-02 | El acceso SSH es **exclusivamente** por llaves asimétricas; contraseña deshabilitada | líneas 140–141 |
| REQ-RST-03 | **Prohibido** que el microcontrolador acceda directamente a la base de datos | líneas 191–192 |
| REQ-RST-04 | **Prohibido** registrar contraseñas, semillas TOTP o llaves privadas en logs | líneas 156–157 |
| REQ-RST-05 | **Prohibido** almacenar contraseñas en texto claro o con hash no adaptativo | líneas 131–132 |
| REQ-RST-06 | Es **obligatoria** al menos una PCB fabricada y funcional | líneas 124–127 |
| REQ-RST-07 | El puntaje máximo es 15 pts por asignatura; las mejoras no sustituyen requisitos mínimos | líneas 97–99, 386–389 |
| REQ-RST-08 | Fecha límite de presentación: **14 de septiembre de 2026** | línea 506 |
| REQ-RST-09 | El repositorio entregado debe estar **sanitizado** (sin secretos) | línea 487 |
| REQ-RST-10 | Las pruebas de carga y SQLi deben ser **controladas y éticas**, no sobre infraestructura de terceros | líneas 151–153, 467–469 |

### 12.2 Supuestos

| ID | Supuesto | Impacto si falla |
|----|----------|------------------|
| REQ-SUP-01 | Se dispone de un **AP compatible con 802.1X/WPA2-Enterprise** | Sin AP, REQ-SEG-34 y PRB-08 no se pueden demostrar; se requiere la alternativa `hostapd` (REQ-RES-26) |
| REQ-SUP-02 | Se dispone de **crédito/cuenta en nube pública** (AWS/GCP/Azure/VPS) | Sin nube no hay esquema híbrido ni replicación real (REQ-SEG-41) |
| REQ-SUP-03 | El laboratorio permite **conectividad entre la nube y la sede local** | Sin conectividad no hay replicación ni conmutación demostrable |
| REQ-SUP-04 | Se dispone de **insumos de fabricación de PCB** (química o CNC) o presupuesto para manufactura profesional | Sin fabricación se pierden 2,5 pts de rúbrica 11.1 |
| REQ-SUP-05 | Se dispone de **tarjetas RFID** suficientes (al menos una autorizada y una denegada) | Sin tarjetas no se ejecuta PRB-03 |
| REQ-SUP-06 | Se dispone de **osciloscopio o analizador lógico** para el oscilograma PWM | Sin instrumento, la evidencia de PRB-02 se debilita |
| REQ-SUP-07 | Los estudiantes tienen permisos de **sudo** en los servidores GNU/Linux | Sin privilegios no se configura SSH, RADIUS ni replicación |
| REQ-SUP-08 | El equipo conoce Python 3, SQL, electrónica básica y redes | Brecha de conocimiento = riesgo de cronograma |

### 12.3 Dependencias externas

| ID | Dependencia | Tipo |
|----|-------------|------|
| REQ-DEP-01 | Proveedor de nube (instancia, IP pública, grupo de seguridad) | Servicio |
| REQ-DEP-02 | Punto de acceso inalámbrico con soporte Enterprise | Hardware |
| REQ-DEP-03 | Paquetes: `mariadb-server`, `freeradius`, `freeradius-mysql`, `openssh-server`, `python3-pip` | Software |
| REQ-DEP-04 | Librerías Python: `bcrypt`/`argon2-cffi`, `pyotp`, `mariadb`, `pyserial` | Software |
| REQ-DEP-05 | KiCad o EasyEDA para esquemático y PCB | Herramienta |
| REQ-DEP-06 | Aplicación autenticadora TOTP (Google Authenticator o equivalente) | Cliente |
| REQ-DEP-07 | Herramienta de carga (JMeter/Locust/k6/ab) | Herramienta |
| REQ-DEP-08 | Insumos de PCB y componentes electrónicos | Suministro |

### 12.4 Riesgos técnicos y mitigación

| ID | Riesgo | Prob. | Impacto | Mitigación |
|----|--------|-------|---------|------------|
| REQ-RIS-01 | La replicación nube→local falla por red, `server-id` duplicado o binlog mal configurado | Alta | Alto (3,0 pts) | Configurar y probar la replicación en la Etapa 4 temprano; monitorear `Seconds_Behind_Master`; documentar runbook |
| REQ-RIS-02 | El AP del laboratorio no soporta 802.1X real | Media | Alto (2,0 pts) | Verificar el AP en la semana 1; plan B con `hostapd` + `wpa_supplicant` |
| REQ-RIS-03 | La PCB no funciona tras el montaje (pistas, soldaduras frías) | Media | Alto (2,5 pts) | DRC antes de fabricar, prueba de continuidad, placa de respaldo, montaje por bloques |
| REQ-RIS-04 | El sensor ambiental entrega lecturas inestables | Media | Medio (2,0 pts) | Filtro de media móvil, calibración, comparación con instrumento de referencia |
| REQ-RIS-05 | El control PWM no es proporcional (saltos por umbrales) | Media | Medio (2,0 pts) | Implementar mapeo lineal con zona muerta e histéresis; validar con gradiente |
| REQ-RIS-06 | El flujo 2FA se rompe por desfase de reloj (TOTP) | Media | Medio (2,5 pts) | Sincronizar NTP en servidor y cliente; ventana de tolerancia ±1 paso |
| REQ-RIS-07 | Se filtran secretos en el repositorio o en los logs | Media | Alto (2,5 pts) | `.gitignore`, plantillas `.env.example`, grep de verificación antes de entregar |
| REQ-RIS-08 | El servomotor queda abierto por fallo del lazo | Baja | Alto (seguridad física) | Cierre temporizado y watchdog en el firmware (REQ-ELE-18) |
| REQ-RIS-09 | Las pruebas de carga afectan servicios reales | Baja | Alto (ético) | Entorno aislado, límites declarados, autorización previa |
| REQ-RIS-10 | El cronograma se comprime por la fecha del 14-sep-2026 | Alta | Alto | Planificación hacia atrás, hitos por etapa, congelar alcance 2 semanas antes |

---

## 13. Glosario técnico

| Término | Definición en el contexto del proyecto |
|---------|----------------------------------------|
| **1FA** | Primer factor de autenticación: usuario + contraseña verificada contra hash adaptativo. |
| **2FA / TOTP** | Segundo factor basado en tiempo (RFC 6238): código de 6 dígitos que cambia cada 30 s, generado por app autenticadora. |
| **802.1X** | Estándar de control de acceso a red por puerto; el AP delega la autenticación en un servidor RADIUS. |
| **Access-Accept / Access-Reject** | Respuestas del servidor RADIUS que conceden o niegan el acceso. |
| **Argon2id** | Función de derivación de clave memory-hard, ganadora del Password Hashing Competition; recomendada por OWASP. |
| **bcrypt** | Algoritmo adaptativo de hashing de contraseñas con salt incorporado y factor de coste. |
| **BME280** | Sensor digital de temperatura, humedad y presión por I²C/SPI. |
| **DHT22** | Sensor digital de temperatura y humedad, protocolo de un hilo. |
| **DRC** | Design Rule Check: verificación de reglas de diseño (separación, ancho de pista, taladros) en el EDA. |
| **EDA** | Electronic Design Automation: software de diseño esquemático y PCB (KiCad, EasyEDA). |
| **FreeRADIUS** | Servidor AAA de código abierto; con el módulo SQL valida usuarios contra MariaDB. |
| **Hardening** | Endurecimiento: reducción de superficie de ataque y aplicación de configuraciones seguras. |
| **MOSFET** | Transistor de efecto de campo usado como interruptor de potencia para el ventilador. |
| **PCB** | Printed Circuit Board: placa de circuito impreso. |
| **PWM** | Pulse Width Modulation: modulación por ancho de pulso; el ciclo de trabajo fija la velocidad del ventilador. |
| **RBAC** | Role-Based Access Control: permisos derivados del rol asignado al usuario. |
| **RC522** | Módulo lector RFID/NFC de 13,56 MHz por SPI. |
| **Replicación** | Copia continua del binlog del maestro (nube) hacia el esclavo (local) en MariaDB. |
| **RPO** | Recovery Point Objective: cantidad máxima de datos que se acepta perder. |
| **RTO** | Recovery Time Objective: tiempo máximo aceptable para restablecer el servicio. |
| **Salt** | Valor aleatorio único por usuario añadido antes del hash para impedir tablas precalculadas. |
| **SQLi** | Inyección SQL: manipulación de consultas mediante entrada no validada. |
| **SSH por llaves** | Autenticación asimétrica: el servidor guarda la clave pública y el cliente demuestra posesión de la privada. |
| **Umbral de servicio** | Límite declarado de latencia/errores por encima del cual el servicio se considera degradado. |
| **WPA2/WPA3-Enterprise** | Modo Wi-Fi empresarial que usa 802.1X + RADIUS en lugar de clave compartida. |

---

## 14. Criterios de aceptación por asignatura

### 14.1 Electrónica I — se acepta si y solo si

1. El sensor entrega temperatura y humedad estables y calibradas, visibles en serial/display (REQ-ELE-02, REQ-ELE-03, REQ-ELE-08).
2. El ventilador cambia de velocidad de forma **proporcional y continua** ante un gradiente térmico, con etapa de potencia y diodo de protección (REQ-ELE-04 … REQ-ELE-07).
3. Una tarjeta autorizada abre el servomotor con LED verde y registro; una no autorizada lo mantiene cerrado con LED rojo y registro (REQ-ELE-12 … REQ-ELE-19).
4. Existe esquemático completo con DRC verificado y sin cruces erróneos (REQ-ELE-22 … REQ-ELE-24).
5. Existe una PCB física fabricada, soldada y eléctricamente operativa (REQ-ELE-25 … REQ-ELE-29).
6. Ambos subsistemas operan **juntos** y se comunican con el supervisor por serial/red (REQ-ELE-30, REQ-ARQ-05, REQ-ARQ-06).
7. El informe contiene esquemáticos, diseño PCB, componentes, mediciones y análisis (REQ-DOC-02, REQ-DOC-03).

### 14.2 Seguridad Informática — se acepta si y solo si

1. Usuarios, roles y tarjetas se administran desde la aplicación Python/MariaDB, con 2FA operativo y rechazo de tokens inválidos (REQ-SEG-01 … REQ-SEG-15).
2. Las contraseñas usan Argon2id o bcrypt con salt único; la cuenta de aplicación tiene privilegios mínimos; todas las consultas son parametrizadas y resisten SQLi (REQ-SEG-06, REQ-SEG-16 … REQ-SEG-24).
3. SSH funciona solo por llave, con contraseña deshabilitada, root bloqueado y puerto asegurado (REQ-SEG-25 … REQ-SEG-32).
4. 802.1X opera con FreeRADIUS + MariaDB y la red de invitados está aislada (REQ-SEG-33 … REQ-SEG-40).
5. La replicación nube→local funciona, la conmutación se demuestra y RTO/RPO están medidos (REQ-SEG-41 … REQ-SEG-49).
6. Se ejecutaron pruebas de concurrencia y SQLi controladas con reporte de latencia y tasa de éxito (REQ-SEG-50 … REQ-SEG-55).
7. La bitácora es integral, estructurada y sin secretos (REQ-SEG-56 … REQ-SEG-62).

### 14.3 Condición global de entrega

Los **4 entregables** (REQ-DOC-01, REQ-DOC-02, REQ-DOC-04, REQ-DOC-07) deben estar completos y las **12 pruebas** ejecutadas con evidencia (REQ-PRB-13) antes del **14 de septiembre de 2026** (REQ-DOC-10).

---

## 15. Matriz de trazabilidad

### 15.1 Electrónica I: requisito → criterio de rúbrica → prueba → entregable

| Requisito | Criterio 11.1 | Pts | Prueba | Entregable |
|-----------|---------------|-----|--------|------------|
| REQ-ELE-01 (microcontrolador) | C1 Adquisición | 2,0 | PRB-01 | 1, 2, 3 |
| REQ-ELE-02 (sensor T/H) | C1 Adquisición | 2,0 | PRB-01 | 1, 2, 3 |
| REQ-ELE-03 (calibración/estabilidad) | C1 Adquisición | 2,0 | PRB-01 | 1, 2, 4 |
| REQ-ELE-04 (etapa de potencia) | C2 PWM | 2,0 | PRB-02 | 1, 2 |
| REQ-ELE-05 (diodo de protección) | C2 PWM | 2,0 | PRB-02 | 1, 2 |
| REQ-ELE-06 (PWM) | C2 PWM | 2,0 | PRB-02 | 1, 2, 4 |
| REQ-ELE-07 (proporcional a T) | C2 PWM | 2,0 | PRB-02 | 1, 2, 4 |
| REQ-ELE-08 (visualización/transmisión) | C1 Adquisición | 2,0 | PRB-01 | 1, 4 |
| REQ-ELE-09 (curva de control) | C2 PWM | 2,0 | PRB-02 | 2 |
| REQ-ELE-10 (fallo seguro) | C2 PWM | 2,0 | PRB-02 | 2, 4 |
| REQ-ELE-11 (mejoras opcionales) | Complementario | — | — | 1, 4 |
| REQ-ELE-12 (RC522) | C3 RFID | 2,5 | PRB-03 | 1, 2, 3 |
| REQ-ELE-13 (autorizada/denegada) | C3 RFID | 2,5 | PRB-03 | 1, 4 |
| REQ-ELE-14 (servomotor) | C3 RFID | 2,5 | PRB-03 | 1, 2 |
| REQ-ELE-15 (LED RGB 4 estados) | C3 RFID | 2,5 | PRB-03 | 1, 4 |
| REQ-ELE-16 (diferenciación visual) | C3 RFID | 2,5 | PRB-03 | 1, 4 |
| REQ-ELE-17 (integración 1FA/2FA) | C3 RFID + C6 Integración | 5,0 | PRB-03, PRB-04 | 1, 2, 4 |
| REQ-ELE-18 (cierre temporizado) | C3 RFID | 2,5 | PRB-03 | 1, 2 |
| REQ-ELE-19 (log de acceso) | C3 RFID + 11.2 C7 | 5,0 | PRB-03, PRB-12 | 2, 4 |
| REQ-ELE-20 (teclado/OLED/sensor puerta) | Complementario | — | — | 1, 4 |
| REQ-ELE-21 (puerta forzada) | Complementario | — | — | 1, 4 |
| REQ-ELE-22 (esquemático formal) | C4 Diseño PCB | 1,5 | Inspección EDA | 2, 3 |
| REQ-ELE-23 (ruteo y distribución) | C4 Diseño PCB | 1,5 | Inspección EDA | 2, 3 |
| REQ-ELE-24 (DRC sin cruces) | C4 Diseño PCB | 1,5 | Inspección EDA | 2, 4 |
| REQ-ELE-25 (fabricación) | C5 Fabricación | 2,5 | Inspección física | 1, 4 |
| REQ-ELE-26 (montaje y soldadura) | C5 Fabricación | 2,5 | Inspección física | 1, 4 |
| REQ-ELE-27 (operatividad eléctrica) | C5 Fabricación | 2,5 | Medición | 1, 4 |
| REQ-ELE-28 (al menos una PCB) | C5 Fabricación | 2,5 | Inspección física | 1, 4 |
| REQ-ELE-29 (pruebas operativas) | C5 Fabricación | 2,5 | PRB-01..03 | 4 |
| REQ-ELE-30 (integración funcional) | C6 Integración | 2,5 | PRB-01 + PRB-03 | 1, 4 |
| REQ-ARQ-05 (serial/web local) | C6 Integración | 2,5 | PRB-01, PRB-03 | 2, 3 |
| REQ-ARQ-06 (sin BD directa) | C6 Integración | 2,5 | Inspección de firmware | 2, 3 |
| REQ-ARQ-07 (integridad de trama) | C6 Integración | 2,5 | Inspección de código | 3 |
| REQ-DOC-02 / REQ-DOC-03 (informe) | C7 Documentación | 2,0 | Revisión documental | 2 |
| REQ-DOC-01 / REQ-DOC-07 (prototipo y portafolio) | C5 + C6 | 5,0 | Demostración en vivo | 1, 4 |

**Verificación de cobertura 11.1:** los 7 criterios (2,0 + 2,0 + 2,5 + 1,5 + 2,5 + 2,5 + 2,0 = **15,0 pts**) tienen al menos un requisito y una evidencia asociada.

### 15.2 Seguridad Informática: requisito → criterio de rúbrica → prueba → entregable

| Requisito | Criterio 11.2 | Pts | Prueba | Entregable |
|-----------|---------------|-----|--------|------------|
| REQ-SEG-01 (app Python/MariaDB) | C1 1FA/2FA | 2,5 | PRB-05 | 2, 3 |
| REQ-SEG-02 (usuarios) | C1 1FA/2FA | 2,5 | PRB-05 | 1, 2, 3 |
| REQ-SEG-03 (roles) | C1 1FA/2FA | 2,5 | PRB-05 | 2, 3 |
| REQ-SEG-04 (tarjetas RFID) | C1 1FA/2FA | 2,5 | PRB-03, PRB-05 | 2, 3 |
| REQ-SEG-05 (estados) | C1 1FA/2FA | 2,5 | PRB-05 | 2, 3 |
| REQ-SEG-06 (Argon2id/bcrypt) | C2 Protección BD | 2,5 | PRB-05 | 2, 3 |
| REQ-SEG-07 (salt único) | C2 Protección BD | 2,5 | PRB-05 | 2, 4 |
| REQ-SEG-08 (TOTP) | C1 1FA/2FA | 2,5 | PRB-04 | 1, 2, 3 |
| REQ-SEG-09 (flujo 1FA→2FA) | C1 1FA/2FA | 2,5 | PRB-04 | 2, 4 |
| REQ-SEG-10 (token expirado rechazado) | C1 1FA/2FA | 2,5 | PRB-04 | 2, 4 |
| REQ-SEG-11 (2FA operativo) | C1 1FA/2FA | 2,5 | PRB-04 | 1, 4 |
| REQ-SEG-12 (secreto cifrado) | C2 Protección BD | 2,5 | Inspección BD | 2, 3 |
| REQ-SEG-13 (anti-replay) | C1 1FA/2FA | 2,5 | PRB-04 | 2, 4 |
| REQ-SEG-14 (política de bloqueo) | C1 + C6 | 3,5 | PRB-04, PRB-11 | 2, 4 |
| REQ-SEG-15 (recuperación TOTP) | C1 1FA/2FA | 2,5 | Inspección + demo | 2, 4 |
| REQ-SEG-16 (menor privilegio) | C2 Protección BD | 2,5 | PRB-06 | 2, 3 |
| REQ-SEG-17 (consultas parametrizadas) | C2 Protección BD | 2,5 | PRB-06 | 2, 3 |
| REQ-SEG-18 (resistencia SQLi) | C2 Protección BD | 2,5 | PRB-06 | 2, 4 |
| REQ-SEG-19 (validación de entradas) | C2 Protección BD | 2,5 | PRB-06 | 2, 3 |
| REQ-SEG-20 (RBAC) | C1 + C2 | 5,0 | PRB-05 | 2, 3 |
| REQ-SEG-21 (login correcto/erróneo/roles) | C1 1FA/2FA | 2,5 | PRB-05 | 2, 4 |
| REQ-SEG-22 (cuentas BD separadas) | C2 Protección BD | 2,5 | Inspección GRANT | 2, 3 |
| REQ-SEG-23 (hardening MariaDB) | C2 Protección BD | 2,5 | Inspección config | 2, 3 |
| REQ-SEG-24 (errores sin detalles) | C2 Protección BD | 2,5 | PRB-06 | 2, 4 |
| REQ-SEG-25 (SSH solo llaves) | C3 SSH | 1,5 | PRB-07 | 2, 3 |
| REQ-SEG-26 (password auth off) | C3 SSH | 1,5 | PRB-07 | 2, 3 |
| REQ-SEG-27 (root/AllowUsers) | C3 SSH | 1,5 | PRB-07 | 2, 3 |
| REQ-SEG-28 (evidencia Permission denied) | C3 SSH | 1,5 | PRB-07 | 4 |
| REQ-SEG-29 (puerto asegurado) | C3 SSH | 1,5 | PRB-07 | 2, 3 |
| REQ-SEG-30 (protección de llaves) | C3 SSH | 1,5 | Inspección permisos | 2, 3 |
| REQ-SEG-31 (anti fuerza bruta) | C3 SSH | 1,5 | PRB-07 | 2, 4 |
| REQ-SEG-32 (firewall perimetral) | C3 + C4 | 3,5 | PRB-09 | 2, 3 |
| REQ-SEG-33 (FreeRADIUS + MariaDB) | C4 RADIUS | 2,0 | PRB-08 | 2, 3 |
| REQ-SEG-34 (802.1X/WPA2-Enterprise) | C4 RADIUS | 2,0 | PRB-08 | 1, 4 |
| REQ-SEG-35 (perfiles corporativo/invitado) | C4 RADIUS | 2,0 | PRB-08, PRB-09 | 2, 4 |
| REQ-SEG-36 (Access-Accept) | C4 RADIUS | 2,0 | PRB-08 | 4 |
| REQ-SEG-37 (aislamiento VLAN) | C4 RADIUS | 2,0 | PRB-09 | 2, 4 |
| REQ-SEG-38 (tablas RADIUS/EAP) | C4 RADIUS | 2,0 | Inspección BD | 2, 3 |
| REQ-SEG-39 (secreto compartido/radtest) | C4 RADIUS | 2,0 | PRB-08 | 2, 3 |
| REQ-SEG-40 (identidad única) | C4 RADIUS | 2,0 | Inspección BD | 2, 3 |
| REQ-SEG-41 (esquema híbrido) | C5 Disponibilidad | 3,0 | PRB-10 | 2, 4 |
| REQ-SEG-42 (replicación MariaDB) | C5 Disponibilidad | 3,0 | PRB-10 | 2, 3 |
| REQ-SEG-43 (procedimientos de contingencia) | C5 Disponibilidad | 3,0 | PRB-10 | 2 |
| REQ-SEG-44 (RTO/RPO) | C5 Disponibilidad | 3,0 | PRB-10 | 2, 4 |
| REQ-SEG-45 (conmutación demostrada) | C5 Disponibilidad | 3,0 | PRB-10 | 1, 4 |
| REQ-SEG-46 (replicación funcional) | C5 Disponibilidad | 3,0 | PRB-10 | 4 |
| REQ-SEG-47 (monitoreo de réplica) | C5 Disponibilidad | 3,0 | PRB-10 | 2, 3 |
| REQ-SEG-48 (respaldo/restauración) | C5 Disponibilidad | 3,0 | PRB-10 | 2, 4 |
| REQ-SEG-49 (RTO/RPO medidos) | C5 Disponibilidad | 3,0 | PRB-10 | 4 |
| REQ-SEG-50 (concurrencia y carga) | C6 Pruebas | 1,0 | PRB-11 | 2, 4 |
| REQ-SEG-51 (SQLi en formularios) | C6 + C2 | 3,5 | PRB-06 | 2, 4 |
| REQ-SEG-52 (políticas de bloqueo) | C6 Pruebas | 1,0 | PRB-11 | 2, 4 |
| REQ-SEG-53 (latencia/éxito/tiempos) | C6 Pruebas | 1,0 | PRB-11 | 4 |
| REQ-SEG-54 (ejecución ética) | C6 Pruebas | 1,0 | PRB-11 | 2, 4 |
| REQ-SEG-55 (documentar herramienta) | C6 Pruebas | 1,0 | PRB-11 | 2 |
| REQ-SEG-56 (registro estructurado) | C7 Auditoría | 2,5 | PRB-12 | 2, 3 |
| REQ-SEG-57 (prohibición de secretos) | C7 Auditoría | 2,5 | PRB-12 | 2, 4 |
| REQ-SEG-58 (trazas sin secretos) | C7 Auditoría | 2,5 | PRB-12 | 4 |
| REQ-SEG-59 (bitácora integral) | C7 Auditoría | 2,5 | PRB-12 | 2, 4 |
| REQ-SEG-60 (formato JSON/rotación) | C7 Auditoría | 2,5 | PRB-12 | 2, 3 |
| REQ-SEG-61 (logs a prueba de manipulación) | C7 Auditoría | 2,5 | PRB-12 | 2, 3 |
| REQ-SEG-62 (anonimización) | C7 Auditoría | 2,5 | PRB-12 | 4 |

**Verificación de cobertura 11.2:** los 7 criterios (2,5 + 2,5 + 1,5 + 2,0 + 3,0 + 1,0 + 2,5 = **15,0 pts**) tienen al menos un requisito y una evidencia asociada.


---

## 16. Requisitos derivados de la pasada recursiva de cobertura

Estos requisitos **no aparecen como viñeta explícita** en la guía, pero se derivan de descriptores verificables de la rúbrica, de la matriz de pruebas y de las prohibiciones expresas. Se añaden para que el sistema sea evaluable sin ambigüedad.

### 16.1 Política de contraseñas y gestión de sesión (derivados de líneas 131–134, 311–316, 435–439)

| ID | Requisito | Justificación |
|----|-----------|---------------|
| REQ-SEG-63 | Longitud mínima de contraseña 12 caracteres, con verificación de complejidad y rechazo de contraseñas comunes | "contraseñas seguras" (línea 314) |
| REQ-SEG-64 | Bloqueo temporal de la cuenta tras N intentos fallidos (p. ej. 5) con registro del evento | "validación de políticas de bloqueo" (línea 153) |
| REQ-SEG-65 | Sesión con expiración por inactividad y cierre explícito; el identificador de sesión no se reutiliza | "inicio de sesión ... sin almacenar texto plano" (línea 316) |
| REQ-SEG-66 | Cambio de contraseña obligatorio en el primer inicio de sesión de cuentas creadas por administración | coherencia con gestión de identidades (línea 130) |
| REQ-SEG-67 | El hash almacenado nunca se muestra en la interfaz ni se exporta en reportes | REQ-NFR-01 |
| REQ-SEG-68 | Toda operación administrativa (alta/baja/edición de usuario, rol o tarjeta) genera un registro de auditoría con actor y valores anteriores/nuevos | "transacciones administrativas" (línea 155) |

### 16.2 Evidencia y trazabilidad de las pruebas (derivados de líneas 266–372)

| ID | Requisito | Justificación |
|----|-----------|---------------|
| REQ-PRB-14 | Cada una de las 12 pruebas debe tener ficha con: objetivo, procedimiento, fecha, ejecutor, resultado obtenido y evidencia adjunta | "Evidencia Esperada" de cada fila |
| REQ-PRB-15 | Las evidencias deben ser **reproducibles**: comando, script o pasos exactos que permitan repetir la prueba | rigor de la Etapa 5 (línea 260) |
| REQ-PRB-16 | Las pruebas de seguridad (SQLi, carga, bloqueo) deben ejecutarse en **entorno controlado y autorizado**, con límites declarados | "ejecución ética y controlada" (línea 467) |
| REQ-PRB-17 | Debe existir una **tabla resumen de resultados** con estado (aprobado/fallido/observado) y acción correctiva para los fallidos | cierre de la Etapa 5 |
| REQ-PRB-18 | Las capturas del portafolio deben estar **fechadas** y ser legibles (resolución suficiente, sin recortes que oculten el resultado) | entregable 4 (línea 488) |

### 16.3 Contenido mínimo del informe y del portafolio (derivados de líneas 482–490)

| ID | Requisito | Justificación |
|----|-----------|---------------|
| REQ-DOC-11 | El informe debe incluir el **diagrama de arquitectura híbrida** con la dirección de replicación explícita | "arquitectura técnica detallada" (línea 483) |
| REQ-DOC-12 | El informe debe incluir el **DER normalizado** y el diccionario de datos de las tablas de identidad, RFID, auditoría y RADIUS | "modelado de MariaDB" (línea 484) |
| REQ-DOC-13 | El informe debe incluir la **configuración de servicios** (SSH, FreeRADIUS, MariaDB, firewall) con los valores aplicados y su justificación | línea 484 |
| REQ-DOC-14 | El informe debe incluir el **plan de contingencia** con runbook paso a paso y los RTO/RPO medidos | línea 485 |
| REQ-DOC-15 | El informe debe incluir el **análisis de resultados** de las 12 pruebas, no solo las capturas | línea 486 |
| REQ-DOC-16 | El portafolio debe organizarse por prueba (carpeta o sección por N° de prueba) para facilitar la verificación docente | línea 488 |
| REQ-DOC-17 | El repositorio debe incluir el **esquema SQL de creación** (`schema.sql`) y los `GRANT` aplicados | entregable 3 (línea 486) |
| REQ-DOC-18 | El repositorio debe incluir el **firmware** con comentarios de pines y la lógica de control proporcional | entregable 3 (línea 486) |
| REQ-DOC-19 | El repositorio debe incluir los **archivos de configuración sanitizados** (`sshd_config`, `radiusd.conf`, `clients.conf` sin secretos) | línea 487 |
| REQ-DOC-20 | El repositorio debe incluir un **`.gitignore`** que excluya `.env`, llaves, dumps y binarios de compilación | REQ-DOC-05 |

### 16.4 Requisitos de operación del prototipo (derivados de líneas 78–85, 119–123)

| ID | Requisito | Justificación |
|----|-----------|---------------|
| REQ-NFR-29 | El prototipo debe poder **encenderse y apagarse de forma segura** sin riesgo eléctrico ni corrupción de datos | seguridad eléctrica (línea 84) |
| REQ-NFR-30 | El prototipo debe indicar su **estado de energía y de comunicaciones** de forma visible | orden y diagnóstico (líneas 82–85) |
| REQ-NFR-31 | El sistema debe **recuperarse solo** tras un corte de energía (reconexión de serial, reintento de conexión a BD) | continuidad operativa (línea 176) |
| REQ-NFR-32 | El firmware debe incluir **watchdog** para reiniciar el microcontrolador si el lazo de control se bloquea | REQ-RIS-08 |
| REQ-NFR-33 | La aplicación debe registrar y reintentar ante pérdida de conexión con la base de datos, sin perder eventos de acceso | trazabilidad (línea 41) |

---

## 17. Resumen cuantitativo del documento de requerimientos

| Bloque | Prefijo | Cantidad | Naturaleza |
|--------|---------|----------|------------|
| Contexto, objetivos y alcance | REQ-CTX | 38 | Alto nivel y reglas de flexibilidad |
| Electrónica I | REQ-ELE | 30 | Hardware, firmware y PCB |
| Seguridad Informática | REQ-SEG | 68 | Identidades, BD, SSH, RADIUS, HA, pruebas, logs |
| Articulación interdisciplinaria | REQ-INT | 14 | BD, Data Center, Cloud |
| Arquitectura | REQ-ARQ | 13 | Capas e interfaces |
| Stack tecnológico | REQ-RES | 26 | Herramientas y equivalentes |
| Proceso (etapas) | REQ-PRC | 22 | Secuencia de implementación |
| Verificación (pruebas) | REQ-PRB | 18 | Matriz de 12 pruebas + fichas |
| Evaluación | REQ-EVA | 5 | Reglas de puntaje |
| Entregables y documentación | REQ-DOC | 20 | Informe, repositorio, portafolio |
| No funcionales | REQ-NFR | 33 | Calidad, seguridad, operación |
| Restricciones | REQ-RST | 10 | No negociables |
| Supuestos | REQ-SUP | 8 | Dependencias de contexto |
| Dependencias externas | REQ-DEP | 8 | Servicios y paquetes |
| Riesgos | REQ-RIS | 10 | Con mitigación |

**Total: 323 requisitos atómicos** derivados de un documento de 9 páginas, con trazabilidad a línea de origen, criterio de rúbrica, prueba y entregable.

### 17.1 Orden de prioridad recomendado para la ejecución

1. **Semana 1–2:** REQ-CTX (decisiones de arquitectura), REQ-RES (compra de componentes), REQ-PRC-01..04 (diseño).
2. **Semana 3–4:** REQ-ELE-01..21 (firmware y pruebas en protoboard), REQ-PRC-05..06 (PCB).
3. **Semana 5–6:** REQ-SEG-01..24 (aplicación, hashing, 2FA, SQLi), REQ-PRC-07..12.
4. **Semana 7–8:** REQ-SEG-25..40 (SSH, firewall, RADIUS, 802.1X), REQ-PRC-13..15.
5. **Semana 9–10:** REQ-SEG-41..49 (nube, replicación, conmutación), REQ-PRC-16..17.
6. **Semana 11–12:** REQ-PRB-01..18 (matriz completa), REQ-SEG-50..68 (pruebas y auditoría).
7. **Semana 13–14:** REQ-DOC-01..20 (informe, repositorio, portafolio) y congelamiento de alcance.

### 17.2 Requisitos de mayor riesgo de incumplimiento

| Requisito | Riesgo | Peso en la nota |
|-----------|--------|-----------------|
| REQ-SEG-42 / REQ-SEG-45 (replicación y conmutación) | Alto | 3,0 pts |
| REQ-ELE-25..28 (PCB fabricada y funcional) | Alto | 2,5 pts |
| REQ-ELE-30 (integración funcional) | Alto | 2,5 pts |
| REQ-SEG-56..59 (auditoría sin secretos) | Medio | 2,5 pts |
| REQ-SEG-33..37 (802.1X real con AP compatible) | Medio | 2,0 pts |
