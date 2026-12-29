# config/

Archivos de configuración **sanitizados** (REQ-DOC-19). Sin secretos reales.

- `sshd_config` — PasswordAuthentication no, PermitRootLogin no, puerto no estándar (REQ-SEG-25..29).
- `radiusd.conf` — módulo SQL apuntando a MariaDB (REQ-SEG-33).
- `clients.conf` — cliente AP con secreto en placeholder.
- `eap.conf` — configuración EAP para 802.1X (REQ-SEG-34).
- `mariadb-hardening.cnf` — local_infile=0, bind-address, sin usuarios anónimos (REQ-SEG-23).
- `ufw-rules.sh` — política por defecto deny (REQ-SEG-32).
