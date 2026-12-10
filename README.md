# Rehabilita Agenda · Proyecto de Ingeniería de software (502-B · Equipo 2)

Proyecto académico de la Universidad Tecnológica de la Mixteca, grupo 502-B, Equipo 2.
Es una aplicación web interna para la **agenda, las sesiones y los pagos** de un centro de rehabilitación. El cliente es simulado: Miguel Herrera, interpretado por el docente.

**Fecha de esta versión:** 10 de diciembre de 2026
**Estado:** versión 3 (entrega final) **aceptada parcialmente** por el cliente el 8 de diciembre de 2026: AC-01 a AC-08 y AC-11 aceptados; AC-09 (cuentas individuales) y AC-10 (restauración en servidor) parcialmente. El prototipo v3.0 agrega cuentas con PIN, historial por persona y el mensaje OBS-01 (75/75 pruebas); las pruebas de aceptación AC-01 a AC-11 repetidas sobre la v3.0 cumplen 34/34 pasos. Para operar faltan las funciones que requieren servidor, incluidos los datos compartidos entre equipos.

> ⚠️ **Aviso importante.** Este repositorio es material **exclusivamente educativo**. Es una **guía de referencia inexacta**, elaborada en una simulación escolar con un cliente ficticio y datos inventados.
> - No es un sistema terminado ni apto para uso real, clínico o comercial.
> - Los prototipos no tienen seguridad real, servidor ni respaldo.
> - Las reglas, cifras y decisiones corresponden solo a este ejercicio.
>
> Úsalo como apoyo para estudiar, no como un modelo que deba copiarse. Consulta la [licencia](LICENSE).

## Qué contiene

| Carpeta | Contenido |
|---|---|
| `Documentacion/` | Documento guía 502-B (v1, v2 y **v3**), SRS 0.3, 0.4, 1.0 y **1.1**, cambios realizados, informes y `LEEME.md` |
| `Prototipo/Funcional/` | Prototipos funcionales en HTML (v1, v2.2 y v3.0), con su guía de interfaz en PDF |
| `Prototipo/Figma/` | Documentos y accesos directos a las pantallas montadas en Figma |
| `Pruebas/PruebasFasePrototipo/` | Informe de pruebas (48/48 en v2.2), batería automatizada y resultados |
| `Pruebas/PruebasAceptacion/` | Pruebas de aceptación de la entrega final (AC-01 a AC-11) sobre la v2.2, revisadas por el cliente (33/34 pasos) |
| `Pruebas/PruebasAceptacionV3_0/` | Las mismas pruebas de aceptación repetidas sobre el prototipo v3.0 que se demuestra (34/34 pasos), con resultados y capturas |
| `Pruebas/PruebasPrototipoV3/` | Pruebas del prototipo v3.0 por módulo y de seguridad (75/75), vulnerabilidades e informe PDF |
| `Presentacion/` | Presentación final de 10 min (`Pitch_Rehabilita_Agenda_v3.html`): 11 escenas, menú, 5 videos de tareas y el prototipo en vivo. La presentación anterior está en `Anterior/` |
| `Herramientas/` | Scripts en Python que regeneran los documentos, capturas y pruebas |

## Cómo verlo

- **Prototipo en línea (v3.0, versión entregada):** [tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/v3/](https://tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/v3/). Usuarios y PIN de demostración en la sección 4.2 del 502-B.
- **Prototipo en línea (v2.2 aceptada):** [tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2](https://tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/). Se abre en el navegador, sin instalar nada y con datos ficticios.
- **Versión entregada:** etiqueta `v3.0-entrega` (demostración y pruebas de aceptación sobre el prototipo v3.0).
- **Prototipo local:** `Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html` (v3.0, con inicio de sesión; usuarios y PIN de demostración en la sección 4.2 del 502-B v3) o `Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html` (v2.2 aceptada). Se abren en Chrome o Edge sin instalación; los datos son ficticios y se guardan en el navegador.
- **Documento principal (v3):** `Final/502_B_2.pdf` (entrega final; copia de `Documentacion/Informes/Version3/502_B_2_v3.pdf`): minuta de cierre con la aceptación del cliente, SRS 1.1, prototipo v3.0, pruebas y anexos, con índice navegable.
- **Históricos:** `Documentacion/Informes/Version3/Informe_Version3_Rehabilita_Agenda.pdf` (lo que revisó el cliente) y `Documentacion/Informes/Version2/502_B_2_v2.pdf`.
- **Figma:**
  - [prototipo navegable v3.0](https://www.figma.com/proto/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda-%C2%B7-Prototipo-v2?node-id=21-3&starting-point-node-id=21%3A3) (empieza en el índice; cada botón y la barra lateral llevan a su sección)
  - [prototipo v2](https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=1-2)
  - [prototipo v1](https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=3-3)
- **Regenerar documentos:** consulta `Herramientas/LEEME.md`. Se necesita Python 3.10 o posterior, Google Chrome y `pip install playwright pymupdf pillow`.

## Proceso principal del prototipo (v3.0)

1. Inicio de sesión: cada persona con su propia cuenta y PIN.
2. Registro y consulta de pacientes.
3. Agenda y reserva de citas.
4. Paquetes de sesiones y pagos.
5. Regla de cancelación de 4 horas, con historial por persona.

## Historial de versiones

| Versión | Fecha | Resumen |
|---|---|---|
| v1 | 3 nov 2026 | Entrevista, SRS 0.3 y prototipo v1 |
| v2 | 29 nov 2026 | Solicitud SC-01: regla de 4 horas; SRS 0.4 y prototipo v2 / v2.1 |
| v2 aprobada | 30 nov 2026 | Aceptación formal del cliente; prototipo v2.2 (reprogramación tardía); 48/48 pruebas |
| v3 · entrega final | 8 dic 2026 | Decisiones de cierre (FUE-09/FUE-10); SRS 1.0 con la plantilla mejorada; pruebas de aceptación AC-01 a AC-11 (33/34 pasos) |
| v3 · aceptación parcial | 9 dic 2026 | Aceptación del cliente (FUE-12/FUE-13); SRS 1.1; prototipo v3.0 con cuentas y OBS-01; 75/75 pruebas; 502-B v3 unificado |
| v3 · cierre | 10 dic 2026 | Aceptación AC-01 a AC-11 repetida sobre la v3.0 (34/34 pasos); Figma v3 navegable; declaración de uso de IA; presentación final de 10 min |

## Equipo

Sánchez Aguilar Luis Angel (líder) · López Osorio Haniel (gestor) · Martínez Cesar Zaid · Álvarez Olivera Irving Damian
Docente: Mario Alberto Moreno Rocha.

## Licencia

Uso exclusivamente educativo y no comercial. Consulta [LICENSE](LICENSE) para las condiciones completas.
