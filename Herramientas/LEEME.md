# Herramientas · regenerar los documentos

Estos scripts generan los PDF del proyecto: crean el HTML y lo imprimen con Google Chrome.
Las rutas se calculan a partir de esta carpeta, así que funcionan aunque el proyecto se copie a otra ubicación, siempre que se conserve la estructura.

## Requisitos

- Python 3.10 o posterior.
- Google Chrome instalado.
- Paquetes de Python: `pip install playwright pymupdf pillow`

## Scripts

Ejecútalos desde esta carpeta, por ejemplo `python build_full.py`.

| Script | Genera |
|---|---|
| `build_full.py` | `Documentacion/Informes/Version2/502_B_2_v2.pdf`: documento unificado, índice dinámico en dos pasadas y marcadores |
| `build_doc.py` | `Documentacion/Informes/Version2/SRS_502_B_v2.pdf` |
| `build_cambios.py` | `Documentacion/Informes/Version2/Cambios_realizados_v2.pdf` |
| `build_ui.py` | Interfaz y guía de interfaz v1 y v2, en `Prototipo/Funcional/VersionN` |
| `build_qa.py` | `Pruebas/PruebasFasePrototipo/Pruebas_Prototipo_v2.pdf` (lee `qa/`) |
| `build_v3.py` | Versión 3: `SRS_502_B_v3.pdf`, `Informe_Version3_Rehabilita_Agenda.pdf` (con el SRS anexo) y `Cambios_realizados_v3.pdf` en `Documentacion/Informes/Version3`. Lee `Pruebas/PruebasAceptacion/resultados_aceptacion_v3.json` |
| `build_proto_v3.py` | Prototipo v3.0 (`Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html`) a partir de v2.2: cuentas con PIN, historial con persona, OBS-01 |
| `gen_pruebas_v3.py` | Genera `Pruebas/PruebasPrototipoV3/pruebas_v3.py` (75 casos: regresión, sesión, módulos y seguridad) |
| `shots_v3.py` | Capturas del prototipo v3.0 en `Pruebas/PruebasPrototipoV3/capturas` |
| `build_qa_v3.py` | `Pruebas/PruebasPrototipoV3/Pruebas_Prototipo_v3.pdf` (por módulo, vulnerabilidades, correcciones) |
| `build_v3_1.py` | SRS 1.1 y Cambios v3 (CR-19 a CR-38) con la aceptación del cliente; aplica cambios verificados sobre el código de `build_v3.py` sin modificarlo. Sobrescribe el SRS y los cambios que deja `build_v3.py` |
| `build_guia_v3.py` | `Prototipo/Funcional/Version3/Guia_de_Interfaz_v3.pdf` (toma sus capturas en `shots/v3`) |
| `build_502_v3.py` | `Documentacion/Informes/Version3/502_B_2_v3.pdf`: documento unificado con minuta de cierre, prototipo v3.0, pruebas y anexos A–D |
| `build_guion.py`, `build_video.py` | Material personal de la presentación (`Presentacion/`); excluidos del repositorio por `.gitignore` |
| `rec_videos_v3.py`, `build_pitch_v3.py`, `build_guion_v3.py`, `pitch_v3_data.py` | Presentación v3 (material personal, excluidos por `.gitignore`): graban los 5 videos de las tareas (≤ 45 s), generan `Presentacion/Pitch_Rehabilita_Agenda_v3.html` (11 escenas, menú, prototipo en vivo) y `Guion_Pitch_10min.pdf`. Orden: `rec_videos_v3.py` → `build_pitch_v3.py` → `build_guion_v3.py` |
| `build_informes.py` | Informes v1 y v2, `SRS_502_B_v1.pdf` y los PDF y accesos directos de `Prototipo/Figma` |
| `build_validar.py` | Secciones nuevas del 502-B v2: aceptación del cliente (1.11), decisiones en la minuta (5.10), cinco tareas del prototipo (6.0), «Construir y validar» (07) y anexo de pruebas (B). Lo usa `build_full.py` |
| `shots_v22.py` | Capturas de las funciones del prototipo v2.2 (reprogramación tardía, aviso y captura, reversión) |
| `shots.py` | Capturas de pantalla de los prototipos, en `shots/` |
| `qa_tests.py` | Batería de pruebas del prototipo v2; escribe en `qa/` |
| `qa_v1.py` | Batería de pruebas del prototipo v1; escribe en `qa_v1/` |
| `common.py`, `content.py` | Utilidades, estilos y textos compartidos (no se ejecutan solos) |

## Carpetas de recursos

| Carpeta | Contenido |
|---|---|
| `img/` | Diagramas recortados del documento v1, logo, firma, capturas de Slack e imágenes de Figma |
| `shots/` | Capturas de los prototipos |
| `qa/`, `qa_v1/` | Resultados de pruebas e imágenes de diseño adaptable |
| `html/` | HTML intermedio de cada PDF; se genera solo y se puede borrar |

## Orden recomendado

1. Si cambió un prototipo: `shots.py`, `qa_tests.py` y `qa_v1.py`.
2. Después: `build_qa.py` (el 502-B anexa su PDF), `build_full.py`, `build_doc.py`, `build_cambios.py` y `build_ui.py`.
3. Al final, `build_informes.py`, porque toma el SRS de los documentos guía.
4. Versión 3: `python ../Pruebas/PruebasAceptacion/pruebas_aceptacion_v3.py` y después `build_v3.py`.
5. Versión 3 con aceptación: `build_proto_v3.py`, `gen_pruebas_v3.py`, `python ../Pruebas/PruebasPrototipoV3/pruebas_v3.py`, `shots_v3.py`, `build_qa_v3.py`, `build_guia_v3.py`, `build_v3_1.py` y `build_502_v3.py` (siempre `build_v3_1.py` después de `build_v3.py`).

> Las pruebas y las capturas fijan el reloj en una fecha de prueba (30 de noviembre de 2026) para que los resultados se puedan repetir.
