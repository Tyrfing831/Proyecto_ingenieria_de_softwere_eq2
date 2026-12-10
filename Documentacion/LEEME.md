# Rehabilita Agenda · 502-B · Equipo 2

Proyecto de Ingeniería de software (Universidad Tecnológica de la Mixteca, grupo 502-B).
Aplicación web interna para la agenda, las sesiones y los pagos de un centro de rehabilitación.
El cliente es simulado: Miguel Herrera, interpretado por el docente.

- **Versión 1:** SRS 0.3, sin penalización por cancelación.
- **Versión 2:** SRS 0.4 **aprobado por el cliente el 30 de noviembre de 2026** (SC-01, regla de 4 horas, y decisiones PC-10 a PC-13). Prototipo v2.2.
- **Versión 3 (entrega final):** SRS 1.0 con las decisiones de cierre del cliente (FUE-10) y pruebas de aceptación AC-01 a AC-11 sobre el prototipo v2.2. 8 de diciembre de 2026. **Aceptada parcialmente** (FUE-12): AC-09 y AC-10 parciales. SRS 1.1 y prototipo v3.0 (cuentas con PIN, historial por persona, OBS-01) el 9 de diciembre.

> Material educativo: guía de referencia inexacta, con cliente y datos ficticios (ver LICENSE en la raíz). Actualizado el 9 de diciembre de 2026.

**Para empezar:** el documento vigente es `Documentacion/Informes/Version3/502_B_2_v3.pdf` (documento guía unificado: minuta de cierre con la aceptación, SRS 1.1, prototipo v3.0, pruebas y anexos). El informe v3 se conserva tal como lo revisó el cliente. El contexto de trabajo del equipo (`CONTEXTO_INTERNO.md`) se conserva solo en la copia local. El documento guía histórico es `Documentacion/Informes/Version2/502_B_2_v2.pdf`. Para un resumen breve de cada versión están los informes `Informe_Version1_Rehabilita_Agenda.pdf` e `Informe_Version2_Rehabilita_Agenda.pdf`, que incluyen el SRS completo como anexo.

## Estructura

Las rutas están escritas desde la carpeta principal del proyecto. Este archivo está en `Documentacion/`.

```
Documentacion/
├── LEEME.md                                        Este archivo
└── Informes/
    ├── Version1/
    │   ├── 502_B_2_v1.pdf                          Documento guía original (178 pp.)
    │   ├── SRS_502_B_v1.pdf                        SRS 0.3 (sección 02 del documento guía)
    │   └── Informe_Version1_Rehabilita_Agenda.pdf  Informe ejecutivo + SRS 0.3 completo
    └── Version2/
        ├── 502_B_2_v2.pdf                          Documento guía aprobado: SRS 0.4, aceptación, «Construir y validar», anexos de cambios y pruebas
        ├── SRS_502_B_v2.pdf                        SRS 0.4 aprobado
        ├── Cambios_realizados_v2.pdf               CR-01 a CR-18 con respuestas y aprobación del cliente
        └── Informe_Version2_Rehabilita_Agenda.pdf  Informe rápido enviado al cliente el 29 nov (previo a su aprobación) + SRS 0.4
    └── Version3/
        ├── 502_B_2_v3.pdf                          Documento guía unificado (minuta con la aceptación, SRS 1.1, prototipo v3.0, pruebas, anexos A–D)
        ├── SRS_502_B_v3.pdf                        SRS 1.1 con la aceptación funcional parcial (FUE-12, FUE-13)
        ├── Informe_Version3_Rehabilita_Agenda.pdf  Histórico: informe que revisó el cliente + SRS 1.0
        └── Cambios_realizados_v3.pdf               CR-19 a CR-38

Prototipo/
├── Funcional/                Prototipo que se abre en el navegador (HTML de un solo archivo)
│   ├── Version1/             Rehabilita_Agenda_v1.html · Interfaz_Prototipo_v1.pdf · Guia_de_Interfaz_v1.pdf
│   ├── Version2/             Rehabilita_Agenda_v2.html (v2.2, aceptada) · Interfaz_Prototipo_v2.pdf · Guia_de_Interfaz_v2.pdf
│   └── Version3/             Rehabilita_Agenda_v3.html (v3.0: cuentas con PIN, historial por persona, OBS-01) · Guia_de_Interfaz_v3.pdf
└── Figma/                    Pantallas y guías montadas en Figma
    ├── Version1/             Prototipo_v1_Figma.pdf · acceso directo a la página «Versión 1»
    └── Version2/             Prototipo_v2_Figma.pdf · acceso directo a la página «Versión 2»

Pruebas/PruebasAceptacion/
├── pruebas_aceptacion_v3.py        Casos AC-01 a AC-11 pedidos por el cliente (FUE-10)
├── resultados_aceptacion_v3.json   Esperado y observado por paso
├── respaldo_prueba_rf24.json       Copia usada en el doble de prueba de RF-24
└── capturas/                       Evidencia visual

Pruebas/PruebasPrototipoV3/
├── Pruebas_Prototipo_v3.pdf        Por módulo, vulnerabilidades V-01 a V-07, correcciones (75/75)
├── pruebas_v3.py                   Batería automatizada (regresión, SES, MOD, SEG)
├── resultados/                     resultados_v3.json (final) y ronda1_v3.json
└── capturas/                       Evidencia visual de v3.0

Pruebas/PruebasFasePrototipo/
├── Pruebas_Prototipo_v2.pdf        Fiabilidad, interfaz, correcciones y diagnóstico (48/48, v2.2)
├── pruebas_automatizadas.py        Batería automatizada del prototipo v2.2 (48 casos)
├── resultados_ronda1.json          Primera ronda de la v2
├── resultados_ronda_final.json     Ronda final (v2.2)
└── resultados_prototipo_v1.json    Batería del prototipo v1 (29/30)

Herramientas/                       Scripts que regeneran los PDF (ver Herramientas/LEEME.md)
README.md · LICENSE                 Descripción del repositorio y licencia de uso exclusivamente educativo
```

## Cómo abrir

- **Prototipo funcional:** abre el archivo `.html` con un navegador moderno. Los datos se guardan en el propio navegador; no necesita servidor.
- **Figma:** usa el acceso directo `.url` de cada carpeta. Un solo archivo de Figma tiene una página por versión:
  - v1: https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=3-3
  - v2: https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=1-2

> Si mueves o renombras carpetas, los scripts de `Herramientas/` dependen de estas rutas.
