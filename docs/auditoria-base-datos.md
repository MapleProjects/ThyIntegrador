# Auditoría de la base de datos remota — `seguridad`

**Servidor:** MySQL 8.4.13-google (Cloud SQL) · `34.73.24.53:3306`
**Base:** `seguridad` · **Fecha de auditoría:** 29 de diciembre de 2026
**Acceso:** usuario `joan@%` con contraseña `joan`

---

## 1. Veredicto general

El esquema de la base de datos es **mucho mejor de lo que el código entregado sugería**. Tiene 14 tablas con integridad referencial, índices, soporte TOTP, sesiones, bloqueo de cuentas y alertas de seguridad. **El diseño está bien pensado.**

El problema es que **está vacío y desconectado**: el `main.py` que entregaron no usa ni la mitad de las tablas, y los datos que hay son de prueba.

| Aspecto | Estado |
|---------|--------|
| Diseño del esquema | ✅ Sólido — 14 tablas, 11 FK, índices correctos |
| Normalización | ✅ 3FN — sin redundancia evidente |
| Datos reales | ❌ Vacío — 1 usuario con hash placeholder |
| Integración con el código | ❌ El `main.py` usa solo 5 de las 14 tablas |
| Seguridad del servidor | 🔴 Crítico — control total con contraseña trivial |

---

## 2. Inventario del esquema (14 tablas)

| Tabla | Filas | Propósito |
|-------|-------|-----------|
| `usuarios` | 1 | Identidades con `totp_secret`, `intentos_fallidos`, `bloqueado_hasta` |
| `roles` | 3 | admin, operador, usuario |
| `tarjetas_rfid` | 0 | UID único, tipo TAG/CARD, activa |
| `pins_teclado` | 0 | PIN hasheado por usuario (char 60 = bcrypt) |
| `sesiones` | 0 | Sesión web con IP, user_agent y expiración |
| `eventos_acceso` | 0 | Accesos físicos con método, resultado, LED y servo |
| `intentos_login` | 0 | Intentos con paso PASSWORD/TOTP/RFID/PIN |
| `auditoria` | 0 | Transacciones administrativas |
| `alertas_seguridad` | 0 | SQL_INJECTION, ESCANEO, FUERZA_BRUTA, RFID_DESCONOCIDO |
| `ips_bloqueadas` | 0 | IP con motivo y expiración |
| `nodos` | 2 | Nodo A (sensor+actuador), Nodo B (RFID+teclado+servo+LED) |
| `dispositivos` | 6 | 6 dispositivos tipados por nodo |
| `comandos_actuador` | 0 | Cola de comandos con parámetro |
| `lecturas_sensor` | 246 | 128 de temperatura y 128 de humedad |

### Integridad referencial (11 claves foráneas)

```
usuarios.rol_id              -> roles.id
tarjetas_rfid.usuario_id     -> usuarios.id
pins_teclado.usuario_id      -> usuarios.id
sesiones.usuario_id          -> usuarios.id
eventos_acceso.usuario_id    -> usuarios.id
eventos_acceso.tarjeta_id    -> tarjetas_rfid.id
auditoria.usuario_id         -> usuarios.id
comandos_actuador.dispositivo_id -> dispositivos.id
comandos_actuador.usuario_id -> usuarios.id
dispositivos.nodo_id         -> nodos.id
lecturas_sensor.dispositivo_id -> dispositivos.id
```

### Índices relevantes

- `intentos_login.idx_ip_fecha (ip, intentado_en)` — correcto para detectar fuerza bruta.
- `eventos_acceso.idx_evento_fecha (ocurrido_en)` — correcto para consultas por rango.
- `lecturas_sensor.idx_lectura (dispositivo_id, lectura_en_grados)` — correcto para series temporales.
- `tarjetas_rfid.uid` UNIQUE, `usuarios.username` UNIQUE, `usuarios.email` UNIQUE.

---

## 3. Hallazgos críticos

### 3.1 🔴 Control total del servidor con contraseña trivial

```
GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, RELOAD, SHUTDOWN, PROCESS,
      REFERENCES, INDEX, ALTER, SHOW DATABASES, CREATE TEMPORARY TABLES,
      LOCK TABLES, EXECUTE, REPLICATION SLAVE, REPLICATION CLIENT, CREATE VIEW,
      SHOW VIEW, CREATE ROUTINE, ALTER ROUTINE, CREATE USER, EVENT, TRIGGER,
      CREATE TABLESPACE, CREATE ROLE, DROP ROLE
ON *.* TO `joan`@`%` WITH GRANT OPTION
```

Además tiene el rol `cloudsqlsuperuser`. Con la contraseña `joan` y acceso desde **cualquier host** (`%`), cualquiera que tenga el ZIP puede:

- Leer, modificar o borrar **todas las bases del servidor**, incluida `escuela`.
- Crear usuarios nuevos y otorgarse más privilegios (`WITH GRANT OPTION`).
- Apagar el servidor (`SHUTDOWN`).
- Leer el log general (`INSERT ON mysql.general_log`).

**Esto es lo más grave de todo el proyecto.** No es un problema académico: es un servidor real con datos de otra base (`escuela`, 4 tablas).

### 3.2 🔴 El hash de contraseña es un texto placeholder

```sql
SELECT username, password_hash FROM usuarios;
-- prueba | PEGA_AQUI_EL_HASH_GENERADO
```

El campo `password_hash` es `char(60)` (correcto para bcrypt) pero contiene el literal `PEGA_AQUI_EL_HASH_GENERADO` de 26 caracteres. **No hay ningún hash real.** El `crear_hash.py` que entregaron nunca se ejecutó contra esta base.

Consecuencia: si el código hace `bcrypt.checkpw()`, lanza excepción o devuelve falso siempre. **Ningún usuario puede autenticarse.**

### 3.3 🔴 `local_infile = 1`

Permite cargar archivos del servidor en tablas. Combinado con `GRANT FILE` en otras cuentas, es un vector clásico de exfiltración.

### 3.4 🟠 `require_secure_transport = 0`

Las conexiones pueden ir **sin TLS**. Las credenciales viajan en claro por internet.

### 3.5 🟠 `bind_address = *`

Escucha en todas las interfaces. En Cloud SQL esto lo controla la configuración de red, pero la instancia tiene IP pública habilitada y redes autorizadas `0.0.0.0/0` (todas).

### 3.6 🟠 El código no usa el esquema completo

El `main.py` entregado solo toca 5 tablas: `usuarios`, `tarjetas_rfid`, `eventos_acceso`, `intentos_login`, `lecturas_sensor`.

**No usa:** `roles` (rol hardcodeado), `sesiones`, `auditoria`, `alertas_seguridad`, `ips_bloqueadas`, `pins_teclado`, `nodos`, `dispositivos`, `comandos_actuador`, `totp_secret`.

Es decir: **el esquema está diseñado para un sistema que el código no implementa.** Hay 9 tablas construidas y sin usar.

### 3.7 🟡 Datos de prueba sin limpiar

- 246 lecturas del 18 de diciembre entre 18:57 y 19:04 (7 minutos de captura).
- Temperatura 25,4–30,7 °C, humedad 46,6–95,5 %.
- Un usuario `prueba` con email `prueba@seguridad.com`.
- `nodos.ultimo_contacto` en NULL en ambos nodos.

---

## 4. Lo que el esquema SÍ resuelve de los requisitos

Comparado con los 323 requisitos del documento, el esquema cubre **diseño** de:

| Requisito | Estado tras la auditoría |
|-----------|--------------------------|
| REQ-INT-01 modelo normalizado 3FN | ✅ Cumple — 14 tablas sin redundancia |
| REQ-INT-02 índices y optimización | ✅ Cumple — índices compuestos correctos |
| REQ-INT-05 tabla de auditoría | ✅ Existe `auditoria` con usuario, acción, IP y fecha |
| REQ-ARQ-03 modelo de datos mínimo | ✅ Supera lo pedido — 14 tablas frente a 8 |
| REQ-SEG-03 administración de roles | ⚠️ Tabla existe, código no la usa |
| REQ-SEG-08 2FA TOTP | ⚠️ Columna `totp_secret` existe, código no la usa |
| REQ-SEG-14 política de bloqueo | ⚠️ Columnas `intentos_fallidos` y `bloqueado_hasta` existen, código no las usa |
| REQ-SEG-65 expiración de sesión | ⚠️ Tabla `sesiones` con `expira_en` existe, código no la usa |
| REQ-SEG-68 auditoría administrativa | ⚠️ Tabla `auditoria` existe, código no escribe en ella |
| REQ-SEG-16 menor privilegio | ❌ Falla — `joan` tiene GRANT ALL |
| REQ-SEG-23 hardening MariaDB | ❌ Falla — `local_infile=1`, sin TLS obligatorio |
| REQ-SEG-06 hash bcrypt | ❌ Falla — el campo tiene un placeholder |

**Conclusión:** el esquema aporta ~10 requisitos de diseño. El código aporta ~12. Pero **ninguno de los dos está conectado al otro**, y la configuración del servidor resta puntos en lugar de sumarlos.

---

## 5. Correcciones necesarias (ordenadas por urgencia)

### Hoy
1. **Cambiar la contraseña de `joan`** y quitarle `WITH GRANT OPTION`.
2. **Restringir el host** de `joan@%` a una IP concreta.
3. **Cerrar `0.0.0.0/0`** en las redes autorizadas de Cloud SQL.
4. **Generar el hash real** del usuario y actualizar `password_hash`.

### Esta semana
5. Crear un usuario `app_thyintegrador` con permisos solo sobre `seguridad` (SELECT, INSERT, UPDATE, DELETE) y sin DDL.
6. `local_infile = 0`.
7. `require_secure_transport = ON`.
8. Conectar el código a las 9 tablas que hoy ignora: `roles`, `sesiones`, `auditoria`, `alertas_seguridad`, `ips_bloqueadas`, `pins_teclado`, `nodos`, `dispositivos`, `comandos_actuador`.
9. Implementar el flujo TOTP usando `totp_secret`.
10. Implementar el bloqueo usando `intentos_fallidos` y `bloqueado_hasta`.

### Antes de la entrega
11. Limpiar los datos de prueba.
12. Exportar el `schema.sql` real desde la base (ya existe, solo hay que volcarlo).
13. Documentar el modelo en el informe.

---

## 6. Impacto en la cotización

El esquema existente **reduce el trabajo de base de datos** de 6 horas a 2 horas: no hay que diseñar el modelo, solo volcarlo, ajustar permisos y conectarlo.

Pero **añade trabajo de seguridad del servidor** que no estaba contemplado: rotar credenciales, restringir accesos, crear usuario de aplicación y endurecer la configuración. Son 3 horas adicionales.

**Neto: la cotización baja 1 hora.** Ver la proforma actualizada.
