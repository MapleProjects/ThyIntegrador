#!/usr/bin/env python3
"""
PCB de una cara del ThyIntegrador - VERSION COMPLETA CON CONECTORES.
Clave del diseno: los pines del MEGA (J1) estan ordenados en el MISMO orden
que los del RC522 (J2), de modo que las 5 lineas SPI son monotonas y no se
cruzan entre si.
"""
import pcbnew
import os

BASE = "/home/maple/Escritorio/Universidad/ThyIntegrador/hardware"
BOARD = os.path.join(BASE, "ThyIntegrador_PCB.kicad_pcb")
FP_LIB = "/usr/share/kicad/footprints"

board = pcbnew.LoadBoard(BOARD)

def mm(v):
    return pcbnew.FromMM(v)

# ---------- Limpiar ----------
for fp in list(board.GetFootprints()):
    board.Delete(fp)
for t in list(board.GetTracks()):
    board.Delete(t)
for d in list(board.GetDrawings()):
    if d.GetLayer() == pcbnew.Edge_Cuts:
        board.Delete(d)
for z in list(board.Zones()):
    board.Delete(z)

# ---------- Contorno 100 x 65 mm ----------
W, H = 100.0, 65.0
corners = [(0, 0), (W, 0), (W, H), (0, H)]
for i in range(4):
    seg = pcbnew.PCB_SHAPE(board)
    seg.SetShape(pcbnew.SHAPE_T_SEGMENT)
    seg.SetStart(pcbnew.VECTOR2I(mm(corners[i][0]), mm(corners[i][1])))
    seg.SetEnd(pcbnew.VECTOR2I(mm(corners[(i+1) % 4][0]), mm(corners[(i+1) % 4][1])))
    seg.SetLayer(pcbnew.Edge_Cuts)
    seg.SetWidth(mm(0.1))
    board.Add(seg)

# ---------- Nets ----------
NETS = ["GATE_PWM", "MOSFET_GATE", "FAN_NEG", "GND", "FAN_POS", "VCC",
        "LED_R", "LED_G", "LED_B", "DHT_DATA", "SERVO_PWM",
        "RFID_SS", "RFID_RST", "RFID_MOSI", "RFID_MISO", "RFID_SCK"]
net_map = {}
for name in NETS:
    ni = board.FindNet(name)
    if ni is None:
        ni = pcbnew.NETINFO_ITEM(board, name)
        board.Add(ni)
    net_map[name] = ni

# ---------- Componentes ----------
COMPONENTES = [
    # Conectores a la izquierda
    ("J1", "Connector_PinHeader_2.54mm", "PinHeader_1x10_P2.54mm_Vertical", 12.0, 12.0, 0, "MEGA"),
    ("J2", "Connector_PinHeader_2.54mm", "PinHeader_1x08_P2.54mm_Vertical", 42.0, 12.0, 0, "RC522"),
    ("J3", "Connector_PinHeader_2.54mm", "PinHeader_1x04_P2.54mm_Vertical", 12.0, 48.0, 0, "DHT11"),
    ("J4", "Connector_PinHeader_2.54mm", "PinHeader_1x03_P2.54mm_Vertical", 30.0, 48.0, 0, "SERVO"),
    ("J5", "TerminalBlock", "TerminalBlock_MaiXu_MX126-5.0-02P_1x02_P5.00mm", 48.0, 48.0, 0, "POWER"),
    # Etapa de potencia a la derecha
    ("Q1", "Package_TO_SOT_THT", "TO-220-3_Vertical", 68.0, 30.0, 0, "IRLZ44N"),
    ("D1", "Diode_THT", "D_DO-41_SOD81_P10.16mm_Horizontal", 68.0, 45.0, 0, "1N4007"),
    ("R1", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 55.0, 58.0, 0, "220"),
    ("R2", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 68.0, 58.0, 0, "10k"),
    # LED RGB y sus tres resistencias
    ("D2", "LED_THT", "LED_D5.0mm-4_RGB", 90.0, 12.0, 0, "LED_RGB"),
    ("R3", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 82.0, 58.0, 0, "220"),
    ("R4", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 90.0, 45.0, 0, "220"),
    ("R5", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 90.0, 32.0, 0, "220"),
]

for ref, lib, fpname, x, y, rot, value in COMPONENTES:
    fp = pcbnew.FootprintLoad(os.path.join(FP_LIB, f"{lib}.pretty"), fpname)
    if fp is None:
        print(f"  ERROR: {fpname}")
        continue
    fp.SetReference(ref)
    fp.SetValue(value)
    fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
    if rot:
        fp.SetOrientationDegrees(rot)
    board.Add(fp)

# ---------- Nets en pads ----------
# J1 MEGA ordenado para que el SPI sea monotono respecto a J2
PAD_NETS = {
    ("J1", "1"): "GATE_PWM",   ("J1", "2"): "GND",        ("J1", "3"): "VCC",
    ("J1", "4"): "DHT_DATA",   ("J1", "5"): "SERVO_PWM",
    ("J1", "6"): "RFID_RST",   ("J1", "7"): "RFID_SS",
    ("J1", "8"): "RFID_MOSI",  ("J1", "9"): "RFID_MISO",  ("J1", "10"): "RFID_SCK",
    # J2 RC522
    ("J2", "1"): "VCC",        ("J2", "2"): "RFID_RST",   ("J2", "3"): "GND",
    ("J2", "4"): "RFID_SS",    ("J2", "5"): "RFID_MOSI",  ("J2", "6"): "RFID_MISO",
    ("J2", "7"): "RFID_SCK",
    # J3 DHT11
    ("J3", "1"): "VCC",        ("J3", "2"): "DHT_DATA",   ("J3", "3"): "GND",
    # J4 SERVO
    ("J4", "1"): "SERVO_PWM",  ("J4", "2"): "VCC",        ("J4", "3"): "GND",
    # J5 POWER
    ("J5", "1"): "VCC",        ("J5", "2"): "GND",
    # Potencia
    ("Q1", "1"): "MOSFET_GATE", ("Q1", "2"): "FAN_NEG",   ("Q1", "3"): "GND",
    ("D1", "1"): "FAN_NEG",     ("D1", "2"): "FAN_POS",
    ("R1", "1"): "GATE_PWM",    ("R1", "2"): "MOSFET_GATE",
    ("R2", "1"): "MOSFET_GATE", ("R2", "2"): "GND",
    # LED RGB: 1=R, 2=G, 3=B, 4=comun
    ("D2", "1"): "LED_R", ("D2", "2"): "LED_G", ("D2", "3"): "LED_B", ("D2", "4"): "GND",
    ("R3", "1"): "LED_R", ("R3", "2"): "GATE_PWM",
    ("R4", "1"): "LED_G", ("R4", "2"): "GATE_PWM",
    ("R5", "1"): "LED_B", ("R5", "2"): "GATE_PWM",
}
asignados = 0
for fp in board.GetFootprints():
    ref = fp.GetReference()
    for pad in fp.Pads():
        key = (ref, pad.GetNumber())
        if key in PAD_NETS:
            pad.SetNet(net_map[PAD_NETS[key]])
            asignados += 1
print(f"Pads con net: {asignados}")

# ---------- Plano de cobre GND ----------
zone = pcbnew.ZONE(board)
zone.SetLayer(pcbnew.F_Cu)
zone.SetNet(net_map["GND"])
zone.SetLocalClearance(mm(0.3))
zone.SetMinThickness(mm(0.25))
zone.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
outline = zone.Outline()
outline.NewOutline()
margin = 0.6
for (x, y) in [(margin, margin), (W-margin, margin), (W-margin, H-margin), (margin, H-margin)]:
    outline.Append(mm(x), mm(y))
board.Add(zone)

filler = pcbnew.ZONE_FILLER(board)
filler.Fill(board.Zones())
board.Save(BOARD)

print(f"Componentes: {len(board.GetFootprints())}")
print(f"Contorno: {W} x {H} mm")
print(f"Guardado: {BOARD}")
