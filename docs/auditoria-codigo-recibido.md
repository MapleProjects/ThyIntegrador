# Auditoría del código recibido — `proyecto_seguridad.zip`

**Archivos útiles:** `main.py` (689 líneas), `crear_hash.py` (9 líneas), `requirements.txt`, `.env`
**Resto del ZIP:** `.venv/` de Windows (23,9 MB de binarios, no aporta nada)
**Copias preservadas:** `app/recibido/main_v1.py`, `app/recibido/crear_hash.py`, `app/recibido/env_EXPUESTO.txt`

---

## 1. Qué tienen realmente

Una aplicación de consola en Python que:

1. Se conecta a **MySQL remoto** (`203.0.113.10`) con usuario `<usuario>` / contraseña `<contraseña>`.
2. Crea un usuario de prueba con `bcrypt`.
3. Abre el puerto serial `COM5` a 9600 baudios.
4. Lee líneas del Arduino y las procesa:
   - `DHT,t,h` → inserta dos filas en `lecturas_sensor`.
   - `RFID,uid` → registra la tarjeta o la valida contra la BD.
5. Responde `ACCESS,1` / `ACCESS,0` al Arduino.

**Lo que está bien hecho:** las consultas SQL **sí son parametrizadas** (`%s` con tuplas). Eso es un punto real a favor y cubre parcialmente REQ-SEG-17.

---

## 2. Fallos de seguridad críticos

### 2.1 Credenciales de base de datos expuestas en el ZIP

```
DB_HOST=203.0.113.10
DB_USER=<usuario>
DB_PASSWORD=<contraseña>
```

Un servidor MySQL **público en internet** con usuario y contraseña triviales. Cualquiera que tenga el ZIP entra. Viola REQ-SEG-16, REQ-SEG-23 y REQ-DOC-05.

**Acción inmediata:** cambiar esa contraseña hoy, restringir el bind-address y cerrar el puerto 3306 al mundo.

### 2.2 El `.env` está dentro del ZIP entregable

El `.env` viaja con el proyecto. Viola REQ-DOC-05 (repositorio sanitizado). Debe existir solo `.env.example`.

### 2.3 Contraseña de prueba en texto claro en el `.env`

```
PASSWORD_PRUEBA=<contraseña_de_prueba>
```

Y también hardcodeada en `crear_hash.py`:

```python
password = "<contraseña_de_prueba>"
```

### 2.4 Sin 2FA TOTP — 2,5 pts perdidos

No hay `pyotp`, no hay semilla, no hay validación de token. El campo `autenticacion` se inserta como `'1FA'` fijo. **REQ-SEG-08..11 sin cumplir.**

### 2.5 Sin RBAC real

`ROL_USUARIO = 3` está hardcodeado. No hay verificación de permisos en ninguna parte: cualquier usuario autenticado hace lo mismo. **REQ-SEG-20 sin cumplir.**

### 2.6 Sin política de bloqueo

No hay contador de intentos fallidos ni bloqueo de cuenta. **REQ-SEG-52 sin cumplir.**

### 2.7 Sin validación de entradas

`linea.split(",")` y `float(partes[1])` sin validar longitud, rango ni tipo más allá de un `try/except ValueError`. **REQ-SEG-19 parcial.**

### 2.8 Sin logs estructurados

Todo va a `print()`. No hay archivo de log, ni JSON, ni rotación. **REQ-SEG-56..61 sin cumplir.**

### 2.9 `requirements.txt` corrupto

El archivo está en **UTF-16 LE con BOM** (típico de PowerShell `>`). No se puede instalar:

```
M-^?M-~m^@y^@s^@q^@l^@-^@c^@o^@n^@n^@e^@c^@t^@o^@r...
```

Además usa `mysql-connector-python`, no el conector `mariadb` que pide la guía (REQ-RES-14).

---

## 3. Fallos funcionales

| # | Problema | Línea | Impacto |
|---|----------|-------|---------|
| 1 | `MODO_REGISTRO=1` en el `.env` | — | **El sistema no valida accesos, solo registra tarjetas.** Si lo dejan así, la prueba 3 falla |
| 2 | `guardar_lectura(conexion, 1, valor, unidad)` con `dispositivo_id` hardcodeado a `1` | 205 | Ignora `DISPOSITIVO_ID` del `.env` |
| 3 | Guarda temperatura y humedad en la **misma tabla** con columna `unidad` | 531-541 | Modelo pobre: no se puede graficar ni comparar. Viola REQ-INT-01 |
| 4 | `IP_LOCAL = "127.0.0.1"` hardcodeado | 37 | Todos los intentos quedan con la misma IP falsa. Inútil para auditoría |
| 5 | Sin `try/except` en `arduino.write()` | 578-580 | Si se desconecta el Arduino, el programa muere |
| 6 | `conexion.reconnect()` dentro del `while` sin `try` | 655 | Si falla la reconexión, excepción no capturada |
| 7 | Sin cierre limpio del servo si el programa muere | — | La puerta puede quedar abierta |
| 8 | Sin `timeout` en `readline()` más allá del `timeout=1` del puerto | 636 | Aceptable, pero bloquea el lazo |
| 9 | Sin manejo de tarjeta duplicada en modo registro | 346 | Solo imprime "ya está registrada", no actualiza |
| 10 | `crear_usuario_prueba` se ejecuta **siempre** al arrancar | 611 | En producción crearía usuarios no deseados |

---

## 4. Lo que NO existe en absoluto

Comparado con los 68 requisitos de Seguridad Informática:

| Bloque | Estado |
|--------|--------|
| A. Identidades y 2FA | ⚠️ 30 % (solo bcrypt y CRUD básico de tarjetas) |
| B. Seguridad de BD | ⚠️ 40 % (consultas parametrizadas sí, menor privilegio no, RBAC no, hardening no) |
| C. SSH por llaves | ❌ 0 % |
| D. FreeRADIUS / 802.1X | ❌ 0 % |
| E. Replicación y contingencia | ❌ 0 % |
| F. Pruebas de seguridad | ❌ 0 % |
| G. Auditoría de logs | ❌ 0 % (solo tablas `intentos_login` y `eventos_acceso`, sin logging de aplicación) |

**No hay:** `schema.sql`, `grants.sql`, tablas RADIUS, configuración de SSH, firewall, ni una sola prueba ejecutada.

---

## 5. Correcciones prioritarias

### Hoy mismo
1. **Cambiar la contraseña de MySQL** y cerrar el puerto 3306 al mundo.
2. Sacar el `.env` del ZIP y del repositorio.
3. Poner `MODO_REGISTRO=0` para poder validar accesos.

### Esta semana
4. Reescribir `requirements.txt` en UTF-8 con el conector `mariadb`.
5. Añadir 2FA TOTP con `pyotp` (enrolamiento + QR + validación + anti-replay).
6. Implementar RBAC con verificación real de permisos.
7. Añadir política de bloqueo por intentos fallidos.
8. Logging estructurado JSON a archivo, sin secretos.
9. Separar `lecturas_sensor` en dos columnas (`temperatura`, `humedad`) o dos tablas.

### Después
10. `schema.sql` normalizado + `grants.sql` con menor privilegio.
11. SSH por llaves, firewall, fail2ban.
12. FreeRADIUS + MariaDB + 802.1X.
13. Replicación nube→local con RTO/RPO.
14. Las 12 pruebas con ficha y evidencia.

---

## 6. Veredicto

Tienen un **prototipo de consola funcional** que demuestra el flujo RFID → BD → servo. Eso vale para la prueba 3 y parte de la 1.

Pero de los 68 requisitos de Seguridad Informática cubren **como máximo 12**, y de los 30 de Electrónica cubren **10**. **Falta el 78 % del proyecto**, incluyendo todo lo que vale más puntos: replicación (3,0), auditoría (2,5), 2FA (2,5), RADIUS (2,0) y PCB (4,0 entre diseño y fabricación).
