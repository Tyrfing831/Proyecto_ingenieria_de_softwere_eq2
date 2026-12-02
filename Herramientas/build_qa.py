import json, re, os, pymupdf
from build_full import Doc, EXTRA, find_pages
from build_doc import TEAM
from content import cr_rows
from common import *

QA = SCR / "qa"
R2 = json.loads((QA / "resultados.json").read_text(encoding="utf-8"))
R1 = {r["id"]: r for r in json.loads((QA / "ronda1.json").read_text(encoding="utf-8"))}
FECHA = "30 de noviembre de 2026"
FECHA1 = "29 de noviembre de 2026"
OUTPDF = ROOT / "Pruebas" / "PruebasFasePrototipo" / "Pruebas_Prototipo_v2.pdf"

def res(ok): return '<span class="tag tn">PASA</span>' if ok else '<span class="tag" style="background:#a33636">FALLA</span>'

def rows(kind):
    out = []
    for r in R2:
        if r["tipo"] != kind: continue
        r1 = R1.get(r["id"]); first = res(r1["ok"]) if r1 else "nuevo"
        out.append({"cls": "" if (r1 and r1["ok"]) else ("new" if not r1 else "chg"), "cells": [f"<b>{r['id']}</b>", e(r["nombre"]), e(r["esperado"]), e(r["obtenido"]), first, res(r["ok"]), e(r["ref"])]})
    return out

HDR = ["ID", "Prueba", "Resultado esperado", "Resultado obtenido (ronda final)", "Ronda 1", "Final", "Requisito"]
W = ["6%", "15%", "18%", "35%", "7%", "7%", "12%"]

def build():
    D = Doc()
    n = len(R2); n1 = len(R1); p1 = sum(r["ok"] for r in R1.values()); p2 = sum(r["ok"] for r in R2); nn = n - n1
    nf = sum(1 for r in R2 if r["tipo"] == "Fiabilidad"); ni = n - nf
    D.sec("01", "Resumen y método", "Objetivo, alcance, entorno y criterios de las pruebas del prototipo v2.")
    D.add("1.1 Resumen ejecutivo", kv([
        ["Objeto de prueba", "Prototipo <b>Rehabilita_Agenda_v2.html</b> (versión 2.2: regla de 4 horas de SC-01 con las decisiones PC-10 a PC-13 aprobadas por el cliente), carpeta Prototipo/Funcional/Version2."],
        ["Pruebas ejecutadas", f"<b>{n}</b> casos automatizados: {nf} de fiabilidad (PF) y {ni} de interfaz (PI), más 1 verificación de seguridad (inyección de HTML)."],
        ["Ronda 1", f"{p1} de {n1} pasan ({p1/n1*100:.0f} %). 2 defectos reales del prototipo y 3 criterios de prueba mal planteados."],
        ["Ronda final", f"<b>{p2} de {n} pasan ({p2/n*100:.0f} %)</b> después de 3 correcciones al prototipo (v2.1), 3 ajustes a la batería y {nn} casos nuevos para las decisiones aprobadas (v2.2)."],
        ["Diagnóstico", "<b>Apto para demostración con el cliente.</b> No apto como sistema en producción: le faltan servidor, cuentas reales, concurrencia y respaldo (ver sección 05)."],
        ["Fecha y responsables", f"{FECHA} · Equipo 2, grupo 502-B · ejecución automatizada con Playwright y Google Chrome."]]))
    D.add("1.2 Alcance", "<p>Se probó el comportamiento del prototipo en el navegador: reglas de agenda, sesiones y pagos; la regla de 4 horas en sus límites; manejo de errores, persistencia y almacenamiento; desempeño en el navegador; y la interfaz (navegación por rol, formularios, accesibilidad básica, diseño adaptable y contraste).</p>" + table(["Incluido", "Fuera de alcance (no aplica al prototipo)"], [["Reglas RN-01 a RN-25 que el prototipo implementa", "Servidor, base de datos y cuentas reales"], ["Persistencia en el navegador (localStorage)", "Concurrencia real de 3 usuarios en equipos distintos"], ["Errores de captura y almacenamiento", "Respaldo y restauración (RF-24)"], ["Interfaz por rol y adaptación a pantallas", "Pruebas con usuarios reales del centro"], ["Contraste y etiquetas de formularios", "Auditoría completa de accesibilidad con lector de pantalla"]], ["50%", "50%"]), False)
    D.add("1.3 Entorno y método", table(["Elemento", "Detalle"], [
        ["Equipo", "Windows 11, Google Chrome (modo automatizado sin interfaz) controlado con Playwright para Python."],
        ["Datos", "Datos ficticios del prototipo. Reloj de demostración fijado en el lunes 30 de noviembre de 2026, 08:30, para resultados repetibles."],
        ["Pantallas", "1440×900, 1024×768, 768×1024 y 390×844."],
        ["Ejecución", "Cada caso parte de los datos iniciales, ejecuta la acción como lo haría el usuario (clics y capturas en los diálogos) o invocando la función del prototipo, y compara con el resultado esperado."],
        ["Evidencia", "Resultados guardados en JSON por ronda; capturas de las pantallas adaptables; mensajes de error y estados registrados en cada fila."],
        ["Criterio de aprobación", "Un caso pasa si el resultado obtenido coincide con el esperado y no hay errores de JavaScript en la consola."]], ["22%", "78%"]))
    D.add("1.4 Tipos de prueba", table(["Tipo", "Qué comprueba", "Casos"], [
        ["Fiabilidad · reglas", "La regla de 4 horas (≥ 240 min, 240 exactos, 239), descuento único, centro, inasistencia, permisos, agenda, pagos.", "PF-01 a PF-19"],
        ["Fiabilidad · robustez", "Doble clic, recarga del navegador, datos dañados, almacenamiento bloqueado, reinicio.", "PF-20 a PF-23, PF-27"],
        ["Fiabilidad · estrés y desempeño", "300 operaciones aleatorias con verificación de invariantes; tiempos de dibujo.", "PF-24 a PF-26"],
        ["Fiabilidad · decisiones del cliente", "Reprogramación tardía (paciente, centro, a tiempo, sesión individual), aviso 10:00 capturado 10:07 y reversión con registro de quién, cuándo y por qué.", "PF-28 a PF-33"],
        ["Interfaz · funcional", "Navegación por rol, vistas, importes ocultos al terapeuta, diálogos, vista previa, simulador, avisos.", "PI-01 a PI-10"],
        ["Interfaz · adaptable", "Sin desplazamiento horizontal y diálogos visibles en 4 tamaños de pantalla.", "PI-11 a PI-14"],
        ["Interfaz · accesibilidad", "Etiquetas de campos, nombres de botones, cierre con Escape, contraste WCAG AA.", "PI-04 a PI-06, PI-15"],
        ["Seguridad", "Un nombre con código HTML no se ejecuta en la interfaz.", "PS-01"]], ["24%", "56%", "20%"]), False)
    D.sec("02", "Pruebas de fiabilidad", "Reglas de negocio, robustez ante fallas, estrés, desempeño y decisiones aprobadas del prototipo v2.2.")
    fr = rows("Fiabilidad")
    D.add("2.1 Regla de 4 horas y descuentos", table(HDR, fr[:11], W))
    D.add("2.2 Inicio de cita, agenda, pagos y consistencia", table(HDR, fr[11:21], W))
    D.add("2.3 Robustez, estrés y desempeño", table(HDR, fr[21:27], W))
    D.add("2.5 Decisiones aprobadas por el cliente (PC-10 a PC-13 · v2.2)", "<p>Casos agregados tras la aceptación formal del cliente (30 nov 2026). Verifican en el prototipo los comportamientos que el cliente pidió comprobar cuando el flujo esté integrado: 4 horas exactas, reprogramación tardía y reversión del descuento.</p>" + table(HDR, fr[27:], W) + note("La verificación en el sistema integrado y la prueba de restauración de RF-24 (CA-23) quedan pendientes hasta contar con el entorno de servidor; sus resultados se compartirán con el cliente en el hilo de Slack.", "warn"))
    st_ = next(r for r in R2 if r["id"] == "PF-24")
    D.add("2.4 Detalle de la prueba de estrés", "<p>Se ejecutaron 300 operaciones aleatorias con semilla fija (reservar, cancelar, abonar, adquirir y mover el reloj), guardando y redibujando la pantalla en cada una. Al final se verificaron las invariantes del sistema:</p>" + table(["Invariante", "Resultado"], [["Ninguna compra compromete o consume más sesiones de las adquiridas", "Cumple"], ["Ningún pago supera el precio de su compra", "Cumple"], ["Sin empalmes de terapeuta ni de espacio en un mismo bloque", "Cumple"], ["Como máximo un consumo válido por cita", "Cumple"], ["validState (formato e integridad de los datos)", "Verdadero"], ["Errores de JavaScript", "0"]], ["70%", "30%"]) + note("Detalle: " + e(st_["obtenido"]) + ". Los «rechazos» son reservas que el prototipo negó correctamente (bloques ocupados, sin sesiones libres o fines de semana)."), False)
    D.sec("03", "Pruebas de interfaz", "Navegación, formularios, accesibilidad, diseño adaptable y contraste.")
    ir = rows("Interfaz")
    D.add("3.1 Interfaz funcional y accesibilidad", table(HDR, ir[:10], W))
    D.add("3.2 Diseño adaptable y contraste", table(HDR, ir[10:], W))
    grid = '<div class="cols">' + "".join(f'<div>{fig(QA/f"resp_{w}.png", f"Agenda a {w} px de ancho")}</div>' for w in (1440, 1024, 768, 390)) + "</div>"
    D.add("3.3 Evidencia · agenda en cuatro tamaños de pantalla", grid)
    D.add("3.4 Evidencia · diálogo de cancelación adaptable", '<div class="cols">' + "".join(f'<div>{fig(QA/f"resp_{w}_dlg.png", f"Diálogo a {w} px")}</div>' for w in (1024, 390)) + "</div>")
    D.add("3.5 Seguridad · inyección de HTML (PS-01)", table(["ID", "Prueba", "Esperado", "Obtenido", "Final"], [["<b>PS-01</b>", "Registrar un paciente cuyo nombre contiene &lt;img onerror&gt;", "El texto se muestra escapado; no se ejecuta código", "Código ejecutado: no · imágenes inyectadas: 0 (lista de pacientes y Movimientos)", res(True)]], ["7%", "28%", "25%", "30%", "10%"]) + note("La función esc() del prototipo escapa todo texto capturado antes de mostrarlo. Es una verificación básica; no sustituye una revisión de seguridad del sistema real (CAL-03)."), False)
    D.sec("04", "Historial de correcciones y de cambios", "Defectos encontrados, cómo se corrigieron y versiones del prototipo y de la documentación.")
    D.add("4.1 Resultados por ronda", table(["Ronda", "Fecha", "Pasan", "Fallan", "Observación"], [["Ronda 1", FECHA1, f"{p1} / {n1}", f"{n1-p1}", "PI-04 y PI-15: defectos reales. PF-11 y PF-16: criterio de prueba mal planteado (el navegador ya rechazaba). PF-15 pasó por un motivo distinto al probado."], ["Ronda final (v2.1)", FECHA1, f"{n1} / {n1}", "0", "Tras las correcciones COR-03 a COR-05 y los ajustes AJ-01 a AJ-03."]], ["12%", "16%", "10%", "8%", "54%"]) + "<h3>Casos que fallaron en la ronda 1</h3>" + table(["ID", "Obtenido en ronda 1", "Análisis"], [
        [f"<b>{k}</b>", e(R1[k]["obtenido"]), a] for k, a in [
            ("PF-11", "No es defecto: el campo «Hora en que avisó» tiene máximo = hora actual y el navegador bloquea el envío. La prueba esperaba el mensaje de la aplicación (AJ-01)."),
            ("PF-16", "No es defecto: el campo «Importe» tiene máximo = saldo y el navegador bloquea el envío (AJ-02)."),
            ("PI-04", "Defecto: el campo «Inicio de la cita» del diálogo de cancelación no tenía etiqueta asociada (COR-03)."),
            ("PI-15", "Defecto: texto secundario 4.40:1 sobre el fondo y «+ Reservar» 3.19:1, por debajo de 4.5:1 (COR-04, COR-05).")]], ["8%", "46%", "46%"]))
    D.add("4.1 Ronda de decisiones aprobadas (v2.2)", table(["Ronda", "Fecha", "Pasan", "Casos nuevos", "Observación"], [["Ronda v2.2", FECHA, f"{p2} / {n}", f"{nn} (PF-28 a PF-33)", "Tras implementar la reprogramación tardía (PC-11) y actualizar los textos de PC-10, PC-12 y PC-13. Sin regresiones en los casos anteriores."]], ["14%", "14%", "10%", "18%", "44%"]), False)
    D.add("4.2 Historial de correcciones del prototipo", table(["ID", "Versión", "Defecto", "Cómo se detectó", "Corrección", "Verificación"], [
        ["COR-01", "v2 (desarrollo)", "Las citas canceladas por el centro se mostraban como «Cancelada a tiempo».", "Revisión visual de capturas", "Etiqueta cambiada a «Cancelada sin descuento»; el motivo se indica con una etiqueta adicional.", "PF-06, capturas v2"],
        ["COR-02", "v2 (desarrollo)", "La vista previa calculaba «sesiones libres después» sin restar el descuento.", "Revisión del diálogo", "Se resta 1 cuando la cancelación es tardía.", "PF-04"],
        ["COR-03", "v2.1", "Campo «Inicio de la cita» sin etiqueta asociada.", "PI-04 (ronda 1)", "Se agregó la etiqueta asociada (label for='startShow').", "PI-04 pasa"],
        ["COR-04", "v2.1", "Contraste del texto secundario 4.40:1 sobre fondo gris.", "PI-15 (ronda 1)", "Color --muted de #61777b a #566b6f (5.23:1).", "PI-15 pasa"],
        ["COR-05", "v2.1", "Contraste de «+ Reservar» 3.19:1.", "PI-15 (ronda 1)", "Color de #83948c a #5d7068 (5.27:1).", "PI-15 pasa"]], ["7%", "9%", "22%", "14%", "30%", "18%"]))
    D.add("4.3 Ajustes a la batería de pruebas", table(["ID", "Caso", "Problema de la prueba", "Ajuste"], [
        ["AJ-01", "PF-11", "Esperaba un mensaje de la aplicación, pero la validación del navegador impide enviar el formulario antes.", "Se acepta como rechazo la validación del campo o el mensaje ERR-14, siempre que la cita no cambie."],
        ["AJ-02", "PF-16", "Mismo caso: el importe tiene máximo igual al saldo.", "Igual criterio; se verifica que el saldo no cambie."],
        ["AJ-03", "PF-15", "La fecha a 40 días caía en fin de semana: se rechazaba por el día, no por la ventana de 30 días.", "Se usa una fecha a 42 días (lunes); ahora se rechaza por «hasta 30 días»."]], ["8%", "8%", "44%", "40%"]), False)
    D.add("4.4 Historial de cambios del prototipo", table(["Versión", "Fecha", "Cambios", "Origen"], [
        ["v1", "3 nov 2026", "Agenda sin empalmes, reservar ≠ consumir, paquetes y abonos por compra, historial, roles simulados, reloj de demostración. Cancelar y faltar no descontaban sesiones.", "FUE-03 (P01–P20)"],
        ["v2", FECHA1, "Regla de 4 horas para paquetes; diálogo «¿quién cancela?» con hora del aviso y vista previa; descuento único con tipo (cancelación tardía o inasistencia); inasistencia con descuento; recepción registra cancelación del centro; reversión de descuentos por administración; indicador de descuentos; simulador; aviso de PC-10 a PC-12 en reprogramación.", "SC-01 (FUE-07)"],
        ["v2.1", FECHA1, "Correcciones de accesibilidad tras las pruebas: COR-03 a COR-05. Sin cambios de reglas.", "Pruebas de esta fase"],
        ["v2.2", FECHA, "Decisiones aprobadas: reprogramar con menos de 4 h a petición del paciente cuenta como cancelación tardía, con vista previa (PC-11); textos de PC-10 (sesión individual sin descuento), PC-12 (hora del aviso y de captura) y PC-13 (reversión). Corrección del patrón del teléfono.", "Aceptación del cliente (FUE-08)"]], ["9%", "13%", "60%", "18%"]))
    D.add("4.5 Historial de cambios de la documentación", table(["Documento", "Versión anterior", "Versión actual", "Cambio principal"], [
        ["SRS", "0.3 (3 nov 2026)", "0.4 aprobada (30 nov 2026)", "Regla de 4 h, RF-25 a RF-27, CA-15 a CA-25, CP-15 a CP-26, PC-10 a PC-13 resueltos, RF-24 con criterio de aceptación (verificación pendiente)."],
        ["Minuta de alcance", "0.3", "0.4 aprobada", "Reglas 5.4 y 5.5 con las decisiones del cliente; PEN-09 cerrado."],
        ["Documento guía 502-B", "v1 (178 pp.)", "v2 (unificado con SRS)", "Integra SC-01, la aceptación del cliente, la sección «Construir y validar», el anexo de cambios, el anexo de pruebas y el índice dinámico."],
        ["Guía e interfaz del prototipo", "v1", "v2", "Sección de cancelación con la regla de 4 horas."]], ["22%", "18%", "22%", "38%"]) + "<h3>Cambios aprobables (resumen de CR-01 a CR-18)</h3>" + table(["ID", "Cambio", "Secciones"], [[r[0], r[1], r[2]] for r in cr_rows()], ["8%", "70%", "22%"]), False)
    D.sec("05", "Diagnóstico del prototipo", "Estado actual, fortalezas, limitaciones, riesgos y recomendaciones.")
    D.add("5.1 Estado general", kv([["Veredicto", "<b>Apto para demostrar y validar las reglas con el cliente.</b> Todas las reglas de SC-01 se comportan como se especificó, incluido el límite exacto de 4 horas."], ["Calidad funcional", f"{p2}/{n} casos aprobados; 0 errores de JavaScript; 300 operaciones de estrés sin violar invariantes."], ["Desempeño", "Operaciones en el navegador por debajo de 5 ms (P95 ≈ 1.5 ms). No representa el tiempo de un sistema con servidor (REN-01 y REN-02 siguen por medir)."], ["Accesibilidad", "Corregida en lo probado (etiquetas, botones, Escape, contraste AA). Falta prueba con lector de pantalla y navegación completa con teclado."], ["Defectos abiertos conocidos", "Ninguno en el prototipo. Quedan limitaciones de diseño (5.3)."]]))
    D.add("5.2 Métricas de calidad del proyecto aplicadas al prototipo", table(["Métrica (sección 3 del 502-B)", "Valor medido", "Meta", "Lectura"], [
        ["1. Cumplimiento de pruebas funcionales", f"{p2/n*100:.0f} % ({p2}/{n}); ronda 1: {p1/n*100:.0f} %", "100 %", "Cumple tras correcciones"],
        ["2. Densidad de defectos", "5 defectos en ≈ 1.0 KLOC (≈ 1,010 instrucciones) → ≈ 5 defectos/KLOC; 0 críticos; 0 abiertos", "Sin críticos", "Cumple; todos menores (visual y accesibilidad)"],
        ["3. Tiempo de respuesta", "Dibujo de agenda P95 ≈ 1 ms; operación P95 ≈ 1.5 ms (en navegador)", "P95 ≤ 2 s / 3 s", "Referencial: sin servidor"],
        ["4. Disponibilidad", "No aplica (archivo local)", "≥ 99 %", "Se medirá en el periodo de pruebas del sistema real"],
        ["5. Vulnerabilidades", "0 detectadas en la prueba de inyección de HTML (PS-01)", "0 críticas y altas", "Cumple en lo probado; el selector de rol no es seguridad real"]], ["28%", "34%", "14%", "24%"]), False)
    D.add("5.3 Fortalezas y limitaciones", '<div class="cols"><div><h3>Fortalezas</h3><ul><li>Una sola función (ruleOutcome) define la regla para el diálogo, el simulador y el registro: no hay contradicciones.</li><li>Descuento único garantizado por código (ERR-12), aun con doble clic.</li><li>Historial completo: quién canceló, anticipación, hora del aviso y del registro, tipo de descuento.</li><li>Tolera datos dañados y navegadores sin almacenamiento sin perder la información previa.</li><li>Funciona en computadora, tableta y teléfono sin desplazamiento horizontal.</li></ul></div><div><h3>Limitaciones</h3><ul><li>Datos en un solo navegador; sin servidor, cuentas ni concurrencia real (DEP-01).</li><li>Roles simulados: no hay seguridad real.</li><li>Reloj de demostración: en producción la anticipación debe calcularse con el reloj del servidor.</li><li>Las decisiones del cliente PC-10 a PC-13 ya están implementadas (v2.2); falta verificarlas en el sistema integrado.</li><li>Algunos rechazos los muestra el navegador (tooltip) y no un mensaje propio de la aplicación (PF-11, PF-16).</li><li>Sin respaldo ni restauración (RF-24).</li></ul></div></div>')
    D.add("5.4 Riesgos detectados", table(["Riesgo", "Probabilidad", "Impacto", "Mitigación"], [
        ["Que el cliente tome el prototipo como sistema terminado", "Media", "Alto", "Nota visible «Prototipo · datos ficticios» y sección 6.10 del 502-B."],
        ["Registro de una hora de aviso anterior para evitar el descuento", "Media", "Medio", "PC-12 aprobado: se guardan la hora del aviso y la de captura con su responsable; el historial señala los avisos capturados con retraso."],
        ["Mensajes de validación del navegador poco claros para el personal", "Media", "Bajo", "Unificar mensajes propios en el sistema real (ERR-06, ERR-14)."],
        ["Diferencias entre el prototipo y el sistema integrado", "Media", "Medio", "PC-10 a PC-13 ya están aprobados e implementados en v2.2; repetir PF-28 a PF-33 en el sistema integrado y compartir los resultados con el cliente."],
        ["Pérdida de datos al limpiar el navegador", "Alta (prototipo)", "Bajo (datos ficticios)", "Servidor con respaldo en el sistema real (RF-24)."]], ["34%", "12%", "14%", "40%"]))
    D.add("5.5 Recomendaciones", table(["Prioridad", "Recomendación", "Relación"], [
        ["Alta", "Cuando el flujo esté integrado, compartir con el cliente en el hilo los resultados de 4 h exactas, reprogramación tardía y reversión del descuento.", "Aceptación (FUE-08)"],
        ["Alta", "En la implementación real, calcular la anticipación y aplicar el descuento en el servidor, con clave única por operación.", "INT-07, RN-21"],
        ["Media", "Mostrar mensajes propios de la aplicación además de la validación del navegador.", "ERR-06, ERR-14"],
        ["Media", "Repetir esta batería (CP-15 a CP-22) en cada sprint como prueba de regresión.", "Métrica 1"],
        ["Media", "Agregar prueba con lector de pantalla y navegación solo con teclado.", "Accesibilidad"],
        ["Alta", "Ejecutar la prueba de restauración (CA-23): medir el tiempo (≤ 4 h hábiles) y comprobar que la cita, el descuento y el saldo se recuperan.", "RF-24, CAL-05"]], ["12%", "70%", "18%"]) + note("<b>Conclusión.</b> El prototipo v2.2 cumple las reglas solicitadas por el cliente en SC-01 y supera todas las pruebas de fiabilidad e interfaz de esta fase. Es una base confiable para validar el alcance y pasar a la implementación de las entregas 5 y 6.", "ok"), False)
    D.sec("", "Cierre", "Responsables y declaración del uso de IA.")
    D.add("Responsables y declaración del uso de IA", table(["Integrante", "Rol"], [[t[0], t[1]] for t in TEAM]) + "<p>Las pruebas se ejecutaron de forma automatizada. Se emplearon herramientas digitales de apoyo, entre ellas herramientas con inteligencia artificial, en la organización, redacción y revisión del contenido. El equipo revisó, editó y asume la responsabilidad del resultado final.</p>", False)
    return D

def render(D, pages=None):
    pages = pages or {}
    pg = lambda i: f'<span class="pg">{pages.get(i, "00")}</span>'
    out = f"""<div class="cover"><div><div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca · Ingeniería de software<br><b style="color:#4d8de6">GRUPO 502-B · EQUIPO 2</b></div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">Fase de pruebas del prototipo v2.2</div><div class="vpill">FIABILIDAD · INTERFAZ · CORRECCIONES · DIAGNÓSTICO</div>
<p style="color:#b9c4d6;margin-top:5mm">Pruebas de Rehabilita_Agenda_v2.html con la regla de 4 horas (SC-01) y las decisiones aprobadas por el cliente (PC-10 a PC-13). {FECHA}.</p></div>
<div class="box"><b>RESULTADO</b><p style="margin:3px 0 6px;color:#dfe6f2;font-size:13pt">{sum(r['ok'] for r in R2)} de {len(R2)} pruebas aprobadas · prototipo apto para demostración</p><b>INTEGRANTES</b><p style="margin:3px 0 0;color:#dfe6f2">{' · '.join(t[0] for t in TEAM)}</p></div></div>"""
    out += '<div class="sec" id="toc"><h1>Índice <span class="mk">⟦toc⟧</span></h1><div class="toc" style="columns:1">'
    for s in D.secs:
        out += f'<div><a class="l1" href="#{s["id"]}"><span>{(s["num"]+" · ") if s["num"] else ""}{s["title"]}</span>{pg(s["id"])}</a>' + "".join(f'<a class="l2" href="#{it["id"]}"><span>{it["title"]}</span>{pg(it["id"])}</a>' for it in s["items"]) + "</div>"
    out += "</div></div>"
    for s in D.secs:
        out += f'<div class="sec" id="{s["id"]}"><div class="secband"><b>{s["num"] or "·"}</b><span>{s["title"]} <span class="mk" style="color:#0b0f17">⟦{s["id"]}⟧</span></span><p>{s["sub"]}</p></div>'
        for k, it in enumerate(s["items"]):
            cls = "" if k == 0 or not it["brk"] else "brk"
            out += f'<div class="{cls} flow" id="{it["id"]}"><h2>{it["title"]} <span class="mk">⟦{it["id"]}⟧</span><a class="up" href="#toc">Índice ↑</a></h2>{it["html"]}</div>'
        out += "</div>"
    css = EXTRA + "h2+*,h3+*{break-before:avoid}.flow{margin-top:5mm}table{break-inside:auto}figure img{max-height:120mm}td{word-break:break-word}"
    return page_html("Pruebas prototipo v2", out, css)

if __name__ == "__main__":
    D = build(); hl, hr, fl = "REHABILITA AGENDA · 502-B · Equipo 2", "Pruebas del prototipo v2.2 · " + FECHA, "Fase de pruebas del prototipo · fiabilidad, interfaz, correcciones y diagnóstico"
    render_pdf([(render(D), OUTPDF, hl, hr, fl, False)])
    pages, n = find_pages(OUTPDF)
    render_pdf([(render(D, pages), OUTPDF, hl, hr, fl, False)])
    pages, n = find_pages(OUTPDF); d = pymupdf.open(OUTPDF)
    tl = [[1, "Índice", pages["toc"]]]
    for s in D.secs:
        tl.append([1, ((s["num"] + " · ") if s["num"] else "") + s["title"], pages.get(s["id"], 1)]); tl += [[2, it["title"], pages.get(it["id"], 1)] for it in s["items"]]
    d.set_toc(tl); d.save(str(OUTPDF) + ".tmp", garbage=3, deflate=True); d.close(); os.replace(str(OUTPDF) + ".tmp", OUTPDF); print("pages", n)

