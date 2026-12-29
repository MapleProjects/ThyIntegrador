
#include <SPI.h>
#include <MFRC522.h>
#include <DHT.h>
#include <Servo.h>

// =================================================
// 1. CONFIGURACION DE PINES
// =================================================

// RFID RC522
#define SS_PIN 53
#define RST_PIN 5

// DHT11
#define DHT_PIN 2
#define DHT_TYPE DHT11

// LEDs
#define LED_VERDE 7
#define LED_ROJO 8

// Servo
#define SERVO_PIN 6

// =================================================
// 2. OBJETOS
// =================================================

MFRC522 rfid(SS_PIN, RST_PIN);

DHT dht(DHT_PIN, DHT_TYPE);

Servo servo;

// =================================================
// 3. VARIABLES
// =================================================

unsigned long tiempoDHT = 0;
unsigned long tiempoRFID = 0;
unsigned long tiempoApertura = 0;

const unsigned long intervaloDHT = 2000;
const unsigned long intervaloRFID = 500;
const unsigned long duracionApertura = 3000;

bool servoAbierto = false;

const int posicionCerrado = 0;
const int posicionAbierto = 90;

// =================================================
// 4. INICIALIZAR HARDWARE
// =================================================

void iniciarSistema() {

  Serial.begin(9600);

  pinMode(LED_VERDE, OUTPUT);
  pinMode(LED_ROJO, OUTPUT);

  digitalWrite(LED_VERDE, LOW);
  digitalWrite(LED_ROJO, LOW);

  SPI.begin();

  rfid.PCD_Init();

  dht.begin();

  servo.attach(SERVO_PIN);
  servo.write(posicionCerrado);

  Serial.println("SISTEMA_INICIADO");
}

// =================================================
// 5. CONTROLAR LEDS
// =================================================

void apagarLeds() {

  digitalWrite(LED_VERDE, LOW);
  digitalWrite(LED_ROJO, LOW);
}

void indicarAcceso(bool permitido) {

  apagarLeds();

  if (permitido) {

    digitalWrite(LED_VERDE, HIGH);

  } else {

    digitalWrite(LED_ROJO, HIGH);
  }
}

// =================================================
// 6. CONTROLAR SERVOMOTOR
// =================================================

void abrirPuerta() {

  servo.write(posicionAbierto);

  servoAbierto = true;

  tiempoApertura = millis();
}

void cerrarPuerta() {

  servo.write(posicionCerrado);

  servoAbierto = false;
}

void controlarPuerta() {

  if (servoAbierto) {

    if (millis() - tiempoApertura >= duracionApertura) {

      cerrarPuerta();

      Serial.println("PUERTA_CERRADA");
    }
  }
}

// =================================================
// 7. LEER SENSOR DHT11
// =================================================

void leerDHT() {

  float humedad = dht.readHumidity();

  float temperatura = dht.readTemperature();

  if (isnan(humedad) || isnan(temperatura)) {

    Serial.println("ERROR");

    return;
  }

  Serial.print("DHT,");

  Serial.print(temperatura, 2);

  Serial.print(",");

  Serial.println(humedad, 2);
}

// =================================================
// 8. LEER TARJETA RFID
// =================================================

void leerRFID() {

  // Comprobar si existe una tarjeta nueva

  if (!rfid.PICC_IsNewCardPresent()) {
    return;
  }

  if (!rfid.PICC_ReadCardSerial()) {
    return;
  }

  // Obtener UID

  String uid = "";

  for (byte i = 0; i < rfid.uid.size; i++) {

    if (rfid.uid.uidByte[i] < 0x10) {
      uid += "0";
    }

    uid += String(
      rfid.uid.uidByte[i],
      HEX
    );

    if (i < rfid.uid.size - 1) {
      uid += ":";
    }
  }

  uid.toUpperCase();

  // Enviar UID a Python

  Serial.print("RFID,");

  Serial.println(uid);

  // Finalizar comunicacion con tarjeta

  rfid.PICC_HaltA();

  rfid.PCD_StopCrypto1();
}

// =================================================
// 9. RECIBIR AUTORIZACION DE PYTHON
// =================================================

void recibirRespuestaPython() {

  if (Serial.available() > 0) {

    String respuesta = Serial.readStringUntil('\n');

    respuesta.trim();

    if (respuesta == "ACCESS,1") {

      Serial.println("ACCESO_AUTORIZADO");

      indicarAcceso(true);

      abrirPuerta();

    }

    else if (respuesta == "ACCESS,0") {

      Serial.println("ACCESO_DENEGADO");

      indicarAcceso(false);
    }
  }
}

// =================================================
// 10. CONFIGURACION INICIAL
// =================================================

void setup() {

  iniciarSistema();
}

// =================================================
// 11. BUCLE PRINCIPAL
// =================================================

void loop() {

  unsigned long tiempoActual = millis();

  // Lectura periodica DHT11

  if (tiempoActual - tiempoDHT >= intervaloDHT) {

    tiempoDHT = tiempoActual;

    leerDHT();
  }

  // Lectura RFID

  if (tiempoActual - tiempoRFID >= intervaloRFID) {

    tiempoRFID = tiempoActual;

    leerRFID();
  }

  // Recibir respuesta de Python

  recibirRespuestaPython();

  // Cerrar puerta despues del tiempo establecido

  controlarPuerta();
}
