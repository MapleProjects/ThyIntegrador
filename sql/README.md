# sql/

Archivos esperados (REQ-DOC-17):

- `schema.sql` — DDL del esquema normalizado (3FN): usuarios, roles, usuario_rol,
  tarjetas_rfid, accesos, eventos_auditoria, lecturas_ambientales, dispositivos.
- `grants.sql` — GRANT por rol con principio de menor privilegio (REQ-SEG-16, REQ-INT-03).
- `radius.sql` — tablas de FreeRADIUS: radcheck, radreply, radusergroup, radacct (REQ-SEG-38).
- `seed.sql` — datos de prueba SIN contraseñas reales.

Regla: ninguna consulta concatenada. Todo parametrizado (REQ-SEG-17).
