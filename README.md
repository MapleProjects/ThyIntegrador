# ThyIntegrador — Smart Data Center

Proyecto Integrador: **Electrónica I (15 pts) + Seguridad Informática (15 pts)**
Carrera: Tecnología Superior en Administración de Infraestructura y Plataformas Tecnológicas
Sede: Campus Balzay · Periodo: Sep 2026 – Feb 2027 · **Presentación: 14 de septiembre de 2026**

---

## Qué es esto

Prototipo funcional de Data Center inteligente con:

1. **Monitoreo ambiental** (temperatura/humedad) y **control PWM proporcional** de ventilador DC.
2. **Control de acceso físico** por RFID + servomotor + señalización LED RGB.
3. **PCB** diseñada, fabricada y montada.
4. **Aplicación administrativa** en Python + MariaDB con Argon2id/bcrypt, 2FA TOTP, consultas parametrizadas y RBAC.
5. **SSH solo por llaves** y **802.1X con FreeRADIUS + MariaDB**.
6. **Replicación MariaDB** nube → local con RTO/RPO y conmutación demostrada.
7. **Auditoría de logs** sin secretos.

---

## Estructura del repositorio

```
ThyIntegrador/
├── docs/
│   ├── guia-proyecto-integrador.pdf      documento oficial del docente
│   ├── requerimientos.md                 323 requisitos derivados (LEER PRIMERO)
│   ├── mapa-documento.md                 índice de lectura del PDF
│   ├── auditoria-firmware-v1.md          brechas del firmware recibido
│   └── COBERTURA.md                      tablero: qué falta por cubrir
├── firmware/                             Arduino (MEGA)
│   └── elec_actu_v1_original.ino         versión recibida, sin modificar
├── app/                                  aplicación Python
├── sql/                                  schema.sql, grants.sql, tablas RADIUS
├── config/                               sshd_config, radiusd.conf, clients.conf (sanitizados)
├── hardware/                             esquemáticos, PCB, BOM
└── evidencias/
    ├── pruebas/                          ficha por cada una de las 12 pruebas
    ├── logs/                             logs anonimizados
    └── capturas/                         capturas fechadas
```

---

## Estado actual

| Bloque | Estado |
|--------|--------|
| Requerimientos documentados | ✅ 323 requisitos con trazabilidad |
| Firmware Subsistema B (RFID/servo) | ✅ funcional (v1) |
| Firmware Subsistema A (PWM ventilador) | ❌ **no implementado** |
| LED RGB 4 estados | ❌ solo verde/rojo |
| PCB | ❌ sin diseñar |
| Aplicación Python | ❌ sin código |
| Esquema MariaDB | ❌ sin schema |
| SSH por llaves | ❌ sin configurar |
| FreeRADIUS / 802.1X | ❌ sin configurar |
| Replicación nube→local | ❌ sin configurar |
| Matriz de 12 pruebas | ❌ sin ejecutar |

Detalle completo en [`docs/COBERTURA.md`](docs/COBERTURA.md).

---

## Orden de trabajo recomendado

1. Leer `docs/requerimientos.md` (secciones 1–3 y 8).
2. Completar el firmware: control PWM del ventilador y LED RGB (ver `docs/auditoria-firmware-v1.md`).
3. Diseñar la PCB en KiCad/EasyEDA y fabricarla.
4. Construir la aplicación Python + esquema MariaDB.
5. Configurar SSH, firewall, FreeRADIUS y replicación.
6. Ejecutar las 12 pruebas y armar el portafolio.

---

## Reglas del proyecto

- **Nunca** subir secretos: sin `.env`, sin llaves privadas, sin semillas TOTP, sin dumps.
- Toda consulta SQL debe ser **parametrizada**.
- El microcontrolador **nunca** habla directo con la base de datos.
- Los logs **nunca** registran contraseñas, semillas TOTP ni llaves privadas.
