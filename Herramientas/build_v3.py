"""Versión 3 (entrega final): SRS 1.0, informe final con pruebas de aceptación y pendientes, y cambios CR-19 a CR-32.

Uso: python build_v3.py   (ejecuta antes Pruebas/PruebasAceptacion/pruebas_aceptacion_v3.py)
Escribe en Documentacion/Informes/Version3. No modifica los scripts ni los PDF de la versión 2.
"""
import json
from common import *

OUT = ROOT / "Documentacion/Informes/Version3"
ACC = ROOT / "Pruebas/PruebasAceptacion"
RES = json.loads((ACC / "resultados_aceptacion_v3.json").read_text(encoding="utf-8"))
FECHA = "8 de diciembre de 2026"; FISO = "2026-12-08"
VER = "SRS 1.0"
TEAM = [["Sánchez Aguilar Luis Angel", "Líder y desarrollador"], ["López Osorio Haniel", "Administrador y desarrollador"],
        ["Martínez Cesar Zaid", "Desarrollador"], ["Álvarez Olivera Irving Damian", "Desarrollador"]]
OK = '<span class="tag tn">CUMPLE</span>'; KO = '<span class="tag tp" style="background:#a33636">NO CUMPLE</span>'
PAR = '<span class="tag tm">PARCIAL</span>'; PEND = tag(P)

EXTRA = """
.big{font-size:22pt;font-weight:700;color:#0e4c9a;line-height:1}.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:6px 0 10px}
.kpi div{background:#eef3fb;border-top:3px solid #0e4c9a;padding:6px 8px}.kpi small{display:block;color:#5b6270;font-size:7.8pt}
.step td{font-size:8pt}.mono{font-family:Consolas,monospace;font-size:7.6pt;color:#33415a}
.quote{border-left:4px solid #5b6270;background:#f6f7f9;padding:6px 10px;margin:4px 0 8px;break-inside:auto}.quote p{margin:0 0 4px}
.chk{font-size:8.4pt}
"""

def cover(title, sub, items, pill):
    return f"""<div class="cover"><div><div style="display:flex;gap:14px;align-items:center"><img src="{uri(IMG/'p1_0.png')}" style="width:24mm;background:#fff;border-radius:4px;padding:2px">
<div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca<br>Ingeniería en Computación · Ingeniería de software<br><b style="color:#4d8de6">GRUPO 502-B · EQUIPO 2</b></div></div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">{title}</div><div class="vpill">{pill}</div><p style="color:#b9c4d6;margin-top:5mm">{sub}</p></div>
<div class="box"><b>INTEGRANTES</b><p style="margin:3px 0 6px;color:#dfe6f2">{' · '.join(t[0] for t in TEAM)}</p>
<b>DOCENTE</b><p style="margin:3px 0 6px;color:#dfe6f2">Mario Alberto Moreno Rocha</p><b>CLIENTE (SIMULADO)</b><p style="margin:3px 0 6px;color:#dfe6f2">Miguel Herrera, administrador del centro (personaje interpretado por el docente)</p>
<b>INCLUYE</b><p style="margin:3px 0 0;color:#dfe6f2">{items}</p></div></div>"""

import re as _re
def human(t):
    t = str(t).replace("True", "sí").replace("False", "no").replace("[]", "ninguno")
    t = _re.sub(r"\['([^\]]*)'\]", lambda m: m.group(1).replace("', '", ", "), t)
    return t.replace("'", "")

def secband(n, t, p=""):
    return f'<div class="sec"><div class="secband"><b>{n}</b><span>{t}</span><p>{p}</p></div>'

# ------------------------------------------------------------------ fuentes FUE-09 / FUE-10
Q_LEADER = [
 "Hola, Miguel. Estamos preparando la entrega final de Rehabilita Agenda. En esta última revisión queremos cerrar las decisiones que quedaron abiertas para incorporarlas a la minuta y al SRS.",
 "1. Alcance y aceptación final. ¿Confirmas que, para la entrega final, el criterio de aceptación sea demostrar el flujo acordado, desde el inicio de sesión por rol hasta el registro del paciente, la cita y su atención o cancelación, mostrando el efecto en el paquete, el saldo y el historial? Si hay algún caso indispensable que debamos incluir, indícanos cuál.",
 "2. Equipos. ¿Confirmas que podemos considerar las dos computadoras de recepción y administración y la tableta compartida de terapeutas? Si hay alguna restricción de equipo, indícanos cuál.",
 "3. Agenda y expediente. Proponemos impedir que un mismo paciente tenga dos citas que se traslapen, incluso con distintos terapeutas o espacios, y dejar el expediente clínico fuera de esta versión. ¿Confirmas ambos puntos?",
 "4. Sobrepagos y devoluciones. Proponemos bloquear los abonos que superen el saldo de la compra. ¿Confirmas ese manejo? Cuando haya una devolución, ¿prefieres gestionarla fuera del sistema o registrarla? Si se registra, ¿quién debe autorizarla?",
 "5. Condiciones comerciales. ¿Confirmas que el anticipo y los pagos por etapas quedan fuera del alcance de esta entrega?",
 "Puedes responder «Confirmo los puntos 1, 2…» para los que apruebes y añadir las precisiones donde haga falta. En la entrega final también documentaremos los resultados de las pruebas integradas y de restauración que solicitaste, según lo que se haya podido verificar. ¡Gracias por acompañarnos en el proyecto!"]
A_CLIENT = [
 "¡Hola, equipo! Confirmo los cinco puntos. Para que quede claro en la minuta y el SRS, esta respuesta aprueba el alcance y las reglas de la entrega final. Daré la aceptación funcional por escrito cuando revise los resultados de la versión que entreguen.",
 "Qué revisaré para aceptar la entrega. Quiero seguir un caso en la aplicación, desde el inicio de sesión con los perfiles correspondientes hasta el registro del paciente, la cita y su atención o cancelación. En cada caso debe quedar claro qué cambió en el paquete, el saldo y el historial. Incluyan como casos indispensables una cancelación exactamente cuatro horas antes que conserva la sesión, una cancelación con menos de cuatro horas que descuenta una sola sesión, la reprogramación tardía y la reversión autorizada por Administración. Incluyan también la prueba de RF-24. La meta es recuperar el servicio en hasta cuatro horas hábiles y conservar todas las operaciones confirmadas. En el caso de prueba, comprueben que se recuperaron la cita, el descuento y el saldo.",
 "Equipos. Confirmo las dos computadoras de recepción y administración y la tableta compartida por los terapeutas. Cada persona usa su propia cuenta, también en la tableta.",
 "Agenda y expediente. Impidan que un mismo paciente tenga citas traslapadas, aunque sean con terapeutas o espacios distintos. El expediente clínico queda fuera de esta versión.",
 "Sobrepagos y devoluciones. Bloqueen los abonos que superen el saldo pendiente. Administración autoriza las devoluciones de dinero, que se gestionan fuera del sistema. La reversión de un descuento de sesión sí se registra en el sistema, con motivo e historial.",
 "Condiciones comerciales. El anticipo y los pagos por etapas quedan fuera de esta entrega. Se mantiene el registro de abonos y del saldo pendiente.",
 "Para la revisión final, compártanme por este hilo la versión probada, el resultado esperado y el observado de cada caso. Si alguna prueba falta o falla, indicaré el punto que queda pendiente y cuáles puedo dar por aceptados. Mi decisión se limita al funcionamiento acordado para el centro. La evaluación académica corresponde a su profesor.",
 "¡Gracias!<br>Miguel Herrera"]

DECISIONES = [
 ["DC-01", "1 · Alcance y aceptación", "Aceptación por un caso completo: perfil → paciente → cita → atención o cancelación, con efecto visible en paquete, saldo e historial. Casos indispensables: exactamente 4 h, menos de 4 h, reprogramación tardía, reversión por Administración y RF-24.", "Anexo A (criterio de la entrega) · CA-16, CA-17, CA-22, CA-23, CA-24 · PEN-01 cerrado", tag(C)],
 ["DC-02", "2 · Equipos", "Dos computadoras (recepción y administración) y una tableta compartida por terapeutas. Cada persona usa su propia cuenta, también en la tableta.", "2.1 · 2.3 · RF-01 · PER-01 · PC-07 cerrado", tag(C)],
 ["DC-03", "3 · Agenda", "Un paciente no puede tener citas traslapadas, aunque sean con otro terapeuta o espacio.", "RN-18 · RF-06 · CA-26 · CP-27 · SUP-01 y PEN-08 cerrados", tag(C)],
 ["DC-04", "3 · Expediente", "El expediente clínico queda fuera de esta versión.", "1.2 · RES-12 · SUP-02 y PC-08 cerrados", tag(C)],
 ["DC-05", "4 · Sobrepagos", "Se bloquean los abonos que superen el saldo pendiente de la compra.", "RN-28 · RF-17 · ERR-06 · CA-10", tag(C)],
 ["DC-06", "4 · Devoluciones", "Las devoluciones de dinero las autoriza Administración y se gestionan fuera del sistema. La reversión de un descuento de sesión sí se registra, con motivo e historial.", "RN-28 · RES-11 · RN-25 · RF-20 · PC-09 cerrado", tag(C)],
 ["DC-07", "5 · Condiciones comerciales", "Anticipo y pagos por etapas fuera de esta entrega; se mantienen abonos y saldo pendiente.", "1.2 · RES-10 · PEN-06 cerrado", tag(C)],
 ["DC-08", "Revisión final", "Compartir por el hilo la versión probada y el resultado esperado y observado de cada caso. El cliente indicará qué acepta y qué queda pendiente.", "Informe v3 · sección 8 · PC-02 cerrado", tag(C)],
]

# ------------------------------------------------------------------ pendientes y limitaciones
PENDS = [
 # id, descripción, requisito/proceso, impacto para el cliente, responsable, fecha, estado
 ["PEN-10", "El prototipo no tiene inicio de sesión con cuenta individual: el perfil se elige en una lista con tres usuarios de demostración, sin contraseña.",
  "RF-01, PER-01 a PER-21, CAL-03 · proceso: identificar a quien opera, también en la tableta (FUE-10)",
  "No se puede saber qué terapeuta confirmó una atención en la tableta compartida, y cualquier persona podría elegir el perfil de Administración y revertir descuentos. El historial firma con nombres de demostración. No apto para operar con pacientes reales.",
  "Sánchez Aguilar Luis Angel", "2027-02-26 (propuesta) · Al construir el servidor (siguiente incremento)", "Abierto"],
 ["PEN-11", "Los casos VER-01 (4 h exactas), VER-02 (reprogramación tardía) y VER-03 (reversión) se verificaron en el prototipo, pero no existe todavía el sistema integrado con servidor.",
  "RF-07, RF-08, RF-20, RN-20, RN-25, RN-26 · proceso: cancelar, reprogramar y revertir",
  "Las reglas ya se pueden revisar en la aplicación (AC-03 a AC-06 cumplen), pero la aceptación funcional definitiva sobre el sistema en operación depende de repetir estas pruebas en el servidor.",
  "Martínez Cesar Zaid", "2027-03-12 (propuesta) · Al terminar la entrega 5 del plan", "Abierto"],
 ["PEN-12", "RF-24 se probó con un doble de prueba (copia y restauración del almacenamiento del navegador). No hay servidor, registro continuo ni copia nocturna para medir el RTO real.",
  "RF-24, CAL-05, CA-23, CP-26, VER-04 · proceso: respaldo y recuperación",
  "Se comprobó que una copia completa recupera cita, descuento y saldo (AC-10), pero hoy no se puede garantizar recuperar el servicio en 4 horas hábiles sin perder operaciones. En el prototipo, si se borran los datos del navegador sin una copia, se pierden.",
  "López Osorio Haniel", "2027-03-19 (propuesta) · Periodo de pruebas del servidor", "Abierto"],
 ["PEN-13", "Los datos del prototipo viven en un solo navegador: las dos computadoras y la tableta no comparten información ni se puede probar la concurrencia de tres usuarios.",
  "RES-04, REN-03, INT-07, DEP-01 · proceso: trabajo simultáneo de recepción, administración y terapeutas",
  "Si se usara el prototipo en dos equipos, cada uno tendría su propia agenda y podrían reservarse dos citas en el mismo horario. La protección contra empalmes solo funciona dentro de un mismo navegador.",
  "Álvarez Olivera Irving Damian", "2027-02-26 (propuesta) · Al construir el servidor", "Abierto"],
 ["PEN-03", "Propuesta técnica pendiente: servidor, almacenamiento compartido, cuentas, reintentos con clave única por operación.",
  "DEP-01, INT-07, RF-23, ERR-08 · proceso: confirmar operaciones tras un corte de internet",
  "Sin servidor no se puede demostrar que un abono o una cancelación no se dupliquen al reintentar después de un corte (el prototipo solo lo evita en el mismo navegador, PF-20).",
  "Sánchez Aguilar Luis Angel", "2027-01-29 (propuesta) · Inicio del siguiente incremento", "Abierto"],
 ["PEN-02", "Faltan dos decisiones del cliente: matriz completa de permisos y cuentas de personal que deja el centro (PC-04), y tiempo de conservación de datos (PC-05).",
  "PER-01 a PER-21, DAT-01 a DAT-11 · proceso: altas y bajas de personal; conservación de expedientes administrativos",
  "La matriz de permisos aplicada es propuesta del equipo; si el cliente necesita otra (por ejemplo, que recepción corrija pagos), habría que ajustarla. Sin plazo de conservación no se puede definir cuándo archivar datos.",
  "Sánchez Aguilar Luis Angel", "2026-12-15 (propuesta) · Próxima revisión con el cliente", "Abierto (pregunta al cliente)"],
 ["PEN-14", "No se ha hecho la prueba de usabilidad con usuarios (registrar una cita en 2 minutos o menos).",
  "CAL-04 · proceso: registro de citas en recepción",
  "Las pantallas pasan las revisiones automáticas de accesibilidad (PI-04 a PI-15), pero no se ha medido si el personal del centro registra una cita en el tiempo acordado.",
  "Martínez Cesar Zaid", "2027-03-26 (propuesta) · Antes de la puesta en marcha", "Abierto"],
 ["PEN-15", "El rendimiento se midió de forma referencial en un navegador (PF-25, PF-26), no en el entorno acordado con tres usuarios.",
  "REN-01, REN-02 · proceso: consulta de la agenda y registro de operaciones",
  "Los tiempos observados en el prototipo son bajos, pero no prueban los 2 s (agenda) y 3 s (escrituras) con el servidor y la red del centro.",
  "Álvarez Olivera Irving Damian", "2027-03-19 (propuesta) · Periodo de pruebas del servidor", "Abierto"],
]
LIMS = [
 ["LIM-01", "Las devoluciones de dinero no se registran en el sistema (FUE-10).", "RF-17, RN-28, RES-11 · proceso: devolución al paciente",
  "Administración debe llevar su propio registro de devoluciones; el saldo de la compra no refleja dinero devuelto. Decisión aceptada por el cliente.", "Aceptada"],
 ["LIM-02", "No hay anticipo ni pagos por etapas (FUE-10).", "RF-15, RF-17, RES-10 · proceso: venta de paquetes",
  "Solo se registran abonos libres contra el saldo pendiente; un plan de pagos se controla fuera del sistema. Decisión aceptada por el cliente.", "Aceptada"],
 ["LIM-03", "El expediente clínico queda fuera (FUE-10).", "DAT-01, RES-12 · proceso: atención clínica",
  "Las notas clínicas se siguen llevando aparte; el sistema solo maneja datos administrativos del paciente.", "Aceptada"],
 ["LIM-04", "Prototipo en un solo archivo HTML, sin servidor ni seguridad real; datos ficticios.", "RES-01, CAL-03, DEC-01 · todos los procesos",
  "Sirve para revisar y aceptar el funcionamiento acordado, no para operar el centro.", "Conocida"],
]

CA_COV = {  # criterio -> (evidencia, tipo) ; tipo: P = prueba ejecutada, I = inspección, X = parcial
 "CA-01": ("PF-13", "P"), "CA-02": ("Inspección: el selector solo ofrece bloques de hora completa (9:50 no es elegible)", "I"),
 "CA-03": ("PF-14", "P"), "CA-04": ("AC-01 (llega 16:05 a la cita de 16:00 y se confirma un consumo)", "P"), "CA-05": ("PF-18, AC-01", "P"),
 "CA-06": ("PF-02, PF-06, AC-03, AC-07", "P"), "CA-07": ("AC-11", "P"), "CA-08": ("AC-11", "P"), "CA-09": ("PF-17, AC-01", "P"),
 "CA-10": ("PF-16, AC-01 ($900 y $800.01)", "P"), "CA-11": ("AC-11 (pago), PF-10 (consumo)", "P"), "CA-12": ("PF-19", "P"), "CA-13": ("AC-01 a AC-07 (historial por paso)", "P"),
 "CA-14": ("PF-22, PF-23: almacenamiento dañado o bloqueado; sin corte de red real", "X"), "CA-15": ("PF-02", "P"), "CA-16": ("PF-03, AC-03", "P"),
 "CA-17": ("PF-04, AC-04", "P"), "CA-18": ("PF-07, AC-07", "P"), "CA-19": ("PF-06, AC-07", "P"), "CA-20": ("PF-05, AC-04", "P"),
 "CA-21": ("AC-02, AC-04: misma invariante (utilizadas +1, comprometidas −1, libres igual) con otros datos de partida", "X"),
 "CA-22": ("PF-10, PF-33, AC-06", "P"), "CA-23": ("AC-10: doble de prueba en el navegador; sin servidor", "X"), "CA-24": ("PF-28, PF-29, AC-05", "P"),
 "CA-25": ("PF-32", "P"), "CA-26": ("AC-08", "P")}
N_P = sum(1 for v in CA_COV.values() if v[1] == "P"); N_I = sum(1 for v in CA_COV.values() if v[1] == "I"); N_X = [k for k, v in CA_COV.items() if v[1] == "X"]
LAST_AC = RES["casos"][-1]["id"]
RANGE_AC = f"AC-01 a {LAST_AC}"

# ------------------------------------------------------------------ SRS 1.0
def srs_body():
    b = cover("Especificación de requisitos de software · SRS 1.0 (entrega final)",
              "Plantilla SRS IEEE 830 adaptada para implementación con LLM (FUE-11). Incorpora las decisiones de cierre del cliente (FUE-10) sobre la línea base aprobada en la versión 2.",
              "SRS 1.0 completo · verificación contra la plantilla · trazabilidad · pendientes · anexo de implementación.", f"VERSIÓN 3 · SRS 1.0 · {FECHA}")
    # --- datos generales
    b += '<div class="sec"><h1>Datos generales, historial y aprobación</h1>' + kv([
        ["Proyecto", "Rehabilita Agenda: aplicación web interna para la agenda, los paquetes de sesiones y los pagos de un centro de rehabilitación (ficticio)."],
        ["Equipo e integrantes", "Grupo 502-B, equipo 2: " + "; ".join(f"{t[0]} ({t[1].lower()})" for t in TEAM) + "."],
        ["Cliente o representante", "Miguel Herrera, administrador del centro. <b>Personaje simulado</b>, interpretado por el docente en Slack."],
        ["Docente", "Mario Alberto Moreno Rocha."],
        ["Versión del SRS y fecha", f"<b>1.0 · {FISO}</b>"],
        ["Estado del documento", "<b>Aprobado</b> como línea base de la entrega final (FUE-10: «esta respuesta aprueba el alcance y las reglas»). La <b>aceptación funcional del software</b> queda pendiente de la revisión del cliente sobre los resultados (informe v3)."],
        ["Versión del producto cubierta", "Entrega final: prototipo funcional v2.2 (sin cambios de código en la v3) y requisitos del primer incremento del sistema."]])
    b += '<h2>Historial de cambios</h2>' + table(["Versión", "Fecha y responsable", "Cambios y secciones afectadas"], [
        ["0.1", "2026-10-31 · Equipo 2", "Primera versión a partir del planteamiento (FUE-01)."],
        ["0.2", "2026-11-03 · Equipo 2", "Reglas de la entrevista P01–P20 en la minuta."],
        ["0.3", "2026-11-03 · Equipo 2", "SRS completo con la plantilla del docente."],
        ["0.4", "2026-11-29 · Equipo 2", "SC-01: regla de 4 horas, RF-25 a RF-27, CA/CP-15 a 22 (CR-01 a CR-18)."],
        ["0.4 aprobada", "2026-11-30 · Cliente", "FUE-08: SC-01, PC-10 a PC-13, RPO/RTO de RF-24; RN-26, RN-27, CA-23 a CA-25, CP-23 a CP-26."],
        {"cls": "new", "cells": ["1.0", f"{FISO} · Equipo 2 (líder: Sánchez Aguilar Luis Angel)", "FUE-09/FUE-10: criterio de aceptación final, equipos y cuentas, RN-18 confirmada, RN-28 (sobrepagos y devoluciones), RES-10 a RES-12, CA-26, CP-27. Alineación con la plantilla mejorada (FUE-11): fichas, decisiones de acceso, transiciones no enumeradas, trazabilidad en dos vistas, pendientes con responsable y fecha, anexo E. Detalle: «Cambios realizados v3» (CR-19 a CR-32)."]}], ["12%", "26%", "62%"])
    b += '<h2>Aprobación de la línea base</h2>' + table(["Responsable", "Papel", "Versión y fecha", "Resultado o evidencia"], [
        ["Miguel Herrera", "Cliente (simulado)", "Alcance y reglas de la entrega final · FUE-10", tag(C) + " Aprobado: «Confirmo los cinco puntos». Aceptación funcional: pendiente de su revisión de resultados (sección 8 del informe v3)."],
        ["Equipo 2", "Equipo", f"1.0 · {FISO}", "Compromisos: implementar solo IDs aprobados; repetir pruebas en el sistema integrado; pendientes PEN-02, PEN-03 y PEN-10 a PEN-15 (Anexo D)."]], ["18%", "15%", "25%", "42%"])
    b += note("Aprobar el SRS no equivale a aceptar el software terminado. La referencia histórica IEEE Std 830-1998 fue sustituida por ISO/IEC/IEEE 29148:2011; esta adaptación es académica.")
    b += '<h2>Verificación del SRS contra la plantilla (FUE-11)</h2><p>Revisión sección por sección de la plantilla «Especificación de requisitos de software · guía de implementación mediante LLM». <b>Cumple</b>: contenido completo; <b>Ajustado</b>: completado en la v3; <b>No aplica</b>: justificado y validado.</p>'
    b += table(["Sección de la plantilla", "Dónde está en este SRS", "Resultado de la revisión"], [
        ["Portada, historial y aprobación de la línea base", "Inicio", "Cumple. Se distingue aprobación de la línea base y aceptación del software."],
        ["1.1–1.5 Propósito, alcance, definiciones, referencias, precedencia", "Sección 1", "Ajustado: alcance con exclusiones de FUE-10; FUE-09 a FUE-11; precedencia actualizada."],
        ["2.1 Perspectiva y entorno (7 aspectos)", "2.1", "Ajustado: se completan memoria, operación y adaptación a la sede."],
        ["2.2 Funciones y criterio de organización", "2.2", "Ajustado: se declara la organización por capacidad."],
        ["2.3–2.6 Usuarios, restricciones, suposiciones, versiones", "2.3–2.6", "Ajustado: cuentas en la tableta; RES-10 a RES-12; SUP-01/02 confirmados; pendientes bloqueantes."],
        ["3.1 Interfaces (fichas y estados de pantalla)", "3.1", "Ajustado: estados vacío, error y sin permiso; contrato INT-07 como propuesta (DEC-03)."],
        ["3.2 Requisitos funcionales (fichas)", "3.2", "Ajustado: fichas completas para RF-06, RF-08, RF-17 y RF-20 con concurrencia y repetición."],
        ["3.3 Rendimiento y capacidad", "3.3", "Cumple con supuestos; medición en entorno acordado pendiente (PEN-15)."],
        ["3.4 Datos y conservación", "3.4", "Ajustado: reglas de representación y obligaciones DAT; plazo de conservación pendiente (PEN-02)."],
        ["3.5 Restricciones de diseño · 3.6 Calidad (RTO/RPO)", "3.5 · 3.6", "Cumple: RTO ≤ 4 h hábiles y RPO sin pérdida aprobados; verificación en servidor pendiente (PEN-12)."],
        ["3.7.1 Permisos y decisiones de acceso", "3.7.1", "Ajustado: regla por defecto, roles múltiples, inactivos, sesiones, acceso directo y auditoría."],
        ["3.7.2 Estados, transiciones y reglas", "3.7.2", "Ajustado: transiciones no enumeradas, concurrencia, repetición y cambios automáticos; RN-28."],
        ["3.7.3 Errores y operaciones con efectos externos", "3.7.3", "Ajustado: ficha de ERR-08 y regla de consistencia (sin efectos externos en esta entrega)."],
        ["Anexo A · Aceptación y pruebas", "Anexo A", "Ajustado: criterio de la entrega de FUE-10 y resultados ejecutados " + RANGE_AC + "."],
        ["Anexo B · Ejemplo integrado", "—", "No aplica: es un ejemplo didáctico; se retira según la guía de la plantilla. Validó: equipo 2."],
        ["Anexo C · Trazabilidad (dos vistas y cobertura)", "Anexo C", "Ajustado: vista de origen y vista de implementación y evidencia; cobertura de especificación y de ejecución."],
        ["Anexo D · Pendientes, acuerdos y cambios", "Anexo D", "Ajustado: cada PEN con requisito, impacto, responsable y fecha; acuerdos de FUE-10."],
        ["Anexo E · Implementación con LLM", "Anexo E", "Ajustado: DEC-01 a DEC-05, incremento autorizado, registro de uso de IA (E6) y condición de cierre (E7)."],
        ["Anexo F · Mapa IEEE 830 · Anexo G · Revisión final", "Anexos F y G", "Cumple: mapa de cobertura y lista de revisión con resultado."],
    ], ["32%", "18%", "50%"]) + '</div>'

    # --- 1 Introducción
    b += secband("1", "Introducción", "Propósito, alcance, definiciones, referencias y precedencia.")
    b += '<h3>1.1 Propósito</h3>' + kv([["Propósito del documento", "Registrar el acuerdo final sobre qué hará Rehabilita Agenda, qué datos usará y cómo se comprobará su comportamiento en la entrega final."],
        ["Audiencias y uso", "Cliente: validar reglas y aceptar el funcionamiento. Docente: evaluar. Equipo: implementar y probar. Usuarios: conocer su perfil. LLM de apoyo: generar y revisar código solo con los IDs aprobados (Anexo E)."]])
    b += '<h3>1.2 Alcance del producto</h3>' + table(["Aspecto", "Descripción"], [
        ["Nombre y problema", "Rehabilita Agenda. Horarios encimados, cancelaciones sin actualizar, diferencias en sesiones disponibles, referencias de abonos perdidas (P01) y espacios perdidos por cancelaciones tardías (SC-01). Afecta a recepción, terapeutas, administración y pacientes."],
        ["Objetivo y beneficio", "Información única y consistente de pacientes, agenda, sesiones y pagos. Se reconoce porque ninguna cita se empalma, cada sesión utilizada tiene un tipo y cada abono pertenece a una compra."],
        ["Incluido en esta entrega", "Pacientes; agenda con terapeuta y espacio; asistencia, cancelación con regla de 4 horas, reprogramación (incluida la tardía) e inasistencia; paquetes y sesiones; abonos y saldo pendiente; horarios y bloqueos; permisos por perfil; historial; reversión de descuentos; consultas diarias."],
        {"cls": "chg", "cells": ["Excluido", "Cobros reales, cuentas de pacientes, mensajes automáticos, impresión y exportación, equipos, descuentos comerciales, transferencias, caducidad, modo sin conexión. <b>Nuevo (FUE-10):</b> expediente clínico, anticipo, pagos por etapas y registro de devoluciones de dinero."]},
        ["Pospuesto", "Vigencia de paquetes, otros servicios o duraciones, reportes y exportación (ver 2.6)."],
        ["Relación con el sistema mayor", "Independiente: sin pasarela de pago, sin mensajería y sin sistema clínico."]], ["22%", "78%"])
    b += '<h3>1.3 Definiciones y abreviaturas</h3>' + table(["Término", "Significado acordado"], [
        ["SRS", "Especificación de requisitos de software."], ["LLM", "Modelo de lenguaje usado como apoyo para producir o revisar código y documentos."],
        ["Bloque", "Una hora: 50 min de atención + 10 de preparación."], ["Cita", "Reserva de un bloque con terapeuta y espacio; compromete una sesión."],
        ["Compra", "Sesión individual o paquete adquirido con su precio original."], ["Sesión comprometida / utilizada / libre", "Reservada en una cita pendiente / consumida / disponible. Libres = adquiridas − utilizadas − comprometidas."],
        ["Anticipación", "Minutos entre la hora en que avisó el paciente y el inicio de la cita."], ["Cancelación a tiempo / tardía", "Del paciente con 240 min o más / con 239 min o menos."],
        ["Descuento de sesión", "Sesión utilizada sin atención, por cancelación tardía o inasistencia en un paquete. No es un descuento comercial."],
        ["Reversión", "Anulación de un descuento por Administración, con motivo; el registro original se conserva."],
        {"cls": "new", "cells": ["Citas traslapadas", "Dos citas del mismo paciente que comparten bloque, aunque sean con terapeutas o espacios distintos (prohibidas, RN-18)."]},
        {"cls": "new", "cells": ["Saldo pendiente · sobrepago · devolución", "Precio − pagos válidos · abono mayor al saldo pendiente (se bloquea) · reintegro de dinero al paciente (fuera del sistema)."]},
        ["Línea base", "Versión del SRS acordada para implementar y evaluar."]], ["26%", "74%"])
    b += '<h3>1.4 Referencias del proyecto</h3>' + table(["ID", "Documento o evidencia", "Ubicación y fragmento"], [
        ["FUE-01 a FUE-03", "Planteamiento, preguntas P01–P20 y respuestas del cliente (simulación en Slack, 31 oct y 3 nov 2026)", "Slack 502_B_2; 502-B v2, sección 01"],
        ["FUE-04", "Lineamientos del segundo parcial", "Mensajes del docente"], ["FUE-05", "Prototipos v1 y v2.2", "Prototipo/Funcional"],
        ["FUE-06", "Plantilla SRS IEEE 830 adaptada (versión inicial)", "Docente"], ["FUE-07", "Solicitud de cambio SC-01", "502-B v2, sección 1.9"],
        ["FUE-08", "Aceptación formal de la versión 2 (30 nov 2026)", "502-B v2, sección 1.11"],
        {"cls": "new", "cells": ["FUE-09", "Preguntas de cierre del líder del equipo para la entrega final", "Hilo de Slack con el cliente; transcritas en el Anexo D.2 y en el informe v3"]},
        {"cls": "new", "cells": ["FUE-10", "Respuesta del cliente: «Confirmo los cinco puntos» con precisiones y casos indispensables", "Hilo de Slack; transcrita en el Anexo D.2 y en el informe v3"]},
        {"cls": "new", "cells": ["FUE-11", "Plantilla SRS IEEE 830 con guía de implementación mediante LLM (versión mejorada)", "Documento del docente: Plantilla_SRS_IEEE830_LLM_mejorada.pdf"]}], ["14%", "50%", "36%"])
    b += '<h3>1.5 Organización y precedencia</h3><ul><li>La sección 3 contiene las obligaciones. El Anexo A es normativo en sus criterios vinculados a requisitos aprobados. Los anexos C y D documentan seguimiento; el anexo E contiene acuerdos de implementación; F y G son informativos.</li><li>Prevalece el SRS 1.0. Entre fuentes: FUE-10 sobre FUE-08 en lo que decide; FUE-08 sobre FUE-07; FUE-07 sobre FUE-03 en lo que modifica; FUE-03 en lo demás.</li><li>Una contradicción se registra como pendiente para el equipo y el cliente; no se elige en silencio. El prototipo ilustra; no define por sí solo datos, permisos ni recuperación.</li></ul></div>'

    # --- 2 Descripción general
    b += secband("2", "Descripción general del producto", "Contexto, funciones, usuarios, restricciones, suposiciones y versiones.")
    b += '<h3>2.1 Perspectiva y límites del sistema</h3>' + kv([["Tipo de producto", "Nuevo; reemplaza la agenda y las notas en papel o mensajes."],
        ["Contexto de uso", "Centro de rehabilitación; L–V 9:00–18:00 (descanso 13–14); uso continuo durante la jornada en recepción, administración y por terapeutas al confirmar atenciones."],
        ["Actores externos", "Pacientes (avisan por teléfono, WhatsApp o en persona; no usan el sistema). Ningún sistema externo."]])
    b += fig(IMG / "diag_55.png", "Diagrama de contexto (sin cambios desde la versión 2).", "82%")
    b += table(["Aspecto del entorno", "Acuerdo", "Estado"], [
        ["Sistema e interfaces humanas", "Pantallas por perfil INT-01 a INT-06 (3.1).", tag(C)],
        {"cls": "chg", "cells": ["Hardware", "Computadora de recepción, computadora de administración y una tableta compartida por terapeutas (FUE-10). Cada persona con su propia cuenta, también en la tableta.", tag(C)]},
        ["Software externo", "Ninguno integrado (sin pagos ni mensajería).", tag(C)],
        ["Comunicación", "Internet con cortes ocasionales; sin modo sin conexión; aviso de operación no confirmada (RF-23).", tag(C)],
        ["Memoria y almacenamiento", "Volumen no estimado por el cliente (PC-05). Referencia del equipo: 4 usuarios del personal, decenas de citas diarias.", tag(P)],
        ["Operación", "Modo normal en la jornada; respaldo nocturno fuera del servidor y registro continuo (RF-24); restauración autorizada por Administración.", tag(S)],
        ["Adaptación a la sede", "Zona horaria America/Mexico_City; catálogo inicial (sesión $400, paquete 5 $1,800, paquete 10 $3,400); 3 terapeutas; 2 espacios; español.", tag(C)]], ["22%", "64%", "14%"])
    b += '<h3>2.2 Funciones principales</h3>' + table(["Capacidad", "Quién la utiliza", "Resultado y RF relacionados"], [
        ["Gestionar pacientes", "Recepción, Administración", "Paciente único con aviso de duplicados · RF-02 a RF-04"],
        ["Gestionar disponibilidad", "Administración", "Bloqueos y citas afectadas señaladas · RF-05, RF-13"],
        ["Citas, cancelaciones y regla de 4 h", "Recepción, Administración", "Agenda sin empalmes; consecuencia visible antes de confirmar · RF-06 a RF-09, RF-11, RF-12, RF-14, RF-25 a RF-27"],
        ["Confirmar atenciones", "Terapeutas", "Consumo de tipo «atención» · RF-10"],
        ["Paquetes y sesiones", "Recepción, Administración", "Sesiones por compra y tipo · RF-15, RF-16"],
        ["Pagos", "Recepción, Administración", "Abonos sin sobrepago; adeudo autorizado · RF-17, RF-18"],
        ["Precios y correcciones", "Administración", "Precios futuros; correcciones y reversiones con motivo · RF-19 a RF-21"],
        ["Consultas y avisos", "Todos", "Consultas por perfil; operación no confirmada · RF-01, RF-22, RF-23"],
        ["Proteger la información", "Equipo, Administración", "Respaldo y recuperación · RF-24"]], ["30%", "22%", "48%"])
    b += '<p><b>Criterio de organización elegido:</b> por capacidad, porque así revisa el cliente el flujo (paciente → cita → asistencia → paquete y pago). Cada requisito se define una sola vez y se referencia en las demás vistas.</p>'
    b += '<h3>2.3 Características de los usuarios</h3>' + table(["Rol", "Tareas y frecuencia", "Características y necesidades"], [
        ["Recepción", "Pacientes, citas, llegadas, cancelaciones (indicando quién canceló), inasistencias, adquisiciones y abonos; todo el día.", "Rapidez; ver la consecuencia de una cancelación antes de confirmarla; computadora de recepción."],
        {"cls": "chg", "cells": ["Terapeutas", "Consultar su agenda y confirmar sus atenciones; varias veces al día.", "Tableta compartida, <b>cada terapeuta con su propia cuenta</b> (FUE-10); no ven importes."]},
        ["Administración", "Horarios, precios, autorizaciones de adeudo, correcciones, reversión de descuentos y autorización de devoluciones (fuera del sistema).", "Historial completo con motivo; computadora de administración."]], ["16%", "44%", "40%"])
    b += '<p>Una persona tiene un solo perfil por cuenta. Si alguien necesita otro perfil, usa otra cuenta asignada por Administración (decisión del equipo; confirmar en PC-04).</p>'
    b += '<h3>2.4 Restricciones generales</h3>' + table(["ID", "Condición y fuente", "Efecto sobre el producto"], [
        ["RES-01", "Aplicación web sin instalaciones (P19)", "Navegador en los 3 equipos"], ["RES-02", "Sin cargos bancarios (FUE-01)", "Pagos solo registrados"],
        ["RES-03", "Solo personal (P03)", "Sin cuentas de pacientes"], ["RES-04", "3 usuarios simultáneos (P19)", "Concurrencia y cuentas individuales"],
        ["RES-05", "Un servicio 50 + 10 (P05)", "Bloques de 1 h"], ["RES-06", "Sin mensajes automáticos (P10)", "Contacto manual"],
        ["RES-07", "Sin impresión ni exportación (P18)", "Consultas en pantalla"], ["RES-08", "Sin modo sin conexión (P20)", "Aviso de operación no confirmada"],
        ["RES-09", "Sin descuentos comerciales, transferencias ni caducidad", "No se implementan"],
        {"cls": "new", "cells": ["RES-10", "Sin anticipo ni pagos por etapas (FUE-10)", "Solo abonos libres contra el saldo pendiente"]},
        {"cls": "new", "cells": ["RES-11", "Devoluciones de dinero fuera del sistema, autorizadas por Administración (FUE-10)", "No existe pago negativo ni registro de devolución"]},
        {"cls": "new", "cells": ["RES-12", "Expediente clínico fuera de esta versión (FUE-10)", "DAT-01 solo con datos administrativos"]}], ["10%", "48%", "42%"])
    b += '<h3>2.5 Suposiciones y dependencias</h3>' + table(["ID y tipo", "Condición o dependencia", "Impacto y confirmación"], [
        {"cls": "chg", "cells": ["SUP-01 · confirmada", "Sin citas traslapadas del mismo paciente", "RN-18, RF-06 · <b>Confirmada en FUE-10</b>"]},
        {"cls": "chg", "cells": ["SUP-02 · confirmada", "Expediente clínico fuera", "DAT-01, RES-12 · <b>Confirmada en FUE-10</b>"]},
        ["SUP-03 · suposición", "Matriz de permisos propuesta por el equipo", "PER-01 a PER-21 · PEN-02 (PC-04) · Sánchez Aguilar · próxima revisión"],
        ["SUP-04 · suposición", "Metas de rendimiento propuestas", "REN-01 a REN-03 · PEN-15"],
        ["SUP-05 a SUP-07 · confirmadas", "Regla de 4 h solo para paquetes; reprogramación tardía; hora del aviso y de captura", "FUE-08"],
        ["DEP-01 · dependencia", "Servidor y almacenamiento compartido", "RF-01, RF-23, RF-24, RES-04 · PEN-03, PEN-13"],
        ["DEP-02 · dependencia", "Internet en el centro", "Avisos y verificación de operaciones"]], ["20%", "40%", "40%"])
    b += '<p><b>Pendientes que bloquean el desarrollo:</b> ninguno bloquea las reglas de negocio. PEN-03 (servidor) bloquea RF-01 con cuentas reales, la concurrencia (RES-04) y la verificación de RF-24 en servidor.</p>'
    b += '<h3>2.6 Distribución por versiones</h3>' + table(["ID del requisito", "Versión prevista", "Motivo y acuerdo"], [
        ["RF-01 a RF-27", "Actual (primer incremento)", "Núcleo aprobado (FUE-03, FUE-07, FUE-08, FUE-10)."],
        ["Vigencia de paquetes · otros servicios", "Futura", "P12 · P05."], ["Descuentos comerciales, transferencias", "Futura", "P14, P17."],
        ["Impresión, exportación, reportes", "Futura", "P18."], ["Modo sin conexión, mensajes", "Futura", "P10, P20."],
        {"cls": "new", "cells": ["Expediente clínico · anticipo · pagos por etapas · registro de devoluciones", "Sin fecha (fuera de alcance)", "FUE-10."]}], ["40%", "22%", "38%"])
    b += note("<b>Regla de alcance para la LLM:</b> implementar únicamente los IDs aprobados para el incremento. Una propuesta adicional se registra y se revisa antes de convertirse en código.") + '</div>'

    # --- 3.1 interfaces y 3.2 RF
    b += secband("3", "Requisitos específicos", "Interfaces, funciones, rendimiento, datos, restricciones, calidad, permisos, estados, reglas y errores.")
    b += '<h3>3.1 Interfaces externas</h3>' + table(["ID", "Interfaz", "Entradas y salidas principales", "Reglas · errores · verificación"], [
        ["INT-01", "Agenda diaria", "Fecha y filtros; cuadrícula 9–13 y 14–18 por espacio; indicadores del día y descuentos por regla de 4 h.", "RN-01–RN-07, RN-18, RN-20–RN-24 · ERR-02–05, 11–13 · CA-01–06, 15–19, 26"],
        ["INT-02", "Pacientes y ficha", "Nombre*, nacimiento*, teléfono*, correo y alterno; búsqueda; ficha con sesiones, compras, citas y adeudo.", "RN-19 · ERR-01, 09 · CA-07"],
        ["INT-03", "Paquetes y pagos", "Adquisición; abono (importe ≤ saldo pendiente); tabla de compras; consumos con tipo.", "RN-12–RN-17, RN-24, RN-28 · ERR-04, 06, 07 · CA-08–12, 21"],
        ["INT-04", "Movimientos", "Lista cronológica: fecha, responsable, operación y detalle (anticipación, tipo de descuento, reversión).", "RN-17, RN-25 · CA-13, CA-22"],
        ["INT-05", "Reglas y equipo", "Reglas, bloqueos, precios; simulador de la regla de 4 h.", "RN-02, RN-09, RN-17, RN-20"],
        ["INT-06", "Formularios y diálogos", "Cancelación: ¿quién cancela?, hora del aviso, motivo y vista previa (RF-27); reprogramación con vista previa.", "ERR-01 a ERR-14"],
        ["INT-07", "Contrato navegador–servidor " + tag(S), "HTTPS + JSON; clave única por operación; el servidor valida sesión, permisos y reglas; reloj del servidor.", "RF-23, RF-25, ERR-08 · DEC-03"]], ["8%", "16%", "46%", "30%"])
    b += '<p><b>Estados de cada pantalla.</b> Vacío: mensaje y acción principal (p. ej., «Sin citas para esta fecha · Nueva cita»). Con resultados: tabla o cuadrícula ordenada por hora o fecha descendente. Sin resultados en búsqueda: «No hay coincidencias». Error: mensaje junto al campo y foco en él (ERR-01). Sin permiso: la opción no aparece en el menú y la operación se rechaza (ERR-02). No hay paginación: el volumen esperado es bajo.</p>'
    b += '<h3>3.2 Requisitos funcionales</h3>' + note(f'Filas en <span style="background:#e9f6ee;padding:0 3px">verde</span>: nuevas o ampliadas en la v3; <span style="background:#fff4e0;padding:0 3px">ámbar</span>: precisadas por FUE-10. Estado del requisito: {tag(C)} aprobado por el cliente · {tag(S)} propuesta del equipo. Implementación y pruebas se registran aparte (Anexo C).')
    R = [
     ("RF-01 · Identificar al usuario", "Cuando una persona inicie sesión con su cuenta individual, en cualquier equipo incluida la tableta, el sistema deberá mostrar solo las opciones de su perfil y registrar su nombre en cada operación.", "P19, FUE-10", "Alta", C, "chg"),
     ("RF-02 · Registrar paciente", "Crear paciente con nombre, nacimiento y teléfono; identificador generado por el sistema.", "P02", "Alta", C, ""),
     ("RF-03 · Advertir duplicado", "Si coinciden nombre y nacimiento, advertir con el teléfono y permitir el registro separado.", "P02", "Alta", C, ""),
     ("RF-04 · Consultar pacientes", "Buscar por nombre, identificador o teléfono; ficha con sesiones, compras, citas y adeudo.", "P02, P18", "Media", C, ""),
     ("RF-05 · Horarios y bloqueos", "Administración marca bloques no disponibles con motivo.", "P06", "Media", C, ""),
     ("RF-06 · Reservar cita", "Crear cita con terapeuta y espacio libres, sin traslape con otra cita del mismo paciente, y comprometer una sesión libre.", "P05–P08, P13, P15, FUE-10", "Alta", C, "chg"),
     ("RF-07 · Reprogramar", "Antes del inicio; conservar la original con motivo; revalidar. Con menos de 4 h a petición del paciente, la original cuenta como cancelación tardía (RN-26).", "P09, FUE-08", "Alta", C, ""),
     ("RF-08 · Cancelar cita", "Pedir quién canceló y la hora del aviso, clasificar (a tiempo, tardía o del centro), liberar el horario y aplicar RN-20 a RN-23.", "P09, SC-01", "Alta", C, ""),
     ("RF-09 · Registrar llegada", "El día de la cita, antes de terminar los 50 min.", "P01, P09", "Alta", C, ""),
     ("RF-10 · Confirmar atención", "El terapeuta de la cita confirma; un consumo de tipo «atención».", "P13, P18", "Alta", C, ""),
     ("RF-11 · Registrar inasistencia", "Terminado el tiempo de atención sin atención: inasistencia con motivo; en paquetes, −1 sesión tipo «inasistencia».", "P09, SC-01", "Alta", C, ""),
     ("RF-12 · Cancelación del centro", "Sin descuento; motivo y marca de contacto con el paciente.", "P10, SC-01", "Alta", C, ""),
     ("RF-13 · Señalar citas afectadas", "Un bloqueo señala citas sin eliminarlas.", "P06", "Alta", C, ""),
     ("RF-14 · Asignación de terapeuta", "Administración confirma; recepción registra; cambio con autorizador y motivo.", "P04", "Media", C, ""),
     ("RF-15 · Registrar adquisición", "Compra con precio y condiciones vigentes; sin anticipo ni plan de pagos.", "P11, P15, FUE-10", "Alta", C, "chg"),
     ("RF-16 · Saldo de sesiones", "Adquiridas, utilizadas (por tipo), comprometidas y libres; compra más antigua primero.", "P13, P14", "Alta", C, ""),
     ("RF-17 · Registrar abono", "Aplicar a una compra un importe positivo que no supere su saldo pendiente y recalcular el saldo; un importe mayor se bloquea (RN-28).", "P16, FUE-10", "Alta", C, "chg"),
     ("RF-18 · Atención con adeudo", "Autorización de Administración con motivo.", "P15", "Media", C, ""),
     ("RF-19 · Catálogo y precios", "Solo compras futuras; anterior, nuevo y motivo.", "P17", "Media", C, ""),
     ("RF-20 · Corregir y revertir", "Administración corrige pagos y consumos y revierte descuentos por cancelación tardía o inasistencia, con motivo, conservando el registro original y quién, cuándo y por qué. Las devoluciones de dinero no se registran (RES-11).", "P17, FUE-08, FUE-10", "Media", C, "chg"),
     ("RF-21 · Historial", "Cada operación con fecha, responsable y detalle.", "P17", "Media", C, ""),
     ("RF-22 · Consultas diarias", "Agenda por terapeuta y espacio, llegadas y faltas, sesiones, citas futuras y saldos según perfil.", "P18", "Alta", C, ""),
     ("RF-23 · Operación no confirmada", "Informar y permitir comprobar lo guardado antes de repetir.", "P20", "Alta", C, ""),
     ("RF-24 · Respaldar y recuperar", "Conservar todas las operaciones confirmadas (RPO) y recuperar el servicio en ≤ 4 h hábiles (RTO); la prueba debe recuperar cita, descuento y saldo.", "P20, FUE-08, FUE-10", "Alta", C, "chg"),
     ("RF-25 · Calcular anticipación", "Anticipación en minutos con la hora del aviso y el reloj del servidor; formato «h min».", "SC-01, FUE-08", "Alta", C, ""),
     ("RF-26 · Descuento con tipo", "Un único consumo «cancelación tardía» o «inasistencia» con responsable y fecha.", "SC-01", "Alta", C, ""),
     ("RF-27 · Vista previa", "Antes de confirmar una cancelación, reprogramación o inasistencia, mostrar la consecuencia, la anticipación y las sesiones libres resultantes.", "SC-01, FUE-08", "Alta", C, ""),
    ]
    b += table(["ID y nombre", "Enunciado", "Fuente", "Prior.", "Estado"], [{"cls": r[5], "cells": [r[0], r[1], r[2], r[3], tag(r[4])]} for r in R], ["20%", "52%", "12%", "6%", "10%"])
    def ficha(t, rows):
        return f'<h4>{t}</h4>' + kv(rows)
    b += ficha("Ficha RF-06 · Reservar cita (precisada en v3)", [
        ["Enunciado obligatorio", "Cuando recepción o Administración confirme una reserva válida, el sistema deberá crear la cita en estado «reservada», comprometer una sesión libre de la compra más antigua con disponibilidad y registrar el movimiento."],
        ["Fuente y justificación", "P05–P08, P13, P15, FUE-10 (traslapes) · evitar empalmes y sobreventa de sesiones."],
        ["Metadatos", "Prioridad alta · estabilidad alta (reglas confirmadas) · versión actual · responsable: Martínez Cesar Zaid · estado aprobado."],
        ["Actor y autorización", "Recepción y Administración (PER-05). Con adeudo, solo Administración autoriza (PER-16)."],
        ["Precondiciones y entradas", "Paciente, fecha (hoy a 30 días, L–V), bloque futuro, terapeuta, espacio; motivo de autorización si hay adeudo."],
        ["Flujo principal", "1) Verificar sesión y perfil. 2) Validar fecha y bloque. 3) Bloqueo del terapeuta. 4) Terapeuta libre. 5) Espacio libre. 6) <b>Paciente sin otra cita en el bloque, con cualquier terapeuta o espacio (RN-18)</b>. 7) Compra con sesión libre. 8) Adeudo autorizado. 9) Guardar cita y movimiento de forma atómica."],
        ["Alternativas y errores", "ERR-05 fuera de ventana · ERR-11 bloqueo · ERR-03 terapeuta, espacio o paciente ocupado · ERR-04 sin sesiones · ERR-07 adeudo sin autorización. En todos: no se guarda nada y se conservan las entradas."],
        ["Concurrencia y repetición", "Dos reservas simultáneas del mismo bloque: el servidor acepta la primera y rechaza la segunda con ERR-03. Doble clic: una sola cita (clave única de operación, INT-07)."],
        ["Aceptación", "CA-01 a CA-03, CA-08, <b>CA-26</b> · CP-01 a CP-03, CP-08, <b>CP-27</b> · ejecutado en AC-01, AC-02 y AC-08."]])
    b += ficha("Ficha RF-08 · Cancelar cita (regla de 4 horas)", [
        ["Enunciado obligatorio", "Cuando recepción o Administración registre una cancelación, el sistema deberá pedir quién canceló y la hora del aviso, calcular la anticipación, mostrar la consecuencia, liberar el horario y aplicar a lo sumo un descuento."],
        ["Fuente · metadatos", "P09, P10, FUE-07, FUE-08 · alta · estabilidad alta · responsable: López Osorio Haniel."],
        ["Entradas", "Quién cancela (paciente | centro); hora del aviso (≤ hora actual); motivo (≥ 5 caracteres)."],
        ["Flujo principal", "1) Verificar perfil y estado. 2) Anticipación = inicio − aviso (min). 3) Vista previa (RF-27). 4) Centro → «cancelada», sin descuento, contacto pendiente; paciente ≥ 240 min → «cancelada», sin descuento; paciente ≤ 239 min y paquete → «cancelación tardía» con consumo del mismo tipo; sesión individual → sin descuento (PC-10). 5) Liberar el bloque. 6) Registrar movimiento con quién canceló, anticipación, hora del aviso y de captura."],
        ["Errores", "ERR-13 paciente tras el inicio · ERR-14 aviso futuro · ERR-12 descuento previo · ERR-01 motivo faltante."],
        ["Concurrencia y repetición", "Un segundo envío de la misma cancelación no crea otro movimiento ni otro descuento (PF-20, RN-21)."],
        ["Aceptación", "CA-15 a CA-21, CA-25 · CP-15 a CP-21, CP-24 · ejecutado en AC-02, AC-03, AC-04 y AC-07."]])
    b += ficha("Ficha RF-17 · Registrar abono (precisada en v3)", [
        ["Enunciado obligatorio", "Cuando recepción o Administración registre un abono a una compra, el sistema deberá aceptarlo solo si el importe es mayor que cero y menor o igual al saldo pendiente, y recalcular el saldo de esa compra."],
        ["Fuente · metadatos", "P16, FUE-10 · alta · estabilidad alta · responsable: Álvarez Olivera Irving Damian."],
        ["Entradas", "Compra; importe en MXN con dos decimales (0.01 a saldo pendiente); fecha y hora no futura; medio (efectivo, transferencia, tarjeta); referencia opcional."],
        ["Reglas", "RN-16 saldo = precio − pagos válidos. RN-28: importe > saldo pendiente → ERR-06, sin registro. Devoluciones fuera del sistema (RES-11)."],
        ["Concurrencia y repetición", "Reintento tras corte: la clave de operación evita un segundo abono (RF-23, INT-07)."],
        ["Aceptación", "CA-09, CA-10 · CP-09, CP-10 · ejecutado en AC-01 (abono de $900 sobre $800 bloqueado)."]])
    b += ficha("Ficha RF-20 · Corregir y revertir descuentos", [
        ["Enunciado obligatorio", "Cuando Administración revierta un descuento justificado, el sistema deberá marcar el consumo como no válido, restituir la sesión, conservar el registro original y guardar quién, cuándo y por qué."],
        ["Fuente · metadatos", "P17, FUE-08 (PC-13), FUE-10 · media · estabilidad alta · responsable: Sánchez Aguilar Luis Angel."],
        ["Actor", "Solo Administración (PER-17, PER-21). Recepción recibe ERR-02."],
        ["Postcondiciones", "Utilizadas −1, libres +1; el estado de la cita no cambia; movimiento «Descuento revertido» en el historial."],
        ["Aceptación", "CA-11, CA-22 · CP-11, CP-22, CP-25 · ejecutado en AC-06."]]) + '</div>'

    # --- 3.3 a 3.6
    b += '<div class="sec"><h3>3.3 Rendimiento y capacidad</h3>' + table(["ID", "Enunciado", "Método y evidencia", "Estado"], [
        ["REN-01", "Con 3 usuarios, mostrar la agenda del día en ≤ 2 s (P95), desde elegir la fecha hasta ver la cuadrícula.", "Medición en servidor (PEN-15). Referencia: PF-26 en prototipo.", tag(S)],
        ["REN-02", "Escrituras confirmadas en ≤ 3 s (P95).", "Medición en servidor (PEN-15). Referencia: PF-25.", tag(S)],
        ["REN-03", "3 usuarios simultáneos sin perder ni duplicar operaciones, incluidos descuentos.", "Prueba de concurrencia en servidor (PEN-13).", tag(C)]], ["9%", "47%", "32%", "12%"])
    b += table(["Capacidad", "Límite acordado", "Conducta al excederlo"], [["Usuarios simultáneos", "3 (RES-04)", "Se admiten más sesiones, sin compromiso de tiempos"], ["Citas simultáneas", "2 (dos espacios)", "Rechazo ERR-03"], ["Volumen de registros", "No definido (PC-05)", "Pendiente PEN-02"]], ["30%", "30%", "40%"])
    b += '<h3>3.4 Datos y conservación</h3>' + table(["Entidad", "Campos principales", "Integridad"], [
        ["DAT-01 Paciente", "id, nombre*, nacimiento*, teléfono*, correo, alterno", "No se elimina con compras o citas. Sin datos clínicos (RES-12)."],
        ["DAT-02/03 Terapeuta · Espacio", "id, nombre", "Una cita por terapeuta y por espacio en cada bloque."],
        ["DAT-04 Catálogo", "id, nombre, sesiones, precio vigente", "Cambios no alteran compras."],
        ["DAT-05 Compra", "id, paciente, sesiones, precio acordado, fecha", "Conserva sus condiciones."],
        ["DAT-06 Cita", "id, paciente, compra, fecha, bloque, terapeuta, espacio, estado, motivo, contacto, adeudo, llegada, canceladaPor, horaAviso, anticipaciónMin, registradoEn", "Un paciente no tiene dos citas activas en el mismo bloque (RN-18). Conserva la original al reprogramar."],
        ["DAT-07 Consumo", "id, cita, compra, tipo, válido, fecha, responsable, revertidoPor, revertidoEn, motivo", "Máximo un consumo válido por cita; no se borra, se revierte."],
        ["DAT-08 Pago", "id, compra, importe, fecha, medio, referencia, responsable, válido", "Suma de pagos válidos ≤ precio (RN-28). No se borra; se corrige."],
        ["DAT-09 Bloqueo · DAT-10 Movimiento · DAT-11 Usuario", "bloqueo: terapeuta, fecha, bloque, motivo · movimiento: fecha, responsable, operación, detalle · usuario: id, nombre, perfil, activo", "El bloqueo no elimina citas; el movimiento solo se agrega; las cuentas se desactivan, no se borran."]], ["20%", "46%", "34%"])
    b += table(["Campo", "Tipo y formato", "Obligatorio y valor inicial", "Validación y ejemplo"], [
        ["Cita.canceladaPor", "Enumeración", "Sí al cancelar; nulo antes", "paciente | centro"],
        ["Cita.horaAviso", "Fecha y hora local", "Sí al cancelar o reprogramar", "≤ hora actual; ej. 2026-11-30 10:00"],
        ["Cita.anticipaciónMin", "Entero (calculado)", "Sí al cancelar", "inicio − aviso; ej. 240 (incluido: conserva) y 239 (descuenta)"],
        ["Cita.registradoEn", "Fecha y hora del servidor", "Sí", "Puede diferir de horaAviso; ej. 10:07"],
        ["Consumo.tipo", "Enumeración", "Sí", "atención | cancelación tardía | inasistencia"],
        ["Consumo.válido · revertidoPor · motivo", "Booleano · referencia a usuario · texto 5–300", "válido = sí al crear", "Al revertir: válido = no, con responsable, instante y motivo"],
        {"cls": "new", "cells": ["Pago.importe", "Entero en centavos MXN", "Sí; sin valor inicial", "> 0 y ≤ saldo pendiente; con saldo 80000: 80000 se acepta, 80001 se rechaza (RN-28)"]},
        ["Pago.medio · referencia", "Enumeración · texto ≤ 100", "Medio sí; referencia no (cadena vacía)", "efectivo | transferencia | tarjeta"]], ["24%", "22%", "22%", "32%"])
    b += '<p><b>Reglas de representación.</b> Texto: UTF-8, espacios recortados y colapsados, nombre de 1 a 100 caracteres. Números: dinero en centavos MXN enteros, sin redondeo intermedio. Fechas: America/Mexico_City con el reloj del servidor como autoridad; la anticipación se calcula, no se captura. Identificadores: generados por el sistema con prefijo (PAC, COM, CIT, CON, AB, BL, MOV). Archivos: no aplica. Datos de prueba: ficticios.</p>'
    b += '<p><b>Obligaciones de datos.</b> DAT-07: el sistema deberá rechazar un segundo consumo válido para la misma cita (CA-20). DAT-08: deberá rechazar un pago que haga la suma de pagos mayor que el precio (CA-10). DAT-06: deberá rechazar una cita del mismo paciente en un bloque ocupado (CA-26). <b>Conservación:</b> plazo pendiente del cliente (PEN-02); mientras tanto no se elimina ningún registro.</p>'
    b += '<h3>3.5 Restricciones de diseño e implementación</h3><p>Las del cliente son RES-01 a RES-12 (2.4). Las decisiones del equipo están en el Anexo E (DEC-01 a DEC-05) y no cambian obligaciones sin control de cambios. Comprobación: inspección en los tres equipos (RES-01), ausencia de integración de pago (RES-02), CA-01/CA-02 (RES-05), ausencia de campos clínicos (RES-12).</p>'
    b += '<h3>3.6 Atributos de calidad</h3>' + table(["ID", "Atributo", "Medida y verificación", "Estado"], [
        ["CAL-01", "Integridad: nunca más sesiones que las adquiridas; un descuento por cita; pagos ≤ precio.", "CP-03, CP-10, CP-20 · PF-24 (300 operaciones)", tag(C)],
        ["CAL-02", "Disponibilidad en la jornada.", "≥ 99 % propuesta", tag(S)], ["CAL-03", "Seguridad: cuentas y permisos verificados en el servidor.", "CP-14; PEN-10", tag(C)],
        ["CAL-04", "Usabilidad: registrar una cita en ≤ 2 min.", "Prueba con 3 usuarios (PEN-14)", tag(S)], ["CAL-05", "Recuperación: lo confirmado no se pierde.", "CP-26 (PEN-12)", tag(C)],
        ["CAL-06", "Trazabilidad de correcciones y reversiones.", "CP-11, CP-22, CP-25", tag(C)], ["CAL-07", "Mantenibilidad: reglas en un solo módulo.", "Revisión de código", tag(S)],
        ["CAL-08", "Portabilidad: Chrome o Edge en los 3 equipos.", "PI-11 a PI-14", tag(S)], ["CAL-09", "Exactitud de la regla de 4 h en el límite.", "CP-16, CP-17", tag(C)]], ["9%", "45%", "34%", "12%"])
    b += table(["Recuperación", "Acuerdo (FUE-08, FUE-10)", "Estado"], [["RTO", "Recuperar el servicio en ≤ 4 horas hábiles.", tag(C)], ["RPO", "Ninguna operación confirmada se pierde: registro continuo + copia nocturna fuera del servidor.", tag(C)],
        ["Prueba de restauración", "Simular la falla, restaurar y comprobar cita, descuento y saldo y el tiempo empleado (CA-23, CP-26). Doble de prueba ejecutado (AC-10); prueba en servidor pendiente (PEN-12).", tag(P)]], ["20%", "66%", "14%"]) + '</div>'

    # --- 3.7
    b += '<div class="sec"><h3>3.7.1 Permisos y reglas de acceso</h3>' + table(["ID", "Acción", "Recepción", "Terapeuta", "Admin."], [
        ["PER-01", "Iniciar sesión con cuenta propia (también en la tableta)", "✓", "✓", "✓"], ["PER-02", "Registrar y editar pacientes", "✓", "✗", "✓"],
        ["PER-03", "Consultar datos administrativos e importes", "✓", "✗", "✓"], ["PER-04", "Consultar agenda", "toda", "propia", "toda"],
        ["PER-05", "Reservar, reprogramar y cancelar (indicando quién)", "✓", "✗", "✓"], ["PER-06", "Registrar llegada", "✓", "✗", "✓"],
        ["PER-07", "Confirmar atención (solo citas propias)", "✗", "✓", "✗"], ["PER-08 / 09 / 10", "Inasistencia · cancelación del centro · contacto", "✓", "✗", "✓"],
        ["PER-11", "Asignación o cambio de terapeuta", "registra", "✗", "confirma"], ["PER-12", "Horarios y bloqueos", "✗", "✗", "✓"],
        ["PER-13 / 14 / 15", "Adquisiciones · abonos · consultar saldos", "✓", "✗", "✓"], ["PER-16 / 17", "Autorizar adeudo · corregir pagos y consumos", "✗", "✗", "✓"],
        ["PER-18 / 19 / 20", "Precios futuros · historial · toda la operación", "✗ / ✓ / ✗", "✗", "✓"], ["PER-21", "Revertir un descuento por regla de 4 h", "✗", "✗", "✓"]], ["12%", "52%", "12%", "12%", "12%"])
    b += table(["Decisión", "Acuerdo"], [
        ["Regla por defecto", "Se deniega lo no autorizado explícitamente; el servidor verifica cada solicitud (ERR-02)."],
        ["Múltiples roles", "Una cuenta tiene un solo perfil; no se combinan permisos (propuesta; PC-04)."],
        ["Propiedad", "Terapeuta: citas cuyo terapeuta coincide con su cuenta; no se toma del navegador. No se transfiere."],
        ["Usuarios inactivos", "Cuenta desactivada: sin acceso; sus sesiones se cierran; sus registros se conservan con su nombre."],
        ["Sesiones", "Inicio con usuario y contraseña; cierre manual y por inactividad de 15 min en la tableta compartida (propuesta); recuperación de cuenta por Administración."],
        ["Acceso a campos", "Terapeuta no ve importes ni saldos (verificado: AC-01). Movimientos visibles para Recepción y Administración."],
        ["Acceso directo", "Manipular un ID o una URL para ver o cambiar un registro sin permiso produce ERR-02 sin revelar datos."],
        ["Auditoría", "Cada operación: actor, instante, operación, resultado y detalle (DAT-10); solo se agrega; la consultan Recepción y Administración."]], ["22%", "78%"])
    b += '<p><b>Pruebas mínimas por decisión de acceso:</b> permitido (AC-01), rol incorrecto (AC-06, AC-09), registro de otra persona (AC-01: cita de otro terapeuta), sin sesión, cuenta desactivada y permiso revocado: pendientes del servidor (PEN-10).</p>'
    b += '<h3>3.7.2 Estados de la cita y transiciones</h3>' + table(["ID", "Estado", "Significado", "Tipo"], [
        ["EST-01", "reservada", "Compromete una sesión.", "Inicial"], ["EST-02", "llegó", "En recepción; sigue comprometida.", "Intermedio"],
        ["EST-03", "completada", "Consumo tipo «atención».", "Terminal (corregible)"], ["EST-04", "cancelada", "A tiempo o del centro; sin descuento; horario liberado.", "Terminal"],
        ["EST-05", "reprogramada", "Sustituida por otra cita; se conserva.", "Terminal"], ["EST-06", "inasistencia", "Sin atención; en paquetes, consumo «inasistencia».", "Terminal (descuento reversible)"],
        ["EST-07", "corregida", "Consumo de atención revertido.", "Terminal"], ["EST-08", "cancelación tardía", "Paciente con menos de 4 h; en paquetes, consumo del mismo tipo.", "Terminal (descuento reversible)"]], ["9%", "18%", "51%", "22%"])
    b += table(["Origen · evento", "Condición", "Destino y efectos", "Rechazo"], [
        ["reservada · llegada", "Mismo día, antes de 50 min", "llegó", "ERR-10"], ["reservada · cancela paciente", "Antes del inicio; ≥ 240 min", "cancelada; sin descuento", "ERR-13, 14"],
        ["reservada · cancela paciente", "Antes del inicio; ≤ 239 min; paquete", "cancelación tardía; −1 sesión", "ERR-12, 13"], ["reservada o llegó · cancela centro", "Motivo", "cancelada; contacto pendiente", "ERR-02"],
        ["reservada · reprogramar", "Antes del inicio; RN-26 si paciente < 4 h", "reprogramada (o tardía) + nueva reservada", "ERR-03, 04"], ["llegó · confirmar", "Terapeuta de la cita; 50 min cumplidos", "completada; consumo «atención»", "ERR-07, 10"],
        ["reservada o llegó · inasistencia", "Terminado el tiempo de atención", "inasistencia; −1 si paquete", "ERR-10, 12"], ["completada · corregir", "Administración; motivo", "corregida; sesión restituida", "ERR-02"],
        ["tardía o inasistencia · revertir", "Administración; motivo", "estado igual; consumo revertido", "ERR-02"]], ["24%", "30%", "30%", "16%"])
    b += table(["Aspecto", "Regla"], [["Transiciones no enumeradas", "Prohibidas: ERR-10 «La cita está en estado X; la operación no está permitida», sin cambios."],
        ["Concurrencia", "Dos actores sobre la misma cita: se aplica el primer cambio confirmado; el segundo recibe ERR-10 con el estado actual."],
        ["Repetición de eventos", "Repetir una operación ya aplicada no duplica efectos: sin segundo consumo, movimiento ni abono (RN-21, INT-07)."],
        ["Cambios automáticos", "Ninguno: la inasistencia la registra una persona al terminar el tiempo de atención; no hay temporizadores."]], ["24%", "76%"])
    b += fig(IMG / "diag_173.png" if (IMG / "diag_173.png").exists() else IMG / "diag_55.png", "Diagrama de estados de la cita (versión 2; sin cambios en la v3).", "80%") if False else ""
    b += '<h4>Reglas de negocio</h4>' + table(["ID", "Regla", "Fuente"], [
        ["RN-01 a RN-05", "Bloque 50 + 10; L–V 9–18 con descanso 13–14; terapeuta y espacio libres, máx. 2 simultáneos; ventana hoy a 30 días; Administración confirma asignaciones.", "P04–P08"],
        ["RN-06 · RN-08 · RN-09", "Cancelar o reprogramar antes del inicio conserva la original y libera el horario · cancelación del centro sin descuento · cambio de horario señala citas.", "P06, P09, P10"],
        ["RN-07", "El retraso no desplaza la siguiente cita; la inasistencia en paquete descuenta 1 sesión.", "P09, SC-01"],
        ["RN-10 a RN-17", "Catálogo $400/$1,800/$3,400; personales; compra más antigua; reservar compromete y atender, tardía o inasistencia consumen; libres = adquiridas − utilizadas − comprometidas; adeudo autorizado; saldo = precio − pagos válidos; correcciones con historial.", "P11–P17"],
        {"cls": "chg", "cells": ["RN-18 · Sin traslapes del paciente", "Si el paciente ya tiene una cita activa en el bloque, se rechaza otra en ese bloque aunque sea con otro terapeuta u otro espacio (ERR-03). Ejemplo: cita 12:00 con Diego en Espacio 02 → otra 12:00 con Sofía en Espacio 01 se rechaza (AC-08).", "FUE-10"]},
        ["RN-19", "Duplicados: advertir; no fusionar.", "P02"],
        ["RN-20 · RN-21", "Regla de 4 horas solo en paquetes de 5 y 10: ≥ 240 min conserva, ≤ 239 min descuenta 1 «cancelación tardía» · un solo consumo válido por cita (ERR-12).", "SC-01, FUE-08"],
        ["RN-22 a RN-24", "Quién canceló (centro conserva) · liberación inmediata del bloque · tipo de descuento visible.", "SC-01"],
        ["RN-25 · RN-26 · RN-27", "Reversión solo por Administración con motivo, conservando el original · reprogramación tardía del paciente = cancelación tardía · cuenta la hora del aviso y se guarda la de captura.", "FUE-08"],
        {"cls": "new", "cells": ["RN-28 · Sobrepagos y devoluciones", "Si el importe de un abono supera el saldo pendiente de la compra, se rechaza (ERR-06) sin registrarlo. Límites: con saldo $800, $800.00 se acepta y $800.01 se rechaza. Las devoluciones de dinero las autoriza Administración y se gestionan fuera del sistema; no se registran pagos negativos. La reversión de un descuento de sesión sí se registra (RN-25).", "FUE-10"]}], ["22%", "64%", "14%"])
    b += '<h3>3.7.3 Errores y recuperación</h3>' + table(["ID", "Condición", "Respuesta visible", "Efectos"], [
        ["ERR-01", "Campo inválido", "«Revise los campos indicados»; foco en el campo", "Sin persistencia; conserva entradas"], ["ERR-02", "Acceso denegado", "«Este rol no tiene permiso…»", "Sin cambios"],
        ["ERR-03", "Conflicto de agenda (terapeuta, espacio o paciente)", "Recurso ocupado", "Elegir otro bloque"], ["ERR-04", "Sin sesiones libres", "Registrar adquisición", "Sin cita"],
        ["ERR-05", "Fuera de ventana", "Explica el límite", "Sin cambios"], ["ERR-06", "Abono mayor al saldo pendiente", "Importe máximo permitido", "Sin abono"],
        ["ERR-07", "Adeudo sin autorización", "Administración debe autorizar", "Sin cita ni consumo"], ["ERR-08", "Operación no confirmada", "Resultado desconocido", "Verificar antes de reintentar"],
        ["ERR-09", "Posible duplicado", "Coincidencias", "Solo con confirmación"], ["ERR-10", "Transición no permitida", "Estado actual", "Sin cambios"],
        ["ERR-11", "Bloqueo", "Terapeuta bloqueado", "Sin cita"], ["ERR-12", "Segundo descuento", "«Esta cita ya generó un descuento»", "Sin cambios"],
        ["ERR-13", "Paciente cancela tras el inicio", "«La cita ya inició: registra la inasistencia»", "Sin cambios"], ["ERR-14", "Aviso futuro", "«El aviso no puede ser posterior a la hora actual»", "Sin cambios"]], ["9%", "30%", "36%", "25%"])
    b += kv([["Ficha ERR-08 · prioridad", "Se evalúa después de la validación local; la detecta el navegador cuando no recibe confirmación del servidor."],
             ["Respuesta y persistencia", "«No se pudo confirmar la operación. Revise si quedó guardada antes de repetirla»; estado desconocido; no se afirma que no se guardó."],
             ["Reintentos", "Los repite la persona, reutilizando la clave única de la operación; el servidor devuelve el resultado original sin duplicar."],
             ["Operaciones con efectos externos", "No hay en esta entrega (sin cobros ni mensajes). Regla de consistencia: toda operación local es atómica. Conciliación: no aplica."]]) + '</div>'

    # --- Anexo A
    b += secband("A", "Anexo A · Aceptación y pruebas", "Criterios normativos, casos de prueba, criterio de la entrega y resultados ejecutados.")
    CA = [
        ["CA-01", "RF-06", "Dos espacios ocupados a las 9:00", "Tercera reserva", "ERR-03"],
        ["CA-02", "RN-01", "Atención 9:00–9:50", "Reservar 9:50", "Rechazo (el bloque ocupa hasta 10:00)"],
        ["CA-03", "RN-14", "Paquete 5: 2 usadas, 2 pendientes", "Reservar", "Libres 1; la siguiente ERR-04"],
        ["CA-04", "RN-07", "Llegó tarde y fue atendido", "Confirmar", "1 consumo"],
        ["CA-05", "RF-10", "Atención confirmada", "Confirmar de nuevo", "Sin segundo consumo"],
        ["CA-06", "RF-08, 11, 12", "Cancelación a tiempo o del centro", "Se registra", "Reserva liberada sin consumo; motivo guardado"],
        ["CA-07", "RF-03", "Mismo nombre y fecha de nacimiento", "Registrar", "Advertencia; sin fusión"],
        ["CA-08", "RN-12", "Dos compras con sesiones libres", "Reservar", "Usa la más antigua"],
        ["CA-09", "RN-16", "$1,800 con abono de $1,000", "Abonar $800", "Saldo $0"],
        ["CA-10", "RF-17, RN-28", "Saldo $800", "Abonar $900 o $800.01", "ERR-06; saldo sin cambio"],
        ["CA-11", "RF-20", "Pago o consumo registrado", "Corregir con motivo", "Anterior y nuevo visibles; nada se borra"],
        ["CA-12", "RF-19", "Compra a $1,800", "Cambiar catálogo", "Compra sin cambio"],
        ["CA-13", "RF-21", "Operaciones realizadas", "Ver historial", "Fecha, responsable y detalle"],
        ["CA-14", "RF-23", "Corte durante un abono", "Reconexión", "Verificar lo guardado; sin duplicar"],
        ["CA-15", "RN-20", "Paquete; cita 14:00", "Aviso 08:30 (5 h 30 min)", "Cancelada sin descuento; horario libre"],
        ["CA-16", "RN-20", "Paquete; cita 14:00", "Aviso 10:00 (240 min)", "A tiempo: conserva la sesión"],
        ["CA-17", "RN-20, RN-24", "Paquete; cita 14:00", "Aviso 10:01 (3 h 59 min)", "−1 sesión «cancelación tardía»; horario libre"],
        ["CA-18", "RN-07", "Paquete; cita 9:00 sin llegada", "A las 9:50 se registra inasistencia", "−1 sesión «inasistencia»"],
        ["CA-19", "RN-22", "Cita pendiente", "Se registra «canceló el centro»", "Sin descuento; motivo; contacto pendiente"],
        ["CA-20", "RN-21", "Cita con descuento aplicado", "Otro descuento sobre la misma cita", "ERR-12; un solo descuento"],
        ["CA-21", "RN-14, RN-20", "Paquete 5: 2 utilizadas, 1 reservada", "Cancelación tardía de la reservada", "Utilizadas 3, reservadas 0, libres 2"],
        ["CA-22", "RN-25", "Descuento por cancelación tardía", "Administración lo revierte con motivo", "Sesión restituida; original conservado; quién, cuándo y por qué"],
        ["CA-23", "RF-24, CAL-05", "Operaciones confirmadas (cita, descuento, saldo) y copia", "Falla simulada y restauración", "Servicio en ≤ 4 h hábiles; cita, descuento y saldo iguales"],
        ["CA-24", "RN-26", "Paquete; cita 14:00; son las 10:30", "El paciente pide reprogramar", "Original como tardía (−1) y nueva reservada; si lo pide el centro, sin descuento"],
        ["CA-25", "RN-27", "Paquete; cita 14:00", "Avisó 10:00; captura 10:07", "Conserva; guarda 10:00 y 10:07"],
        {"cls": "new", "cells": ["CA-26", "RN-18, RF-06", "Paciente con cita 12:00 (T2, espacio 2)", "Otra cita 12:00 con T3 en espacio 1", "ERR-03 «El paciente ya tiene otra cita en ese bloque»; no se crea"]}]
    b += table(["ID", "Requisito", "Dado", "Cuando", "Entonces"], CA, ["7%", "13%", "28%", "24%", "28%"])
    CP = [["CP-01", "CA-01", "Dos citas a las 9:00; intentar una tercera.", "ERR-03"], ["CP-02", "CA-02", "Reservar 9:00 en espacio 1; intentar 9:50 y 10:00.", "9:50 rechazado; 10:00 aceptado"],
        ["CP-03", "CA-03", "Comprar 5; utilizar 2; reservar 2; reservar dos más.", "Libres 1; luego ERR-04"], ["CP-04", "CA-04", "Llegada tarde; avanzar reloj; confirmar.", "Un consumo"],
        ["CP-05", "CA-05", "Confirmar dos veces.", "Un solo consumo"], ["CP-06", "CA-06", "Cancelar a tiempo y por el centro.", "Sin consumo; motivo"],
        ["CP-07", "CA-07", "Paciente con nombre y fecha repetidos.", "Aviso; sin fusión"], ["CP-08", "CA-08", "Dos compras; reservar.", "La más antigua"],
        ["CP-09", "CA-09", "Abonar $1,000 y $800 a $1,800.", "Saldo $0"], ["CP-10", "CA-10", "Abonar más que el saldo ($900 y $800.01 sobre $800).", "ERR-06"],
        ["CP-11", "CA-11", "Corregir pago y consumo.", "Anterior y nuevo"], ["CP-12", "CA-12", "Cambiar precio; revisar compra previa.", "Sin cambio"],
        ["CP-13", "CA-13", "Varias operaciones; historial.", "Fecha y responsable"], ["CP-14", "PER", "Cada rol: permitido, prohibido, acceso directo.", "Según matriz 3.7.1"],
        ["CP-15", "CA-15", "Reloj 08:30; cancelar como paciente la cita de 14:00.", "«A tiempo · 5 h 30 min»; sin descuento"], ["CP-16", "CA-16", "Reloj 10:00; cancelar la de 14:00.", "«A tiempo · 4 h 00 min»; sin descuento"],
        ["CP-17", "CA-17", "Reloj 10:01; cancelar la de 14:00.", "«Cancelación tardía · 3 h 59 min»; −1 sesión"], ["CP-18", "CA-18", "Reloj 9:50; inasistencia de la cita de 9:00 (paquete).", "−1 sesión «inasistencia»"],
        ["CP-19", "CA-19", "Como recepción, cancelar eligiendo «el centro».", "Sin descuento; contacto pendiente"], ["CP-20", "CA-20", "Segundo descuento sobre una cita penalizada.", "ERR-12"],
        ["CP-21", "CA-21", "Paquete con 2 usadas y 1 reservada; cancelación tardía.", "3 / 0 / 2"], ["CP-22", "CA-22", "Como Administración, revertir un descuento con motivo.", "Sesión restituida; registros conservados"],
        ["CP-23", "CA-24", "Reloj 10:30; reprogramar la de 14:00 como paciente; repetir como centro.", "Paciente: −1 y nueva; centro: sin descuento"], ["CP-24", "CA-25", "Reloj 10:07; cancelar la de 14:00 con aviso 10:00.", "«A tiempo · 4 h 00 min»; ambas horas guardadas"],
        ["CP-25", "CA-22", "Revertir un descuento y revisar Movimientos.", "Original conservado; quién, cuándo y por qué"], ["CP-26", "CA-23", "Simular falla del servidor y restaurar desde el respaldo.", "≤ 4 h hábiles; cita, descuento y saldo recuperados"],
        {"cls": "new", "cells": ["CP-27", "CA-26", "Reloj 2026-11-30 08:30; como Recepción, cita para Daniel Ortega a las 12:00 con Sofía Pérez en Espacio 01.", "Rechazo; número de citas sin cambio"]}]
    b += table(["ID", "Vínculo", "Pasos", "Resultado esperado"], CP, ["7%", "8%", "55%", "30%"])
    b += '<h4>Criterio de aceptación de la entrega (FUE-10)</h4><ul><li><b>Escenario obligatorio:</b> un caso completo desde el inicio de sesión con el perfil correspondiente hasta el registro del paciente, la cita y su atención o cancelación, mostrando qué cambió en el paquete, el saldo y el historial.</li><li><b>Casos indispensables:</b> cancelación exactamente 4 h antes que conserva la sesión (CA-16); cancelación con menos de 4 h que descuenta una sola sesión (CA-17, CA-20); reprogramación tardía (CA-24); reversión autorizada por Administración (CA-22); prueba de RF-24 con recuperación de cita, descuento y saldo (CA-23).</li><li><b>Defectos no tolerados:</b> un descuento indebido, un segundo descuento por cita, un abono mayor al saldo, citas traslapadas, pérdida de una operación confirmada. <b>Tolerados:</b> detalles visuales que no cambien el resultado.</li><li><b>Responsable de aceptar:</b> Miguel Herrera, por escrito en el hilo, tras revisar la versión probada y el resultado esperado y observado de cada caso. <b>Evidencia:</b> informe v3 y <span class="mono">Pruebas/PruebasAceptacion/resultados_aceptacion_v3.json</span>.</li></ul>'
    rows = []
    for cse in RES["casos"]:
        st = OK if cse["ok"] else (PAR if cse.get("parcial") else KO)
        if cse.get("parcial") and cse["ok"]: st = PAR
        rows.append([cse["id"], cse["titulo"], cse["requisitos"], f'{sum(s["ok"] for s in cse["pasos"])} / {len(cse["pasos"])}', st])
    b += f'<h4>Resultados ejecutados ({RES["version_probada"]}, reloj {RES["reloj_fijo"]}, {RES["navegador"]})</h4>' + table(["Caso", "Escenario", "Requisitos", "Pasos que cumplen", "Resultado"], rows, ["8%", "40%", "32%", "9%", "11%"])
    b += note(f'{RES["pasos_ok"]} de {RES["pasos"]} pasos cumplen lo esperado. El paso que no cumple es el inicio de sesión con cuenta individual (PEN-10). AC-10 es un doble de prueba: no verifica el RTO en servidor (PEN-12). Detalle por paso en el informe v3, sección 4.', "warn") + '</div>'

    # --- Anexo C
    b += secband("C", "Anexo C · Matriz de trazabilidad", "Origen y verificación · implementación y evidencia · cobertura.")
    b += table(["Requisito", "Fuente", "Dependencias", "Criterios y pruebas"], [
        ["RF-01–RF-05", "P02, P06, P18, P19, FUE-10", "PER-01, DAT-01, DAT-09, DAT-11", "CA-07, CA-14 · CP-07, CP-14"],
        ["RF-06, RF-07", "P05–P09, P13, P15, FUE-08, FUE-10", "RN-01–RN-06, RN-14, RN-18, RN-26", "CA-01–CA-03, CA-24, CA-26 · CP-01–CP-03, CP-23, CP-27"],
        ["RF-08, RF-11, RF-12", "P09, P10, FUE-07", "RN-06–RN-08, RN-20–RN-23", "CA-06, CA-15–CA-21 · CP-15–CP-21"],
        ["RF-09, RF-10", "P01, P09, P13", "EST-02, RN-07, RN-13, PER-07", "CA-04, CA-05"],
        ["RF-13–RF-19", "P04, P06, P11–P17, FUE-10", "RN-09–RN-17, RN-28", "CA-08–CA-12"],
        ["RF-20, RF-21", "P17, FUE-08, FUE-10", "RN-17, RN-25, PER-21", "CA-11, CA-13, CA-22 · CP-11, CP-22, CP-25"],
        ["RF-22, RF-23", "P18, P20", "DAT-10, INT-07, ERR-08", "CA-14"],
        ["RF-24", "P20, FUE-08, FUE-10", "CAL-05", "CA-23 · CP-26"],
        ["RF-25–RF-27", "FUE-07, FUE-08", "RN-20, RN-21, RN-24, RN-27, DAT-06, DAT-07", "CA-15–CA-21, CA-25 · CP-15–CP-21, CP-24"]], ["16%", "24%", "30%", "30%"])
    b += '<h4>Implementación y evidencia</h4>' + table(["Requisito", "Entrega y código", "Estado de implementación", "Prueba y evidencia"], [
        ["RF-01", "Prototipo v2.2 · selector de perfil", "Parcial (sin cuentas reales)", "AC-01, AC-09, PI-01, PI-03 · PEN-10"],
        ["RF-02, RF-03", "Prototipo v2.2 · newPatient", "Implementado en prototipo", "AC-01, AC-02, AC-11"],
        ["RF-04", "Prototipo v2.2 · Pacientes y ficha", "Implementado en prototipo", "Sin prueba que afirme la búsqueda (inspección: PI-02 dibuja la vista)"],
        ["RF-05, RF-13", "Prototipo v2.2 · newBlock, conflictedAppointments", "Implementado en prototipo", "Sin prueba ejecutada que afirme bloqueos o citas señaladas"],
        ["RF-06, RF-07", "Prototipo v2.2 · validateBooking, newAppointment", "Implementado en prototipo", "AC-01, AC-05, AC-08, AC-11 · PF-13 a PF-15, PF-28 a PF-31"],
        ["RF-08 a RF-12", "Prototipo v2.2 · cancelAppointment, arrive, finish", "Implementado en prototipo", "AC-01 a AC-04, AC-07 · PF-02 a PF-08, PF-11, PF-12"],
        ["RF-14", "Prototipo v2.2 · asignación al reservar", "Parcial (sin flujo de cambio con autorizador)", "Sin prueba ejecutada"],
        ["RF-15 a RF-19", "Prototipo v2.2 · Paquetes y pagos", "Implementado en prototipo", "AC-01, AC-02, AC-11 · PF-16, PF-17, PF-19"],
        ["RF-20, RF-21", "Prototipo v2.2 · reverseConsumption, paymentForm, Movimientos", "Implementado en prototipo", "AC-06, AC-11 · PF-09, PF-10, PF-33"],
        ["RF-22, RF-23", "Prototipo v2.2 · agenda y aviso de almacenamiento", "Implementado en prototipo (sin servidor)", "PF-21 a PF-23, PF-26, PI-02"],
        ["RF-24", "Sin servidor", "No iniciado en servidor; doble de prueba", "AC-10 · PEN-12"],
        ["RF-25 a RF-27", "Prototipo v2.2 · vistas previas", "Implementado en prototipo", "AC-02 a AC-05 · PF-32, PI-07, PI-09"]], ["13%", "33%", "24%", "30%"])
    b += '<h4>Cobertura de ejecución por criterio</h4>' + table(["Criterio", "Evidencia", "Tipo"], [[k, v[0], {"P": "Prueba ejecutada", "I": "Inspección", "X": "Parcial"}[v[1]]] for k, v in CA_COV.items()], ["10%", "70%", "20%"])
    b += table(["Indicador", "Valor", "Fecha"], [["Cobertura de especificación", "27 de 27 requisitos funcionales con fuente y criterio de aceptación", FISO],
        ["Cobertura de ejecución (prototipo)", f"{N_P} de {len(CA_COV)} criterios con prueba ejecutada; {N_I} por inspección; {len(N_X)} parciales ({', '.join(N_X)})", FISO],
        ["Brechas", f"{', '.join(N_X)} (ver tabla); RF-04, RF-05, RF-13 y RF-14 sin prueba ejecutada propia; RF-01 con cuentas reales (PEN-10); concurrencia REN-03 (PEN-13); CAL-04 (PEN-14). Acción: incluirlos en la batería del sistema integrado (PEN-11).", FISO]], ["28%", "58%", "14%"]) + '</div>'

    # --- Anexo D
    b += secband("D", "Anexo D · Pendientes, acuerdos y cambios", "Registro de pendientes con responsable y fecha; acuerdos de FUE-10; solicitudes de cambio.")
    b += '<h4>D.1 Registro de pendientes</h4>' + table(["ID y pregunta", "Impacto y bloqueo", "Responsable y fecha", "Estado"],
        [[f"<b>{p[0]}</b> · {p[1]}", f"<b>{p[2]}</b>. {p[3]}", f"{p[4]} · {p[5]}", p[6]] for p in PENDS] +
        [["<b>PEN-01</b> · Prioridad y aceptación", "PC-01, PC-02, PC-06", "—", "Cerrado (FUE-10)"], ["<b>PEN-06</b> · Condiciones comerciales", "Plan de desarrollo", "—", "Cerrado: fuera de alcance (FUE-10)"],
         ["<b>PEN-08</b> · Traslapes y expediente", "RN-18, DAT-01", "—", "Cerrado (FUE-10)"], ["<b>PEN-04, 05, 07, 09</b>", "SRS, método, prototipo, SC-01", "—", "Cerrados en v2"]], ["30%", "42%", "16%", "12%"])
    b += '<h4>D.2 Acuerdos con el cliente (revisión de cierre)</h4>' + kv([["Revisión", f"Hilo de Slack · preguntas del líder Luis Angel Sánchez Aguilar (FUE-09) y respuesta de Miguel Herrera (FUE-10) · registradas el {FECHA} · SRS 0.4 → 1.0"],
        ["Resultado", "<b>Aprobado</b> el alcance y las reglas de la entrega final. Aceptación funcional: pendiente de la revisión de resultados."]])
    b += table(["ID", "Punto", "Decisión", "Requisitos afectados", "Estado"], DECISIONES, ["7%", "15%", "44%", "24%", "10%"])
    b += '<div class="qa"><div class="q"><span class="h">FUE-09 · Preguntas del líder del equipo</span></div><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in Q_LEADER) + '</div></div>'
    b += '<div class="qa"><div class="q"><span class="h">FUE-10 · Respuesta del cliente</span></div><div class="a">' + "".join(f"<p>{x if '<br>' in x else e(x)}</p>" for x in A_CLIENT) + '</div></div>'
    b += '<p class="small">Cliente simulado por el docente en Slack. Una respuesta simulada no es evidencia de investigación con usuarios reales.</p>'
    b += '<h4>D.3 Solicitudes de cambio</h4>' + table(["ID", "Cambio", "Decisión"], [["SC-01 (CAM histórico)", "Regla de 4 horas para paquetes", "Aprobado (FUE-08) · CR-01 a CR-18"], ["FUE-10", "Cierre de decisiones abiertas (no altera reglas aprobadas; las precisa)", "Aprobado · CR-19 a CR-32"]], ["18%", "52%", "30%"]) + '</div>'

    # --- Anexo E
    b += secband("E", "Anexo E · Implementación con LLM", "Decisiones técnicas, incremento autorizado, registro del uso de IA y condición de cierre.")
    b += table(["Decisión", "Contenido", "Estado"], [
        ["DEC-01 · Entorno", "Prototipo: un archivo HTML con JavaScript y almacenamiento del navegador, para validar reglas con el cliente. Sistema: aplicación web con servidor (pendiente de elegir tecnología).", "Prototipo aprobado; servidor pendiente (PEN-03)"],
        ["DEC-02 · Arquitectura", "Reglas de negocio en un solo módulo; validación de permisos y reglas en el servidor; la interfaz solo refleja permisos.", "Propuesta"],
        ["DEC-03 · Contratos", "HTTPS + JSON; clave única por operación; respuestas con el estado resultante (INT-07).", "Propuesta"],
        ["DEC-04 · Persistencia", "Base relacional con restricciones: único (cita válida por consumo), único (paciente, fecha, bloque) en citas activas, suma de pagos ≤ precio; transacciones por operación.", "Propuesta"],
        ["DEC-05 · Operación", "Copia completa nocturna fuera del servidor + registro continuo; restauración autorizada por Administración; prueba de restauración en el periodo de pruebas.", "Aprobada en metas (FUE-08); pendiente de ejecutar"]], ["18%", "60%", "22%"])
    b += kv([["Fuente de verdad", "SRS 1.0 aprobado; Documentacion/CONTEXTO_INTERNO.md; resultados de pruebas."], ["Incremento autorizado", "RF-01 a RF-27; CA-01 a CA-26; RN-01 a RN-28; PER-01 a PER-21."],
             ["Paquete para la LLM", "Este SRS, el glosario, las fichas, datos ficticios del prototipo, pendientes PEN-02/03/10–15. Los ejemplos didácticos de la plantilla no forman parte del alcance."]])
    b += '<h4>E.6 Registro del uso de IA</h4>' + table(["Fecha y herramienta", "Trabajo solicitado", "Revisión humana y resultado"], [
        ["Nov 2026 · herramientas de IA de apoyo", "Organización y redacción de SRS 0.3/0.4, prototipo y pruebas de la v2.", "Revisado por el equipo (ver declaración del 502-B v2)."],
        [f"{FISO} · Claude (Anthropic), en Claude Code", "Diagnóstico de la carpeta, contexto interno, script de pruebas de aceptación " + RANGE_AC + ", redacción del SRS 1.0, informe v3 y cambios v3 a partir de FUE-09/FUE-10 y la plantilla FUE-11.", "Pendiente de revisión del equipo: comprobar los resultados ejecutando el script y validar redacción y decisiones antes de enviar al cliente."]], ["24%", "42%", "34%"])
    b += note("Declaración: se utilizaron herramientas de inteligencia artificial para organizar, redactar y automatizar pruebas. El equipo revisa, modifica y asume la responsabilidad de los requisitos, decisiones y resultados entregados. Las limitaciones pendientes son PEN-02, PEN-03 y PEN-10 a PEN-15.")
    b += '<h4>E.7 Condición para cerrar el incremento</h4><p>Cada requisito incluido tiene código identificable y evidencia de verificación; las pruebas obligatorias se ejecutan en el entorno acordado; el producto se instala con instrucciones; los defectos y pendientes se registran con su impacto; el responsable acepta la entrega. <b>Resultado de la revisión:</b> el prototipo cumple los casos indispensables de reglas (AC-01 a AC-08 y AC-11); el incremento del sistema integrado <b>requiere</b> PEN-03 y PEN-10 a PEN-13 para cerrarse. Responsable: Sánchez Aguilar Luis Angel · ' + FISO + '.</p></div>'

    # --- Anexo F y G
    b += secband("F · G", "Anexos F y G · Cobertura IEEE 830 y revisión final")
    b += table(["Referencia IEEE 830-1998", "Ubicación en este SRS"], [["4.1–4.8 Naturaleza, calidad, evolución, prototipos, diseño", "1, 2, Anexos A, C, D, E"], ["5.1 Introducción", "1.1–1.5"], ["5.2 Descripción general", "2.1–2.6"],
        ["5.3.1 Interfaces · 5.3.2 Funciones", "3.1 · 3.2 y 3.7"], ["5.3.3 Rendimiento · 5.3.4 Datos", "3.3 · 3.4"], ["5.3.5 Restricciones · 5.3.6 Atributos", "3.5 · 3.6 y 3.7"],
        ["5.3.7–5.3.8 Organización", "2.2 (por capacidad)"], ["5.4 Información de apoyo", "Anexos"], ["Anexo B (IEEE/EIA 12207.1)", "No aplica: el curso no exige esa conformidad. Responsable: Sánchez Aguilar Luis Angel."]], ["50%", "50%"])
    b += table(["Criterio de revisión", "Resultado"], [["Correcto: cada obligación tiene fuente", "Cumple (Anexo C)"], ["Sin ambigüedad: límites con valores", "Cumple (240/239 min; $800.00/$800.01)"],
        ["Completo: entradas, salidas, errores, no aplicables justificados", "Cumple"], ["Consistente entre fichas, tablas y prototipo", "Cumple; el prototipo carece de cuentas reales (PEN-10)"],
        ["Priorizado", "Cumple (prioridad y versión en 3.2 y 2.6)"], ["Verificable", "Cumple (CA-01 a CA-26)"], ["Modificable: IDs estables", "Cumple (sin reciclar IDs)"],
        ["Trazable", "Cumple (dos vistas, Anexo C)"], ["Listo para el incremento", "Reglas sí; servidor bloqueado por PEN-03"], ["Listo para entregar", "Sí; ejemplos de la plantilla retirados"]], ["50%", "50%"])
    b += '<p class="small">Revisión del equipo: Sánchez Aguilar Luis Angel, López Osorio Haniel, Martínez Cesar Zaid, Álvarez Olivera Irving Damian · SRS 1.0 · ' + FISO + '.</p></div>'
    return b

# ------------------------------------------------------------------ Informe
def informe_body():
    tot, okc = RES["pasos"], RES["pasos_ok"]
    b = cover("Informe de la entrega final · Pruebas de aceptación, instrucciones de uso y pendientes",
              "Resultados esperados y observados de cada caso acordado con el cliente (FUE-10), contra los requisitos del SRS 1.0.",
              "Minuta de cierre · pruebas de aceptación " + RANGE_AC + " · instrucciones de uso · pendientes y limitaciones con su impacto · SRS 1.0 completo (anexo).",
              f"VERSIÓN 3 · ENTREGA FINAL · {FECHA}")
    b += '<div class="sec"><h1>1. Resumen para el cliente</h1>'
    b += f'<div class="kpi"><div><span class="big">{okc}/{tot}</span><small>pasos de aceptación cumplen lo esperado</small></div><div><span class="big">{sum(1 for c in RES["casos"] if c["ok"] and not c.get("parcial"))}/{len(RES["casos"])}</span><small>casos cumplen por completo</small></div><div><span class="big">{sum(1 for c in RES["casos"] if c.get("parcial"))}</span><small>casos parciales (AC-09 inicio de sesión; AC-10 RF-24 con doble de prueba)</small></div><div><span class="big">{len(PENDS)}</span><small>pendientes abiertos con impacto registrado</small></div></div>'
    b += table(["Aspecto", "Estado"], [
        ["Versión probada", f"{RES['version_probada']} · archivo <span class='mono'>{RES['archivo']}</span> · sin cambios de código en la v3."],
        ["Fecha y entorno", f"Ejecutado {RES['ejecutado'].replace('T', ' ')} · {RES['navegador']} · reloj del prototipo fijado en {RES['reloj_fijo']} para repetir los resultados."],
        ["Escenario obligatorio", "Cumple en el prototipo: perfil → paciente → paquete y abonos → cita → atención (AC-01) o cancelación (AC-02), con el efecto en paquete, saldo e historial."],
        ["Casos indispensables", "Exactamente 4 h (AC-03) · menos de 4 h con un solo descuento (AC-04) · reprogramación tardía (AC-05) · reversión por Administración (AC-06): <b>cumplen</b>. RF-24 (AC-10): <b>parcial</b>, recupera cita, descuento y saldo con un doble de prueba; falta la prueba en servidor."],
        ["Reglas de FUE-10", "Sin citas traslapadas (AC-08) y bloqueo de abonos mayores al saldo (AC-01): <b>cumplen</b>."],
        ["Lo que no se cumple", "Inicio de sesión con cuenta individual: el prototipo usa perfiles de demostración (PEN-10)."],
        ["Decisión que pedimos", "Indicar qué casos da por aceptados y cuáles quedan pendientes (sección 8)."]], ["22%", "78%"])
    b += note("Material educativo con cliente simulado y datos ficticios. Las pruebas se ejecutaron sobre el prototipo funcional: no hay servidor, cuentas reales ni datos compartidos entre equipos. Así se indica en cada caso y en los pendientes.", "warn") + '</div>'

    b += secband("2", "Minuta de cierre · preguntas y respuesta del cliente", "FUE-09 y FUE-10, transcritas sin cambios, y su registro en el SRS 1.0.")
    b += '<div class="qa"><div class="q"><span class="h">FUE-09 · Pregunta del líder del equipo (Luis Angel Sánchez Aguilar)</span></div><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in Q_LEADER) + '</div></div>'
    b += '<div class="qa"><div class="q"><span class="h">FUE-10 · Respuesta del cliente (Miguel Herrera)</span></div><div class="a">' + "".join(f"<p>{x if '<br>' in x else e(x)}</p>" for x in A_CLIENT) + '</div></div>'
    b += '<h3>Decisiones registradas</h3>' + table(["ID", "Punto", "Decisión", "Dónde queda en el SRS 1.0", "Estado"], DECISIONES, ["7%", "15%", "44%", "24%", "10%"]) + '</div>'

    b += secband("3", "Versión probada y método", "Qué se probó, cómo y con qué datos.")
    b += table(["Elemento", "Detalle"], [
        ["Producto", f"{RES['version_probada']}. Se abre en el navegador, sin instalación; guarda los datos en el propio navegador."],
        ["Script de aceptación", "<span class='mono'>Pruebas/PruebasAceptacion/pruebas_aceptacion_v3.py</span>: opera la aplicación como lo haría el personal (formularios, perfiles y reloj de demostración) y lee el estado después de cada paso."],
        ["Datos", "Datos ficticios del prototipo (Lucía Mendoza, Roberto Cruz, Valeria Santos, Daniel Ortega) y dos pacientes creados en la prueba (Mariana Prueba Final, Tomás Prueba Cancelación)."],
        ["Qué se mide en cada paso", "Sesiones adquiridas, utilizadas, comprometidas y libres de la compra; pagado y saldo; movimientos nuevos del historial (fecha, responsable, operación y detalle)."],
        ["Criterio de resultado", "Cumple: el observado coincide con el esperado del SRS. No cumple: difiere o la función no existe. Parcial: el caso se cumple con una limitación declarada."],
        ["Pruebas previas", "Batería del prototipo v2.2: 48 de 48 casos (PF-01 a PF-33, PI-01 a PI-15), en Pruebas/PruebasFasePrototipo."]], ["24%", "76%"]) + '</div>'

    # --- 4 resultados
    b += secband("4", "Pruebas de aceptación contra los requerimientos", "Escenarios principales acordados, desde el inicio hasta un resultado verificable, con roles y reglas.")
    sum_rows = []
    for cse in RES["casos"]:
        st = PAR if cse.get("parcial") else (OK if cse["ok"] else KO)
        sum_rows.append([f"<b>{cse['id']}</b>", cse["titulo"], cse["roles"], cse["requisitos"], f'{sum(s["ok"] for s in cse["pasos"])}/{len(cse["pasos"])}', st])
    b += table(["Caso", "Escenario", "Roles", "Requisitos", "Pasos", "Resultado"], sum_rows, ["6%", "34%", "13%", "29%", "7%", "11%"])
    b += '<h3>Cobertura de lo que pidió el cliente</h3>' + table(["Lo que pidió (FUE-10)", "Caso", "Criterio", "Resultado"], [
        ["Caso completo desde el perfil hasta la atención", "AC-01", "RF-01, RF-02, RF-06, RF-10, RF-15–RF-17", OK],
        ["Caso completo hasta la cancelación", "AC-02", "RF-08, RF-25–RF-27", OK],
        ["Cancelación exactamente 4 h antes conserva la sesión", "AC-03", "CA-16 · CP-16", OK],
        ["Cancelación con menos de 4 h descuenta una sola sesión", "AC-04", "CA-17, CA-20 · CP-17, CP-20", OK],
        ["Reprogramación tardía", "AC-05", "CA-24 · CP-23", OK],
        ["Reversión autorizada por Administración", "AC-06", "CA-22 · CP-22, CP-25", OK],
        ["Prueba de RF-24 (cita, descuento y saldo recuperados; ≤ 4 h hábiles)", "AC-10", "CA-23 · CP-26", PAR + " doble de prueba"],
        ["Sin citas traslapadas del paciente", "AC-08", "CA-26 · CP-27", OK],
        ["Bloquear abonos mayores al saldo pendiente", "AC-01 (paso 5)", "CA-10 · RN-28", OK],
        ["Cada persona con su propia cuenta, también en la tableta", "AC-09", "RF-01 · PER-01", KO + " PEN-10"],
        ["Criterios complementarios: duplicados, compra más antigua, corrección de pagos", "AC-11", "CA-07, CA-08, CA-11", OK]], ["42%", "14%", "26%", "18%"])
    for cse in RES["casos"]:
        st = PAR if cse.get("parcial") else (OK if cse["ok"] else KO)
        b += f'<h3 style="break-before:auto">{cse["id"]} · {e(cse["titulo"])} {st}</h3><p class="small"><b>Requisitos:</b> {e(cse["requisitos"])} · <b>Roles:</b> {e(cse["roles"])} · <b>Objetivo:</b> {e(cse["objetivo"])}</p>'
        rows = []
        for i, s in enumerate(cse["pasos"], 1):
            delta = ""
            if s.get("antes") and s.get("despues") and "adquiridas" in (s["antes"] or {}):
                a, d = s["antes"], s["despues"]
                delta = f'<br><span class="small"><b>Paquete:</b> utilizadas {a["utilizadas"]}→{d["utilizadas"]}, comprometidas {a["comprometidas"]}→{d["comprometidas"]}, libres {a["libres"]}→{d["libres"]} · <b>Saldo:</b> ${a["saldo"]:,.2f}→${d["saldo"]:,.2f}</span>'
            hist = ""
            if s.get("historial"):
                hist = '<br><span class="small"><b>Historial:</b> ' + " | ".join(f'{e(h["fecha"].replace("T", " "))} · {e(h["responsable"])} · {e(h["operacion"])}' for h in s["historial"]) + '</span>'
            rows.append([str(i), e(s["accion"]), e(s["rol"]), e(s["regla"]), e(s["esperado"]), e(human(s["observado"])) + delta + hist, OK if s["ok"] else KO])
        b += table(["#", "Paso", "Rol", "Regla", "Esperado", "Observado (paquete · saldo · historial)", "Res."], rows, ["3%", "15%", "8%", "10%", "20%", "36%", "8%"], cls="step")
        if cse.get("nota"):
            b += note("<b>Alcance de este caso:</b> " + e(cse["nota"]), "warn")
    b += '<h3>Evidencia visual</h3>'
    shots = [("ac01_6_atencion", "AC-01 · Atención confirmada por la terapeuta: cita completada y consumo «atención»."),
             ("ac03_exactamente_4h", "AC-03 · Cancelación con exactamente 4 h: sin descuento."),
             ("ac04_tres_59", "AC-04 · Cancelación con 3 h 59 min: descuento «cancelación tardía»."),
             ("ac05_reprogramacion_tardia", "AC-05 · Reprogramación tardía a petición del paciente."),
             ("ac06_reversion", "AC-06 · Reversión del descuento por Administración."),
             ("ac08_traslape", "AC-08 · Rechazo de una cita traslapada del mismo paciente.")]
    for i in range(0, len(shots), 2):
        b += '<div class="cols">' + "".join(fig(ACC / "capturas" / f"{n}.png", c) for n, c in shots[i:i + 2] if (ACC / "capturas" / f"{n}.png").exists()) + '</div>'
    b += '</div>'

    # --- 5 roles y reglas
    b += secband("5", "Roles y reglas demostrados", "Qué hizo cada perfil y qué regla quedó comprobada.")
    b += table(["Perfil", "Qué hizo en las pruebas", "Qué no pudo hacer (rechazos comprobados)"], [
        ["Recepción (Elena)", "Registró pacientes (incluido un posible duplicado, AC-11), adquisiciones, abonos, citas, llegadas, cancelaciones a tiempo y tardías, reprogramaciones e inasistencias (AC-01 a AC-05, AC-07).", "Abono mayor al saldo, incluido $800.01 (AC-01); cita con adeudo sin autorización (AC-02); cita traslapada (AC-08); revertir un descuento (AC-06)."],
        ["Terapeuta (Ana)", "Consultó su agenda y confirmó su atención; no vio importes (AC-01).", "Confirmar la cita de otro terapeuta; confirmar dos veces (AC-01); registrar compras (AC-09)."],
        ["Administración (Miguel)", "Autorizó un adeudo (AC-02), registró una cancelación del centro (AC-07), revirtió un descuento (AC-06) y corrigió un pago con motivo (AC-11).", "—"]], ["18%", "46%", "36%"])
    b += table(["Regla", "Comprobación observada"], [
        ["RN-20 regla de 4 horas", "240 min conserva (AC-03); 239 min descuenta (AC-04); 180 min descuenta (AC-02)."],
        ["RN-21 un solo descuento", "Segundo descuento rechazado con «Esta cita ya generó un descuento» (AC-04)."],
        ["RN-26 reprogramación tardía", "Paciente: original −1 y nueva reservada; centro: sin descuento (AC-05)."],
        ["RN-25 reversión", "Solo Administración; consumo original conservado como revertido con quién, cuándo y por qué (AC-06)."],
        ["RN-18 sin traslapes", "Rechazo aunque cambien terapeuta y espacio (AC-08)."],
        ["RN-28 sobrepagos", "Con saldo $800 se bloquean $900 y $800.01; se acepta $800 (AC-01)."],
        ["RN-07, RN-22", "Inasistencia en paquete −1; cancelación del centro sin descuento y contacto pendiente (AC-07)."],
        ["RN-15 adeudo", "Recepción no reserva con adeudo; Administración autoriza con motivo (AC-02)."]], ["26%", "74%"]) + '</div>'

    # --- 6 instrucciones de uso
    b += secband("6", "Instrucciones de uso", "Cómo abrir la aplicación, qué hace cada perfil y cómo repetir cada caso.")
    b += '<h3>6.1 Abrir la aplicación</h3><ol><li>Abrir <span class="mono">Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html</span> con Google Chrome o Microsoft Edge (también disponible en línea: tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2). No requiere instalación.</li><li>Elegir el perfil en la lista de la esquina superior derecha: <b>Administración · Miguel</b>, <b>Recepción · Elena</b> o <b>Terapeuta · Ana</b>. En el prototipo no hay contraseña (PEN-10).</li><li>Usar el <b>reloj de demostración</b> (Reglas y equipo) para fijar la hora y probar los límites de 4 horas.</li><li>«Reiniciar demostración» restaura los datos ficticios iniciales. Los datos se guardan en el navegador del equipo; otro equipo no los ve (PEN-13).</li></ol>'
    b += '<h3>6.2 Qué hace cada perfil</h3>' + table(["Perfil", "Menú", "Tareas"], [
        ["Recepción", "Agenda, Pacientes, Paquetes y pagos, Movimientos, Reglas y equipo", "Registrar pacientes, adquisiciones, abonos, citas, llegadas, cancelaciones (indicando quién canceló y la hora del aviso), reprogramaciones e inasistencias."],
        ["Terapeuta", "Agenda, Reglas y equipo", "Ver su agenda y confirmar sus atenciones al terminar los 50 minutos."],
        ["Administración", "Todo el menú", "Lo de recepción, más bloqueos, precios, autorizar adeudos, corregir pagos y consumos y revertir descuentos."]], ["16%", "34%", "50%"])
    b += '<h3>6.3 Recorrido del caso completo (AC-01)</h3><ol><li>Perfil Recepción → <b>Pacientes</b> → «Registrar paciente»: nombre, nacimiento y teléfono → Registrar.</li><li><b>Paquetes y pagos</b> → «Registrar adquisición»: paciente y «Paquete de 5 sesiones» → la compra queda con 5 libres y saldo $1,800.</li><li>En la compra → «Registrar abono»: $1,000 en efectivo → saldo $800. Un importe mayor al saldo no se acepta.</li><li><b>Agenda</b> → «Nueva cita»: paciente, fecha, bloque, terapeuta y espacio → la compra muestra 1 comprometida y 4 libres.</li><li>A la hora de la cita, en el detalle de la cita → «Registrar llegada».</li><li>Perfil Terapeuta → al terminar los 50 min → «Confirmar atención» → 1 utilizada, consumo «atención».</li><li><b>Movimientos</b> muestra cada operación con fecha, responsable y detalle.</li></ol>'
    b += '<h3>6.4 Cancelar, reprogramar y revertir</h3><ul><li><b>Cancelar:</b> detalle de la cita → «Cancelar» → elegir quién cancela (paciente o centro), la hora en que avisó y el motivo. La vista previa muestra «A tiempo», «Cancelación tardía» o «Canceló el centro» y las sesiones resultantes antes de confirmar.</li><li><b>Reprogramar:</b> detalle de la cita → «Reprogramar» → nueva fecha y bloque, quién solicita el cambio y la hora del aviso; la vista previa indica si habrá descuento.</li><li><b>Inasistencia:</b> después de los 50 min sin llegada → «Registrar inasistencia» con motivo.</li><li><b>Revertir un descuento:</b> perfil Administración → detalle de la cita o de la compra → «Revertir descuento» con motivo.</li></ul>'
    b += '<h3>6.5 Repetir las pruebas</h3><p>Requisitos: Python 3.10 o posterior, Google Chrome y <span class="mono">pip install playwright pymupdf pillow</span>.</p><p class="mono">cd Pruebas/PruebasAceptacion<br>python pruebas_aceptacion_v3.py<br>cd ../../Herramientas<br>python build_v3.py</p><p>El script imprime PASA o FALLA por paso y escribe <span class="mono">resultados_aceptacion_v3.json</span>, las capturas y el respaldo usado en AC-10.</p></div>'

    # --- 7 pendientes
    b += secband("7", "Registro de pendientes y limitaciones", "Para cada uno: requerimiento o proceso afectado e impacto para el cliente.")
    b += table(["ID", "Pendiente", "Requerimiento o proceso afectado", "Impacto para el cliente", "Responsable · fecha", "Estado"],
               [[f"<b>{p[0]}</b>", p[1], p[2], p[3], f"{p[4]} · {p[5]}", p[6]] for p in PENDS], ["7%", "22%", "18%", "31%", "13%", "9%"])
    b += '<h3>Limitaciones aceptadas o conocidas</h3>' + table(["ID", "Limitación", "Requerimiento o proceso afectado", "Impacto para el cliente", "Estado"],
               [[f"<b>{l[0]}</b>", l[1], l[2], l[3], l[4]] for l in LIMS], ["8%", "24%", "22%", "36%", "10%"])
    b += '<h3>Pendientes cerrados en esta versión</h3>' + table(["ID", "Cierre"], [["PEN-01", "Criterio de aceptación y forma de revisión definidos (FUE-10, DC-01 y DC-08)."], ["PEN-06", "Anticipo y pagos por etapas fuera de alcance (DC-07)."], ["PEN-08", "Traslapes prohibidos y expediente fuera (DC-03, DC-04)."], ["PC-07, PC-08, PC-09", "Equipos, expediente y sobrepagos/devoluciones resueltos (DC-02, DC-04 a DC-06)."]], ["18%", "82%"])
    b += '<h3>Observaciones de la prueba</h3>' + table(["ID", "Observación", "Requerimiento afectado", "Impacto para el cliente", "Estado"], [["<b>OBS-01</b>", "Al intentar confirmar dos veces la misma atención, el prototipo responde «Recepción debe registrar la llegada antes de confirmar la atención» en lugar de indicar el estado actual («La cita ya está completada»).", "RF-10, ERR-10", "La regla se cumple (sigue un solo consumo), pero el mensaje puede confundir al personal. Defecto menor de texto; se corregirá en el sistema integrado.", "Abierto · Martínez Cesar Zaid · 2027-01-29 (propuesta)"]], ["8%", "34%", "14%", "30%", "14%"])
    b += note("No se identificaron defectos en las reglas de negocio probadas (solo el defecto menor de mensaje OBS-01). Los pendientes corresponden a funciones que requieren el servidor (cuentas, datos compartidos, respaldo real, concurrencia) y a dos decisiones del cliente (PC-04, PC-05).", "ok") + '</div>'

    # --- 8 mensaje
    b += secband("8", "Mensaje propuesto para el hilo del cliente", "Para que el cliente indique qué acepta y qué queda pendiente.")
    b += '<div class="quote"><p>Hola, Miguel. Compartimos los resultados de la entrega final de Rehabilita Agenda.</p>'
    b += f'<p><b>Versión probada:</b> {RES["version_probada"]}, el {RES["ejecutado"][:10]}, con el reloj de la aplicación fijado en el {RES["reloj_fijo"]}. {okc} de {tot} pasos dieron el resultado esperado.</p>'
    b += '<p><b>Cumplen:</b> caso completo con atención (AC-01) y con cancelación (AC-02); cancelación exactamente 4 h antes, sin descuento (AC-03); cancelación con 3 h 59 min, un solo descuento (AC-04); reprogramación tardía, con descuento si la pide el paciente y sin descuento si la pide el centro (AC-05); reversión solo por Administración, con motivo e historial (AC-06); citas traslapadas rechazadas (AC-08) y abonos mayores al saldo bloqueados (AC-01).</p>'
    b += '<p><b>Parcial:</b> RF-24. Con una copia de los datos recuperamos la cita, el descuento y el saldo exactamente como estaban (AC-10), pero todavía no tenemos el servidor para medir las 4 horas hábiles.</p>'
    b += '<p><b>No cumple:</b> el inicio de sesión con cuenta individual. El prototipo usa tres perfiles de demostración sin contraseña (PEN-10).</p>'
    b += '<p>En el informe están el resultado esperado y el observado de cada paso, con lo que cambió en el paquete, el saldo y el historial, y los pendientes con su impacto. ¿Nos indicas qué casos das por aceptados y cuáles quedan pendientes?</p></div>'
    b += table(["Caso", "Aceptado por el cliente", "Pendiente", "Observaciones del cliente"], [[c["id"], "☐", "☐", ""] for c in RES["casos"]], ["12%", "20%", "16%", "52%"])
    b += '<p class="small">Declaración: se usaron herramientas de inteligencia artificial para organizar, redactar y automatizar pruebas; el equipo revisa y asume la responsabilidad del contenido. Sánchez Aguilar Luis Angel, líder del equipo 2 · Grupo 502-B · ' + FECHA + '.</p>'
    b += '<div class="sec"><h1>Anexo · SRS 1.0 completo</h1><p>Las páginas siguientes reproducen el SRS 1.0 (<span class="mono">SRS_502_B_v3.pdf</span>).</p></div></div>'
    return b

# ------------------------------------------------------------------ Cambios
CR = [
 ["CR-19", "FUE-10 punto 1", "Criterio de aceptación general (CP-01 a CP-26 sin defectos críticos).", "Criterio de la entrega con escenario completo, casos indispensables, defectos tolerados/no tolerados y responsable.", "Anexo A · CA-16, 17, 20, 22, 23, 24"],
 ["CR-20", "FUE-10 punto 2", "Equipos confirmados en P19; cuentas individuales sin precisar en la tableta.", "Dos computadoras y tableta; cada persona con su cuenta también en la tableta.", "2.1, 2.3, RF-01, PER-01"],
 ["CR-21", "FUE-10 punto 3", "RN-18 y SUP-01 como supuesto (PEN-08).", "RN-18 confirmada: sin traslapes aunque cambien terapeuta o espacio. Nuevos CA-26 y CP-27.", "RN-18, RF-06, DAT-06, ERR-03, CA-26, CP-27"],
 ["CR-22", "FUE-10 punto 3", "Expediente fuera como supuesto (SUP-02, PC-08).", "Exclusión confirmada; nueva RES-12.", "1.2, 2.4, 2.6, DAT-01"],
 ["CR-23", "FUE-10 punto 4", "RF-17 con «devolución pendiente (PC-09)».", "RN-28: abono > saldo pendiente se bloquea; RF-17 precisado con límites.", "RF-17, RN-28, ERR-06, DAT-08, CA-10"],
 ["CR-24", "FUE-10 punto 4", "Devoluciones sin decidir.", "Devoluciones de dinero autorizadas por Administración, fuera del sistema (RES-11); la reversión de descuento sí se registra.", "RF-20, RES-11, RN-25"],
 ["CR-25", "FUE-10 punto 5", "Condiciones comerciales sin confirmar (PEN-06).", "Anticipo y pagos por etapas fuera (RES-10); se mantienen abonos y saldo.", "1.2, 2.4, 2.6, RF-15"],
 ["CR-26", "FUE-10 cierre", "RF-24 aprobado con verificación pendiente.", "La prueba debe recuperar cita, descuento y saldo y medir el tiempo; doble de prueba ejecutado (AC-10).", "RF-24, CA-23, CP-26, VER-04"],
 ["CR-27", "FUE-11 (plantilla)", "Fichas parciales de RF.", "Fichas completas de RF-06, RF-08, RF-17 y RF-20 con concurrencia y repetición.", "3.2"],
 ["CR-28", "FUE-11 (plantilla)", "Matriz de permisos sin decisiones de acceso.", "Regla por defecto, roles múltiples, propiedad, inactivos, sesiones, campos, acceso directo y auditoría.", "3.7.1"],
 ["CR-29", "FUE-11 (plantilla)", "Tabla de transiciones sin reglas generales.", "Transiciones no enumeradas, concurrencia, repetición y cambios automáticos; ficha de ERR-08.", "3.7.2, 3.7.3"],
 ["CR-30", "FUE-11 (plantilla)", "Trazabilidad en una vista.", "Dos vistas (origen e implementación) y cobertura de especificación y ejecución.", "Anexo C"],
 ["CR-31", "FUE-11 (plantilla)", "Pendientes sin responsable ni fecha; anexo E ausente.", "PEN con requisito, impacto, responsable y fecha; nuevos PEN-10 a PEN-15; DEC-01 a DEC-05; registro de IA y condición de cierre.", "Anexos D y E"],
 ["CR-32", "Equipo", "Metadatos SRS 0.4 · v2.", "SRS 1.0; FUE-09 a FUE-11; historial y aprobación de la línea base; verificación contra la plantilla.", "Portada, 1.4, 1.5"],
]

def cambios_body():
    b = cover("Cambios realizados · Versión 3 (entrega final)", "Cambios CR-19 a CR-32 derivados de la respuesta del cliente (FUE-10) y de la alineación con la plantilla mejorada (FUE-11).",
              "Resumen · lista de cambios con antes y después · requisitos afectados · estado de aprobación.", f"VERSIÓN 3 · SRS 1.0 · {FECHA}")
    b += '<div class="sec"><h1>1. Resumen</h1>' + table(["Aspecto", "Detalle"], [
        ["Origen", "Preguntas de cierre del líder (FUE-09) y respuesta del cliente (FUE-10): «Confirmo los cinco puntos». Plantilla SRS con guía LLM (FUE-11)."],
        ["Qué cambia", "Se cierran decisiones abiertas (PC-07, PC-08, PC-09, PEN-01, PEN-06, PEN-08) y se completa el SRS según la plantilla. No cambia ninguna regla aprobada en la v2."],
        ["Código", "Sin cambios en el prototipo v2.2: ya rechazaba citas traslapadas del paciente y abonos mayores al saldo; se comprobó en AC-08 y AC-01."],
        ["Pruebas", "Nuevas pruebas de aceptación " + RANGE_AC + " (Pruebas/PruebasAceptacion)."],
        ["Esfuerzo", "Documentación y pruebas; sin efecto en el plan de 10.5 semanas."]], ["20%", "80%"])
    b += '<h1>2. Lista de cambios</h1>' + table(["ID", "Origen", "Antes (v2)", "Después (v3)", "IDs y secciones"], CR, ["7%", "12%", "26%", "35%", "20%"])
    b += '<h1>3. Estado de aprobación</h1>' + table(["Cambios", "Tipo", "Estado"], [["CR-19 a CR-26", "Decisiones del cliente", tag(C) + " Aprobados en FUE-10"], ["CR-27 a CR-32", "Alineación documental del equipo con la plantilla", "No cambian obligaciones; informativos para el cliente"]], ["24%", "44%", "32%"])
    b += '<h1>4. Pendientes que no cambian</h1><p>PC-04 (matriz completa de permisos y cuentas de personal que deja el centro) y PC-05 (conservación de datos) siguen abiertos en PEN-02; no se cerraron porque el cliente no los respondió en FUE-10.</p></div>'
    return b

def merge(main_pdf, annex_pdf):
    import fitz
    a = fitz.open(main_pdf); b_ = fitz.open(annex_pdf)
    a.insert_pdf(b_); tmp = str(main_pdf) + ".tmp"; a.save(tmp); a.close(); b_.close()
    Path(tmp).replace(main_pdf)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    srs_pdf = OUT / "SRS_502_B_v3.pdf"; inf_pdf = OUT / "Informe_Version3_Rehabilita_Agenda.pdf"; cam_pdf = OUT / "Cambios_realizados_v3.pdf"
    render_pdf([
        (page_html("SRS 1.0 · Rehabilita Agenda", srs_body(), EXTRA), srs_pdf, "REHABILITA AGENDA · SRS 1.0", f"Versión 3 · entrega final · {FECHA}", "Especificación de requisitos de software · IEEE 830 adaptada (plantilla con guía LLM)", False),
        (page_html("Informe versión 3 · Rehabilita Agenda", informe_body(), EXTRA), inf_pdf, "REHABILITA AGENDA · Informe de la entrega final", f"Versión 3 · {FECHA}", "Pruebas de aceptación, instrucciones de uso y pendientes", False),
        (page_html("Cambios realizados v3 · Rehabilita Agenda", cambios_body(), EXTRA), cam_pdf, "REHABILITA AGENDA · Cambios realizados", f"Versión 3 · {FECHA}", "Cambios CR-19 a CR-32", False),
    ])
    merge(inf_pdf, srs_pdf)
    print("Informe con SRS anexo:", inf_pdf)
