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

## 11. Intento de version de entrega (no completado)

Se intento ampliar la placa a 90 x 60 mm con 13 componentes: conectores para MEGA (J1, 10 pines), RC522 (J2, 8 pines), DHT11 (J3, 4 pines), servo (J4, 3 pines), bornera de alimentacion (J5, 2 pines) y LED RGB de 4 pines con sus tres resistencias limitadoras.

**Resultado: 313 violaciones de DRC.** El ruteo automatico con Freerouting no respeta las reglas de KiCad porque el archivo DSN no transporta las restricciones de clearance del proyecto.

| Intento | Componentes | Violaciones |
|---|---|---|
| Ruteo manual por script | 13 | 322 |
| Freerouting 2.6.0 | 13 | 313 |
| **Version actual** | **6** | **0** |

**Causa raiz:** con 13 componentes y 44 pads, el ruteo ortogonal por canales fijos produce cruces inevitables. Freerouting tampoco lo resuelve porque recibe el DSN sin las reglas de clearance y rutea con sus propios valores por defecto.

**Para completarla hace falta:** rutear a mano en la GUI de KiCad, o pasarle a Freerouting un archivo `.rules` con las restricciones del proyecto. El archivo de trabajo quedo en `/tmp/board_entrega_wip.kicad_pcb`.

**Leccion:** el ruteo automatico sirve para placas simples de 2 capas con plano de tierra en la cara inferior. En una placa de una sola cara con muchos conectores, el ruteo manual es mas rapido que pelear con el autorouter.
