#!/usr/bin/env python3
"""
PCB de una cara del ThyIntegrador, version 3.
Usa un PLANO DE COBRE GND en F.Cu en lugar de pistas de tierra.
Eso elimina los cruces y es la practica estandar en placas de una cara.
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

# ---------- Contorno 70 x 45 mm ----------
W, H = 70.0, 45.0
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
NETS = ["GATE_PWM", "MOSFET_GATE", "FAN_NEG", "GND", "FAN_POS", "LED_R", "LED_G", "LED_B", "VCC"]
net_map = {}
for name in NETS:
    ni = board.FindNet(name)
    if ni is None:
        ni = pcbnew.NETINFO_ITEM(board, name)
        board.Add(ni)
    net_map[name] = ni

# ---------- Componentes ----------
COMPONENTES = [
    ("Q1", "Package_TO_SOT_THT", "TO-220-3_Vertical", 20.0, 25.0, 0, "IRLZ44N"),
    ("D1", "Diode_THT", "D_DO-41_SOD81_P10.16mm_Horizontal", 40.0, 10.0, 0, "1N4007"),
    ("D2", "LED_THT", "LED_D5.0mm", 58.0, 10.0, 0, "LED_RGB"),
    ("R1", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 12.0, 38.0, 0, "220"),
    ("R2", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 28.0, 38.0, 0, "10k"),
    ("R3", "Resistor_THT", "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal", 44.0, 38.0, 0, "220"),
]
for ref, lib, fpname, x, y, rot, value in COMPONENTES:
    fp = pcbnew.FootprintLoad(os.path.join(FP_LIB, f"{lib}.pretty"), fpname)
    fp.SetReference(ref)
    fp.SetValue(value)
    fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
    if rot:
        fp.SetOrientationDegrees(rot)
    board.Add(fp)

# ---------- Nets en pads ----------
PAD_NETS = {
    ("Q1", "1"): "MOSFET_GATE", ("Q1", "2"): "FAN_NEG", ("Q1", "3"): "GND",
    ("D1", "1"): "FAN_NEG", ("D1", "2"): "FAN_POS",
    ("R1", "1"): "GATE_PWM", ("R1", "2"): "MOSFET_GATE",
    ("R2", "1"): "MOSFET_GATE", ("R2", "2"): "GND",
    ("R3", "1"): "LED_R", ("R3", "2"): "GATE_PWM",
    ("D2", "1"): "LED_R", ("D2", "2"): "GND",
}
for fp in board.GetFootprints():
    ref = fp.GetReference()
    for pad in fp.Pads():
        key = (ref, pad.GetNumber())
        if key in PAD_NETS:
            pad.SetNet(net_map[PAD_NETS[key]])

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

# ---------- Ruteo SOLO de senales (GND va por el plano) ----------
print("Ruteando senales en F.Cu (GND por plano de cobre):")

# MOSFET_GATE: R1.2 y R2.1 al gate de Q1
a = pad_pos("R1", "2"); b = pad_pos("Q1", "1")
if a and b:
    ruta([a, (a[0], 32), (b[0], 32), b], "MOSFET_GATE")
    print("  R1.2 -> Q1.1  MOSFET_GATE")

a = pad_pos("R2", "1"); b = pad_pos("Q1", "1")
if a and b:
    ruta([a, (a[0], 34), (b[0], 34), b], "MOSFET_GATE")
    print("  R2.1 -> Q1.1  MOSFET_GATE")

# FAN_NEG: drain de Q1 al anodo de D1
a = pad_pos("Q1", "2"); b = pad_pos("D1", "1")
if a and b:
    ruta([a, (a[0], 18), (b[0], 18), b], "FAN_NEG", 0.8)
    print("  Q1.2 -> D1.1  FAN_NEG")

# LED_R: R3.1 al anodo del LED
a = pad_pos("R3", "1"); b = pad_pos("D2", "1")
if a and b:
    ruta([a, (a[0], 20), (b[0], 20), b], "LED_R")
    print("  R3.1 -> D2.1  LED_R")

# GATE_PWM: R1.1 a R3.2 (senal compartida)
a = pad_pos("R1", "1"); b = pad_pos("R3", "2")
if a and b:
    ruta([a, (a[0], 42), (b[0], 42), b], "GATE_PWM")
    print("  R1.1 -> R3.2  GATE_PWM")

# ---------- PLANO DE COBRE GND ----------
zone = pcbnew.ZONE(board)
zone.SetLayer(pcbnew.F_Cu)
zone.SetNet(net_map["GND"])
zone.SetLocalClearance(mm(0.3))
zone.SetMinThickness(mm(0.25))
zone.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)

outline = zone.Outline()
outline.NewOutline()
margin = 0.5
for (x, y) in [(margin, margin), (W-margin, margin), (W-margin, H-margin), (margin, H-margin)]:
    outline.Append(mm(x), mm(y))
board.Add(zone)
print("\nPlano de cobre GND creado en F.Cu")

# Rellenar el plano
filler = pcbnew.ZONE_FILLER(board)
filler.Fill(board.Zones())
print("Plano rellenado")

board.Save(BOARD)

tracks = list(board.GetTracks())
print(f"\nTracks: {len(tracks)}  (F.Cu: {sum(1 for t in tracks if t.GetLayer()==pcbnew.F_Cu)}, B.Cu: {sum(1 for t in tracks if t.GetLayer()==pcbnew.B_Cu)})")
print(f"Zonas: {len(board.Zones())}")
print(f"Contorno: {W} x {H} mm")
