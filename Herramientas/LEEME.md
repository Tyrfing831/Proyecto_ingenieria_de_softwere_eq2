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

> Las pruebas y las capturas fijan el reloj en una fecha de prueba (30 de noviembre de 2026) para que los resultados se puedan repetir.
