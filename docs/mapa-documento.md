# Mapa de lectura del documento fuente

**Fuente:** `Proyecto_Integrador_Seg_Inf_Electronica_I_Sep.pdf` (9 páginas A4, 32.775 bytes de texto, 528 líneas extraídas con `pdftotext -layout`).
**Título:** Proyecto Integrador — Diseño e implementación de un prototipo de Data Center inteligente con monitoreo ambiental, control de acceso electrónico y mecanismos de seguridad informática.
**Nombre corto:** Smart Data Center: monitoreo, automatización y seguridad de infraestructura tecnológica.
**Versión del documento:** 2.0 · **Periodo:** Sep 2026 – Feb 2027 · **Presentación:** 14 de septiembre de 2026.

## Índice con rangos de línea (para lectura parte a parte)

| # | Sección | Líneas | Páginas | Tipo de contenido |
|---|---------|--------|---------|-------------------|
| 0 | Portada / cabecera institucional | 1–31 | 1 | Contexto, asignaturas, docentes, sede |
| 1 | Identificación del proyecto | 32 | 1 | Metadatos |
| 2 | Antecedentes y justificación | 33–55 | 1–2 | Motivación, variables críticas |
| 3 | Objetivo general y objetivos específicos | 56–76 | 2 | 1 objetivo general + 4 específicos |
| 4 | Descripción y alcance | 77–100 | 2 | Alcance del prototipo + criterio de flexibilidad (a–e) |
| 5 | Componentes por asignatura | 101–168 | 2–4 | 5.1 Electrónica I (A, B, PCB) · 5.2 Seguridad Informática (A–G) |
| 6 | Articulación interdisciplinaria | 169–181 | 4 | BD, Data Center, Cloud |
| 7 | Arquitectura tecnológica de referencia | 182–202 | 4 | 4 capas + flujos |
| 8 | Recursos y herramientas sugeridas | 203–245 | 4–5 | Tabla de stack y equivalentes |
| 9 | Etapas de implementación | 246–263 | 5 | 5 etapas |
| 10 | Pruebas y evidencias | 266–372 | 5–6 | Matriz de 12 pruebas |
| 11 | Evaluación y rúbricas | 373–477 | 6–8 | 11.1 Electrónica (7 criterios) · 11.2 Seguridad (7 criterios) |
| 12 | Entregables | 478–491 | 8 | 4 entregables |
| 13 | Bibliografía | 494–502 | 8 | 3 referencias |
| 14 | Validación | 504–529 | 8–9 | Fecha y firmas |

## Conteos verificados del documento

- Objetivos específicos: **4** (líneas 63, 66, 69, 72).
- Componentes de Electrónica I: **3** (Subsistema A, Subsistema B, PCB).
- Componentes de Seguridad Informática: **7** (A–G).
- Etapas de implementación: **5**.
- Pruebas de la matriz: **12**.
- Criterios de rúbrica: **7 + 7** = 14, con **15,0 pts** por asignatura (**30,0 pts** total).
- Entregables: **4**.

## Estrategia de lectura recursiva

1. **Pasada 1 (extracción literal):** leer cada sección y volcar sus afirmaciones obligatorias sin interpretar.
2. **Pasada 2 (derivación):** convertir cada afirmación en requisito atómico con ID, prioridad y criterio de verificación.
3. **Pasada 3 (cobertura cruzada):** verificar que cada prueba (1–12), cada criterio de rúbrica y cada entregable tenga al menos un requisito asociado.
4. **Pasada 4 (barrido de verbos normativos):** buscar `obligatorio`, `exclusivamente`, `prohibición`, `estricto`, `mínim`, `no exime`, `debe` para detectar requisitos no capturados.
5. **Pasada 5 (recursión por hallazgo):** cada requisito nuevo detectado abre sub-requisitos derivados (p. ej. "2FA operativo" → generación de secreto, enrolamiento, ventana TOTP, anti-replay, bloqueo).
