# Rehabilita Agenda · Proyecto de Ingeniería de software (502-B · Equipo 2)

Proyecto académico de la Universidad Tecnológica de la Mixteca, grupo 502-B, Equipo 2.
Es una aplicación web interna para la **agenda, las sesiones y los pagos** de un centro de rehabilitación. El cliente es simulado: Miguel Herrera, interpretado por el docente.

**Fecha de esta versión:** 30 de noviembre de 2026
**Estado:** versión 2 aprobada por el cliente (SC-01 y decisiones PC-10 a PC-13). Quedan verificaciones pendientes en el sistema integrado.

> ⚠️ **Aviso importante.** Este repositorio es material **exclusivamente educativo**. Es una **guía de referencia inexacta**, elaborada en una simulación escolar con un cliente ficticio y datos inventados.
> - No es un sistema terminado ni apto para uso real, clínico o comercial.
> - Los prototipos no tienen seguridad real, servidor ni respaldo.
> - Las reglas, cifras y decisiones corresponden solo a este ejercicio.
>
> Úsalo como apoyo para estudiar, no como un modelo que deba copiarse. Consulta la [licencia](LICENSE).

## Qué contiene

| Carpeta | Contenido |
|---|---|
| `Documentacion/` | Documento guía 502-B (v1 y v2 aprobada, con SRS integrado), SRS, cambios realizados, informes y `LEEME.md` |
| `Prototipo/Funcional/` | Prototipos funcionales en HTML (v1 y v2.2), con PDF de interfaz y guía de uso |
| `Prototipo/Figma/` | Documentos y accesos directos a las pantallas montadas en Figma |
| `Pruebas/PruebasFasePrototipo/` | Informe de pruebas (48/48 en v2.2), batería automatizada y resultados |
| `Herramientas/` | Scripts en Python que regeneran los documentos, capturas y pruebas |

## Cómo verlo

- **Prototipo en línea (v2.2):** [tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2](https://tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/). Se abre en el navegador, sin instalar nada y con datos ficticios.
- **Prototipo local:** abre `Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html` en Chrome o Edge. No requiere instalación. Los datos son ficticios y se guardan en el navegador.
- **Documento principal:** `Documentacion/Informes/Version2/502_B_2_v2.pdf`, con índice navegable.
- **Figma:**
  - [prototipo v2](https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=1-2)
  - [prototipo v1](https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda?node-id=3-3)
- **Regenerar documentos:** consulta `Herramientas/LEEME.md`. Se necesita Python 3.10 o posterior, Google Chrome y `pip install playwright pymupdf pillow`.

## Proceso principal del prototipo (v2.2)

1. Organización de la agenda, incluida la regla de cancelación de 4 horas.
2. Agregar pacientes.
3. Seguimiento de paquetes y pagos.
4. Roles y reglas del personal: administración, recepción y terapeuta.
5. Bitácora de movimientos.

## Historial de versiones

| Versión | Fecha | Resumen |
|---|---|---|
| v1 | 3 nov 2026 | Entrevista, SRS 0.3 y prototipo v1 |
| v2 | 29 nov 2026 | Solicitud SC-01: regla de 4 horas; SRS 0.4 y prototipo v2 / v2.1 |
| v2 aprobada | 30 nov 2026 | Aceptación formal del cliente; prototipo v2.2 (reprogramación tardía); 48/48 pruebas |

## Equipo

Sánchez Aguilar Luis Angel (líder) · López Osorio Haniel · Martínez Cesar Zaid · Álvarez Olivera Irving Damian
Docente: Mario Alberto Moreno Rocha.

## Licencia

Uso exclusivamente educativo y no comercial. Consulta [LICENSE](LICENSE) para las condiciones completas.
