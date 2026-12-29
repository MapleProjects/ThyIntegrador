
import os
import time
import serial
import mysql.connector
import bcrypt

from dotenv import load_dotenv
from mysql.connector import Error

# =====================================================
# 1. CONFIGURACION
# =====================================================

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = int(os.getenv("DB_PORT", "3306"))

PUERTO = os.getenv("PUERTO", "COM5")
BAUDIOS = int(os.getenv("BAUDIOS", "9600"))

USUARIO_PRUEBA = os.getenv("USUARIO_PRUEBA", "prueba")
EMAIL_PRUEBA = os.getenv(
    "EMAIL_PRUEBA", "prueba@seguridad.com"
)
PASSWORD_PRUEBA = os.getenv("PASSWORD_PRUEBA")

MODO_REGISTRO = os.getenv(
    "MODO_REGISTRO", "0"
) == "1"

ROL_USUARIO = 3
IP_LOCAL = "127.0.0.1"

# =====================================================
# 2. CONEXION MYSQL
# =====================================================

def conectar_base_datos():

    try:

        if not all([
            DB_HOST,
            DB_USER,
            DB_PASSWORD,
            DB_NAME
        ]):
            print("Faltan variables de MySQL en .env")
            return None

        conexion = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            port=DB_PORT,
            connection_timeout=10
        )

        if conexion.is_connected():
            print("Conexion con MySQL exitosa")
            return conexion

    except Error as error:
        print("Error MySQL:", error)

    return None


# =====================================================
# 3. CREAR USUARIO DE PRUEBA SI NO EXISTE
# =====================================================

def crear_usuario_prueba(conexion):

    if not PASSWORD_PRUEBA:
        raise ValueError(
            "Define PASSWORD_PRUEBA en el archivo .env"
        )

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT id
        FROM usuarios
        WHERE username = %s
        """,
        (USUARIO_PRUEBA,)
    )

    usuario = cursor.fetchone()

    if usuario:

        usuario_id = usuario[0]

        print(
            f"Usuario de prueba existente. ID: {usuario_id}"
        )

        cursor.close()
        return usuario_id

    password_hash = bcrypt.hashpw(
        PASSWORD_PRUEBA.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    cursor.execute(
        """
        INSERT INTO usuarios
        (
            username,
            email,
            password_hash,
            rol_id,
            autenticacion,
            activo
        )
        VALUES (%s, %s, %s, %s, '1FA', 1)
        """,
        (
            USUARIO_PRUEBA,
            EMAIL_PRUEBA,
            password_hash,
            ROL_USUARIO
        )
    )

    conexion.commit()

    usuario_id = cursor.lastrowid

    cursor.close()

    print("--------------------------------")
    print("USUARIO DE PRUEBA CREADO")
    print("Usuario:", USUARIO_PRUEBA)
    print("ID:", usuario_id)
    print("Rol: usuario")
    print("--------------------------------")

    return usuario_id


# =====================================================
# 4. CONECTAR ARDUINO
# =====================================================

def conectar_arduino():

    try:

        arduino = serial.Serial(
            port=PUERTO,
            baudrate=BAUDIOS,
            timeout=1
        )

        time.sleep(2)

        # Limpiar datos antiguos del puerto
        arduino.reset_input_buffer()

        print("Arduino conectado correctamente")

        return arduino

    except serial.SerialException as error:

        print("Error al conectar Arduino:", error)

        return None


# =====================================================
# 5. GUARDAR TEMPERATURA Y HUMEDAD
# =====================================================

def guardar_lectura(conexion, valor, unidad):

    cursor = conexion.cursor()

    try:

        consulta = """
            INSERT INTO lecturas_sensor
            (
                dispositivo_id,
                valor,
                unidad,
                lectura_en_grados
            )
            VALUES (%s, %s, %s, CURRENT_TIMESTAMP)
        """

        cursor.execute(
            consulta,
            (1, valor, unidad)
        )

        conexion.commit()

        print(f"Lectura guardada: {valor} {unidad}")

    except Error as error:

        conexion.rollback()

        print("Error guardando lectura:", error)

    finally:
        cursor.close()


# =====================================================
# 6. REGISTRAR INTENTO DE LOGIN
# =====================================================

def registrar_intento(
    conexion,
    username,
    exito
):

    cursor = conexion.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO intentos_login
            (
                username,
                ip,
                exito,
                paso,
                intentado_en
            )
            VALUES (%s, %s, %s, 'RFID', CURRENT_TIMESTAMP)
            """,
            (
                username,
                IP_LOCAL,
                1 if exito else 0
            )
        )

        conexion.commit()

    except Error as error:

        conexion.rollback()
        print("Error registrando intento:", error)

    finally:
        cursor.close()


# =====================================================
# 7. REGISTRAR EVENTO DE ACCESO
# =====================================================

def registrar_evento(
    conexion,
    usuario_id,
    tarjeta_id,
    resultado,
    motivo
):

    cursor = conexion.cursor()

    permitido = resultado == "PERMITIDO"

    led = "VERDE" if permitido else "ROJO"

    try:

        cursor.execute(
            """
            INSERT INTO eventos_acceso
            (
                usuario_id,
                tarjeta_id,
                metodo,
                resultado,
                motivo,
                led_color,
                servo_abierto,
                ocurrido_en
            )
            VALUES (%s, %s, 'RFID', %s, %s, %s, %s,
                    CURRENT_TIMESTAMP)
            """,
            (
                usuario_id,
                tarjeta_id,
                resultado,
                motivo,
                led,
                1 if permitido else 0
            )
        )

        conexion.commit()

    except Error as error:

        conexion.rollback()

        print("Error registrando evento:", error)

    finally:
        cursor.close()


# =====================================================
# 8. REGISTRO DE TARJETA RFID
# =====================================================

def registrar_tarjeta(conexion, uid, usuario_id):

    cursor = conexion.cursor()

    try:

        # Comprobar si el UID ya existe
        cursor.execute(
            """
            SELECT id, activa
            FROM tarjetas_rfid
            WHERE uid = %s
            """,
            (uid,)
        )

        tarjeta = cursor.fetchone()

        if tarjeta:

            print("Esta tarjeta ya esta registrada.")

            return

        # Registrar tarjeta asociada al usuario
        cursor.execute(
            """
            INSERT INTO tarjetas_rfid
            (
                uid,
                tipo,
                usuario_id,
                activa,
                creada_en
            )
            VALUES (%s, 'CARD', %s, 1, CURRENT_TIMESTAMP)
            """,
            (uid, usuario_id)
        )

        conexion.commit()

        print("--------------------------------")
        print("TARJETA REGISTRADA CORRECTAMENTE")
        print("UID:", uid)
        print("Usuario:", USUARIO_PRUEBA)
        print("ID usuario:", usuario_id)
        print("--------------------------------")

    except Error as error:

        conexion.rollback()

        print("Error registrando tarjeta:", error)

    finally:
        cursor.close()


# =====================================================
# 9. VALIDAR TARJETA RFID
# =====================================================

def validar_tarjeta(conexion, uid):

    cursor = conexion.cursor()

    try:

        cursor.execute(
            """
            SELECT
                t.id,
                t.usuario_id,
                t.activa,
                u.username,
                u.activo
            FROM tarjetas_rfid t
            INNER JOIN usuarios u
                ON t.usuario_id = u.id
            WHERE t.uid = %s
            """,
            (uid,)
        )

        tarjeta = cursor.fetchone()

        if tarjeta is None:

            print("ACCESO DENEGADO: tarjeta desconocida")

            registrar_intento(
                conexion,
                "DESCONOCIDO",
                False
            )

            registrar_evento(
                conexion,
                None,
                None,
                "DENEGADO",
                "TARJETA_NO_REGISTRADA"
            )

            return False

        tarjeta_id = tarjeta[0]
        usuario_id = tarjeta[1]
        tarjeta_activa = tarjeta[2]
        username = tarjeta[3]
        usuario_activo = tarjeta[4]

        # Comprobar estado de tarjeta y usuario

        if not tarjeta_activa:

            motivo = "TARJETA_INACTIVA"
            permitido = False

        elif not usuario_activo:

            motivo = "USUARIO_INACTIVO"
            permitido = False

        else:

            motivo = "ACCESO_AUTORIZADO"
            permitido = True

        registrar_intento(
            conexion,
            username,
            permitido
        )

        registrar_evento(
            conexion,
            usuario_id,
            tarjeta_id,
            "PERMITIDO" if permitido else "DENEGADO",
            motivo
        )

        if permitido:

            print("--------------------------------")
            print("ACCESO PERMITIDO")
            print("Bienvenido:", username)
            print("UID:", uid)
            print("--------------------------------")

        else:

            print("--------------------------------")
            print("ACCESO DENEGADO")
            print("Usuario:", username)
            print("Motivo:", motivo)
            print("--------------------------------")

        return permitido

    except Error as error:

        print("Error validando RFID:", error)
        return False

    finally:
        cursor.close()


# =====================================================
# 10. PROCESAR DATOS DEL ARDUINO
# =====================================================

def procesar_datos(
    linea,
    arduino,
    conexion,
    usuario_id
):

    partes = linea.split(",")

    # -----------------------------------------------
    # TEMPERATURA Y HUMEDAD
    # -----------------------------------------------

    if len(partes) == 3 and partes[0] == "DHT":

        try:

            temperatura = float(partes[1])
            humedad = float(partes[2])

            print(
                f"Temperatura: {temperatura:.2f} C"
            )

            print(
                f"Humedad: {humedad:.2f} %"
            )

            guardar_lectura(
                conexion,
                temperatura,
                "°C"
            )

            guardar_lectura(
                conexion,
                humedad,
                "%"
            )

        except ValueError:

            print("Lectura DHT incorrecta:", linea)

    # -----------------------------------------------
    # TARJETA RFID
    # -----------------------------------------------

    elif len(partes) == 2 and partes[0] == "RFID":

        uid = partes[1].strip().upper()

        print("\nTarjeta detectada:", uid)

        if MODO_REGISTRO:

            registrar_tarjeta(
                conexion,
                uid,
                usuario_id
            )

            # En modo registro no se abre la puerta
            permitido = False

        else:

            permitido = validar_tarjeta(
                conexion,
                uid
            )

        # Responder al Arduino

        if permitido:
            arduino.write(b"ACCESS,1\n")
        else:
            arduino.write(b"ACCESS,0\n")

    elif linea == "ERROR":

        print("Arduino reporta error en el sensor DHT11")

    else:

        print("Dato desconocido:", linea)


# =====================================================
# 11. PROGRAMA PRINCIPAL
# =====================================================

def iniciar_sistema():

    conexion = None
    arduino = None

    try:

        print("--------------------------------")
        print("INICIANDO SISTEMA DE SEGURIDAD")
        print("--------------------------------")

        conexion = conectar_base_datos()

        if conexion is None:
            return

        usuario_id = crear_usuario_prueba(conexion)

        arduino = conectar_arduino()

        if arduino is None:
            return

        print("--------------------------------")
        print("SISTEMA DE MONITOREO INICIADO")
        print("--------------------------------")

        if MODO_REGISTRO:

            print("MODO: REGISTRO DE TARJETAS")
            print("Acerca una tarjeta al lector RC522")

        else:

            print("MODO: VALIDACION DE ACCESO")
            print("Acerca tu tarjeta para ingresar")

        while True:

            if arduino.in_waiting > 0:

                linea = arduino.readline().decode(
                    "utf-8",
                    errors="ignore"
                ).strip()

                if linea:

                    procesar_datos(
                        linea,
                        arduino,
                        conexion,
                        usuario_id
                    )

            # Comprobar conexion MySQL
            if not conexion.is_connected():

                print("Reconectando MySQL...")

                conexion.reconnect(
                    attempts=3,
                    delay=2
                )

    except KeyboardInterrupt:

        print("\nSistema detenido por el usuario")

    except Exception as error:

        print("Error general:", error)

    finally:

        if arduino is not None and arduino.is_open:

            arduino.close()

            print("Puerto serial cerrado")

        if conexion is not None and conexion.is_connected():

            conexion.close()

            print("Conexion MySQL cerrada")


# =====================================================
# 12. EJECUCION
# =====================================================

if __name__ == "__main__":

    iniciar_sistema()
