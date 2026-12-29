#!/usr/bin/env python3
"""
Ruteo en F.Cu de la placa completa con conectores.
Estrategia: cada net usa un canal horizontal propio en la franja libre
entre los conectores (y=20..44) y baja/sube en vertical por columnas
distintas, de modo que no haya cruces.
"""
import pcbnew
import os

BASE = "/home/maple/Escritorio/Universidad/ThyIntegrador/hardware"
BOARD = os.path.join(BASE, "ThyIntegrador_PCB.kicad_pcb")
board = pcbnew.LoadBoard(BOARD)

def mm(v):
    return pcbnew.FromMM(v)

net_map = {}
for name in ["GATE_PWM","MOSFET_GATE","FAN_NEG","GND","FAN_POS","VCC",
             "LED_R","LED_G","LED_B","DHT_DATA","SERVO_PWM",
             "RFID_SS","RFID_RST","RFID_MOSI","RFID_MISO","RFID_SCK"]:
    ni = board.FindNet(name)
    if ni:
        net_map[name] = ni

def pad_pos(ref, num):
    for fp in board.GetFootprints():
        if fp.GetReference() == ref:
            for pad in fp.Pads():
                if pad.GetNumber() == num:
                    p = pad.GetPosition()
                    return (pcbnew.ToMM(p.x), pcbnew.ToMM(p.y))
    return None

def ruta(puntos, net, ancho=0.4):
    for i in range(len(puntos) - 1):
        t = pcbnew.PCB_TRACK(board)
        t.SetStart(pcbnew.VECTOR2I(mm(puntos[i][0]), mm(puntos[i][1])))
        t.SetEnd(pcbnew.VECTOR2I(mm(puntos[i+1][0]), mm(puntos[i+1][1])))
        t.SetWidth(mm(ancho))
        t.SetLayer(pcbnew.F_Cu)
        t.SetNet(net_map[net])
        board.Add(t)

# Canales horizontales unicos por net (franja libre y=20..44)
CANAL = {
    "RFID_RST":  20.0,
    "RFID_SS":   22.0,
    "RFID_MOSI": 24.0,
    "RFID_MISO": 26.0,
    "RFID_SCK":  28.0,
    "DHT_DATA":  31.0,
    "SERVO_PWM": 33.0,
    "GATE_PWM":  36.0,
    "MOSFET_GATE": 39.0,
    "FAN_NEG":   42.0,
    "FAN_POS":   44.0,
    "VCC":       17.0,
    "LED_R":     50.0,
    "LED_G":     53.0,
    "LED_B":     56.0,
}

RUTAS = [
    # --- SPI del RC522 (J2 -> J1), orden monotono ---
    ("J2", "2", "J1", "6", "RFID_RST"),
    ("J2", "4", "J1", "7", "RFID_SS"),
    ("J2", "5", "J1", "8", "RFID_MOSI"),
    ("J2", "6", "J1", "9", "RFID_MISO"),
    ("J2", "7", "J1", "10", "RFID_SCK"),
    # --- Alimentacion ---
    ("J5", "1", "J1", "3", "VCC"),
    ("J5", "1", "J2", "1", "VCC"),
    ("J5", "1", "J3", "1", "VCC"),
    ("J5", "1", "J4", "2", "VCC"),
    # --- Sensores ---
    ("J3", "2", "J1", "4", "DHT_DATA"),
    ("J4", "1", "J1", "5", "SERVO_PWM"),
    # --- Potencia ---
    ("R1", "2", "Q1", "1", "MOSFET_GATE"),
    ("R2", "1", "Q1", "1", "MOSFET_GATE"),
    ("Q1", "2", "D1", "1", "FAN_NEG"),
    ("D1", "2", "J5", "1", "FAN_POS"),
    ("R1", "1", "J1", "1", "GATE_PWM"),
    # --- LED RGB ---
    ("R3", "1", "D2", "1", "LED_R"),
    ("R4", "1", "D2", "2", "LED_G"),
    ("R5", "1", "D2", "3", "LED_B"),
    ("R3", "2", "J1", "1", "GATE_PWM"),
    ("R4", "2", "J1", "1", "GATE_PWM"),
    ("R5", "2", "J1", "1", "GATE_PWM"),
]

print("Ruteando:")
ok = 0
for item in RUTAS:
    r1, p1, r2, p2, net = item[0], item[1], item[2], item[3], item[4]
    ancho = item[5] if len(item) > 5 else 0.4
    a = pad_pos(r1, p1)
    b = pad_pos(r2, p2)
    if not a or not b:
        print(f"  FALLO {r1}.{p1} -> {r2}.{p2}")
        continue
    c = CANAL.get(net, 35.0)
    # L: vertical desde el pad hasta el canal, horizontal, vertical hasta el destino
    ruta([a, (a[0], c), (b[0], c), b], net, ancho)
    ok += 1
    print(f"  {r1}.{p1} -> {r2}.{p2}  [{net}] canal y={c}")

filler = pcbnew.ZONE_FILLER(board)
filler.Fill(board.Zones())
board.Save(BOARD)

tracks = list(board.GetTracks())
print(f"\nRutas: {ok}")
print(f"Tracks: {len(tracks)} (F.Cu: {sum(1 for t in tracks if t.GetLayer()==pcbnew.F_Cu)}, B.Cu: {sum(1 for t in tracks if t.GetLayer()==pcbnew.B_Cu)})")
