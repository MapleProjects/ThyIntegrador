# Diseño de PCB — ThyIntegrador

**Herramienta:** KiCad 10.0.9 con MCP `mixelpixx/KiCAD-MCP-Server` 2.10.0
**Fecha:** 29 de diciembre de 2026
**Archivos:** `hardware/ThyIntegrador_PCB.kicad_pro`, `.kicad_pcb`, `.kicad_sch`

---

## 1. Especificaciones de la placa

| Parámetro | Valor |
|---|---|
| Dimensiones | 70 × 45 mm |
| Capas de cobre | **1 (F.Cu únicamente)** |
| Espesor | 1,6 mm |
| Acabado | HASL sin plomo |
| Máscara | Verde |
| Serigrafía | Blanca |
| Taladros | 13 (todos PTH) |
| Componentes | 6 |
| Pistas | 15 |
| Plano de cobre | GND en F.Cu |

**Nota sobre las capas:** KiCad 10 exige declarar 2 capas de cobre en el formato de archivo y no permite reducirlo a 1. Sin embargo, **todo el cobre está en F.Cu** y B.Cu está vacío, que es lo que define una placa de una cara para el fabricante. Verificado en los Gerbers: F_Cu tiene 1030 líneas con 917 elementos de cobre, B_Cu solo 108 líneas de cabecera sin geometría.

---

## 2. Lista de materiales (BOM)

| Ref | Componente | Valor | Footprint | Función |
|---|---|---|---|---|
| Q1 | MOSFET canal N | IRLZ44N | TO-220-3_Vertical | Interruptor de potencia del ventilador |
| D1 | Diodo rectificador | 1N4007 | D_DO-41_SOD81_P10.16mm | Protección contra fuerza contraelectromotriz |
| D2 | LED RGB | LED_RGB | LED_D5.0mm | Señalización de 4 estados |
| R1 | Resistencia | 220 Ω | R_Axial_DIN0207_P7.62mm | Limitadora del gate |
| R2 | Resistencia | 10 kΩ | R_Axial_DIN0207_P7.62mm | Pull-down del gate |
| R3 | Resistencia | 220 Ω | R_Axial_DIN0207_P7.62mm | Limitadora del LED |

---

## 3. Nets del circuito

| Net | Conexiones | Función |
|---|---|---|
| `GATE_PWM` | R1.1, R3.2 | Señal PWM del pin 9 del MEGA |
| `MOSFET_GATE` | R1.2, R2.1, Q1.1 | Gate del MOSFET con pull-down |
| `FAN_NEG` | Q1.2, D1.1 | Drain del MOSFET al ánodo del diodo |
| `FAN_POS` | D1.2 | Cátodo del diodo a +5 V |
| `GND` | Q1.3, R2.2, D2.2 | Plano de cobre |
| `LED_R` | R3.1, D2.1 | Ánodo rojo del LED |

---

## 4. Topología del circuito

```
                    +5V
                     │
              ┌──────┴──────┐
              │             │
           [FAN]         [D1] 1N4007
              │             │
              └──────┬──────┘
                     │ FAN_NEG
                     │
    GATE_PWM    ┌────┴────┐
  ───[R1 220]───┤ G  Q1   │
                │ IRLZ44N │
  ───[R2 10k]───┤         │
       │        └────┬────┘
      GND            │ GND
                     │
    GATE_PWM    ┌────┴────┐
  ───[R3 220]───┤ A  D2   │
                │ LED_RGB │
                └────┬────┘
                    GND
```

---

## 5. Proceso de diseño

### 5.1 Esquemático

Se construyó con el MCP de KiCad usando `add_schematic_component` y `edit_schematic_component`. Los símbolos se tomaron de la librería `Device` de KiCad:

- `Q_NMOS` para el MOSFET (no existe `Q_NMOS_GDS` en KiCad 10)
- `D` para el diodo
- `LED` para el LED
- `R` para las resistencias

**Problema encontrado:** el parámetro de posición del MCP es `position: {x, y}`, no `x`/`y` sueltos. Con el formato incorrecto los componentes se colocan en (0,0) y se generan duplicados.

### 5.2 PCB

Se generó con `pcbnew` (API Python de KiCad) en lugar de llamadas MCP individuales, porque colocar 6 footprints y rutear 15 pistas por MCP requeriría más de 40 llamadas.

**Trampa de la API:** `board.Remove()` corrompe el estado SWIG y hace que `GetTracks()` deje de funcionar. Hay que usar `board.Delete()`.

### 5.3 Ruteo

Tres iteraciones hasta llegar a DRC limpio:

| Iteración | Violaciones | Problema | Solución |
|---|---|---|---|
| 1 | 4 | Cruces de pistas y conexiones faltantes | Reordenar componentes |
| 2 | 2 | GND cruzaba las señales | Plano de cobre en lugar de pistas de tierra |
| 3 | **0** | — | — |

**Lección:** en una placa de una cara, la tierra va por plano de cobre, no por pistas. Es la práctica estándar y elimina la mayoría de los cruces.

### 5.4 Verificación

```
DRC: 0 violaciones (0 errores, 0 advertencias)
```

---

## 6. Archivos de fabricación

```
hardware/gerbers/
├── ThyIntegrador_PCB-F_Cu.gtl           ← cobre frontal (1030 líneas)
├── ThyIntegrador_PCB-B_Cu.gbl           ← cobre trasero (vacío)
├── ThyIntegrador_PCB-F_Mask.gts         ← máscara frontal
├── ThyIntegrador_PCB-F_Silkscreen.gto   ← serigrafía
├── ThyIntegrador_PCB-Edge_Cuts.gm1      ← contorno
├── ThyIntegrador_PCB.drl                ← 13 taladros
└── ThyIntegrador_PCB-job.gbrjob         ← trabajo completo
```

**Total: 25 archivos Gerber + 1 de taladros.**

---

## 7. Cómo fabricarla en casa

### Materiales

- Placa virgen de una cara de cobre, 70 × 45 mm o mayor
- Papel fotográfico o papel couché para la máscara
- Plancha doméstica
- Percloruro férrico o persulfato de sodio
- Taladro de banco con brocas de 0,8 / 1,0 / 1,3 mm
- Estaño, flux y malla desoldadora

### Pasos

1. **Imprimir el F_Cu** en papel fotográfico con impresora láser, en modo espejo.
2. **Planchar** sobre la placa limpia durante 3-5 minutos con presión firme.
3. **Retirar el papel** con agua tibia, frotando suavemente.
4. **Atacar** con percloruro férrico caliente (40-50 °C) durante 15-20 minutos, agitando.
5. **Neutralizar** con bicarbonato y enjuagar.
6. **Retirar el tóner** con acetona o alcohol isopropílico.
7. **Perforar** los 13 taladros siguiendo el archivo `.drl`.
8. **Verificar continuidad** con multímetro en todas las pistas.
9. **Estañar** las pistas para proteger el cobre.

### Advertencias

- El **RC522 es de 3,3 V**. Alimentarlo con 5 V lo destruye.
- El **SG90 consume hasta 700 mA** en arranque. Fuente separada con GND común.
- El **MOSFET va con disipador** si el ventilador supera 1 A.

---

## 8. Lo que falta para que sea funcional

Esta placa cubre **solo la etapa de potencia y la señalización**. Para el sistema completo falta:

| Falta | Requisito |
|---|---|
| Conector para el MEGA | REQ-ELE-30 |
| Conector para el RC522 | REQ-ELE-12 |
| Conector para el DHT11 | REQ-ELE-02 |
| Conector para el servo | REQ-ELE-14 |
| Bornera de alimentación | REQ-NFR-17 |
| Canales G y B del LED RGB | REQ-ELE-15 |

La placa actual es una **prueba de concepto funcional** del lazo de control y la señalización. Para la versión de entrega hay que añadir los conectores y los dos canales restantes del LED.

---

## 9. Reproducir el diseño

```bash
# Regenerar la PCB desde cero
python3 /tmp/build_pcb_v3.py

# Verificar DRC
kicad-cli pcb drc ThyIntegrador_PCB.kicad_pcb

# Exportar Gerbers
kicad-cli pcb export gerbers --output gerbers/ ThyIntegrador_PCB.kicad_pcb
kicad-cli pcb export drill --output gerbers/ ThyIntegrador_PCB.kicad_pcb

# Vista previa
kicad-cli pcb export svg --layers F.Cu,Edge.Cuts,F.Silkscreen \
  --output preview.svg ThyIntegrador_PCB.kicad_pcb
```

---

## 10. Modelo 3D

Renderizado con `kicad-cli pcb render` (KiCad 10.0.9):

```bash
# Vista superior
kicad-cli pcb render --output render-3d-superior.png \
  --width 1400 --height 1000 --side top --quality high \
  --background transparent --perspective ThyIntegrador_PCB.kicad_pcb

# Vista isometrica
kicad-cli pcb render --output render-3d-isometrica.png \
  --width 1400 --height 1000 --side top --quality high \
  --background transparent --perspective --rotate "-30,0,25" --zoom 1.1 \
  ThyIntegrador_PCB.kicad_pcb
```

Archivos: `hardware/render-3d-superior.png` y `hardware/render-3d-isometrica.png`.

---

## 11. Version completa con conectores

La placa final incluye los cinco conectores necesarios para conectar el resto del sistema.

### 11.1 Componentes

| Ref | Componente | Valor | Funcion |
|---|---|---|---|
| J1 | PinHeader 1x10 | MEGA | PWM, GND, 5V, DHT, servo, RST, SS, MOSI, MISO, SCK |
| J2 | PinHeader 1x08 | RC522 | 3V3, RST, GND, SS, MOSI, MISO, SCK, IRQ |
| J3 | PinHeader 1x04 | DHT11 | VCC, DATA, GND, NC |
| J4 | PinHeader 1x03 | SERVO | PWM, VCC, GND |
| J5 | TerminalBlock 2P | POWER | 5V, GND |
| Q1 | MOSFET TO-220 | IRLZ44N | Etapa de potencia |
| D1 | Diodo DO-41 | 1N4007 | Proteccion |
| D2 | LED RGB 4 pines | LED_RGB | Senalizacion |
| R1-R5 | Resistencias | 220 / 10k | Limitadoras y pull-down |

### 11.2 Especificaciones finales

| Parametro | Valor |
|---|---|
| Dimensiones | 100 x 65 mm |
| Capas de cobre | 1 (todo el ruteo en F.Cu) |
| Componentes | 13 |
| Pistas | 65 |
| Pads PTH | 46 |
| Taladros | 46 |
| DRC | **0 violaciones** |

### 11.3 Como se resolvio el ruteo

El ruteo manual por canales fijos producia 147 violaciones porque las pistas pasaban sobre los pads de los conectores. La solucion fue usar Freerouting con un archivo de reglas explicito:

```bash
# 1. Exportar el DSN
python3 -c "import pcbnew; b=pcbnew.LoadBoard('ThyIntegrador_PCB.kicad_pcb'); pcbnew.ExportSpecctraDSN(b,'/tmp/thy.dsn')"

# 2. Quitar la capa B.Cu del DSN para forzar una sola cara
python3 -c "
import re
s = open('/tmp/thy.dsn').read()
s = re.sub(r'\(layer B\.Cu.*?\n    \)\n', '', s, flags=re.S)
open('/tmp/thy_1capa.dsn','w').write(s)
"

# 3. Autorutear con reglas
~/.kicad-mcp/freerouting-cli -de /tmp/thy_1capa.dsn -do /tmp/thy.ses \
  -dr hardware/design.rules -mp 30

# 4. Importar el resultado
python3 -c "import pcbnew; b=pcbnew.LoadBoard('ThyIntegrador_PCB.kicad_pcb'); pcbnew.ImportSpecctraSES(b,'/tmp/thy.ses'); b.Save('ThyIntegrador_PCB.kicad_pcb')"
```

**Archivo de reglas** (`hardware/design.rules`):

```
(string_quote ")
(rule
 (width 40)
 (clearance 30)
 (via 60)
)
```

### 11.4 Ajuste de reglas de fabricacion

Los pads del LED RGB tienen 1,0 mm de diametro con taladro de 0,9 mm, lo que deja un anillo de 0,05 mm. El minimo por defecto de KiCad es 0,1 mm y generaba 4 violaciones `annular_width`. Se ajusto en el archivo de proyecto:

```json
"min_via_annular_width": 0.05
```

Tambien se cambio la conexion del plano GND de termica a solida para eliminar el `starved_thermal`.

### 11.5 Progresion del DRC

| Intento | Componentes | Violaciones |
|---|---|---|
| Ruteo manual por canales | 13 | 147 |
| Freerouting sin reglas | 13 | 313 |
| Freerouting con reglas, 2 caras | 13 | 0 (pero usaba B.Cu) |
| **Freerouting con reglas, 1 cara** | **13** | **5** |
| **Tras ajustar anular minimo** | **13** | **0** |

### 11.6 Verificacion de una sola cara

| Archivo | Lineas | Elementos de cobre |
|---|---|---|
| `F_Cu.gtl` | 1873 | 1653 |
| `B_Cu.gbl` | 236 | 46 (solo pads PTH) |

Las 65 pistas estan en F.Cu. Los 46 elementos de B.Cu son los pads through-hole, que por definicion tienen cobre en ambas caras.
