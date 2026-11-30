import json, os, shutil, pymupdf
from content import cr_rows, cases_table, effort_table, timeline
from build_doc import TEAM
from common import *

FILE = "https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda"
# Se enlaza al tablero (marco) de cada versión y no a la página: un enlace a la página
# puede abrir la última página vista del archivo; uno a un marco obliga a cambiar de página.
FIG1, FIG2 = FILE + "?node-id=3-3", FILE + "?node-id=1-2"
INF = ROOT / "Documentacion" / "Informes"
V1DOC = INF / "Version1" / "502_B_2_v1.pdf"; V2DOC = INF / "Version2" / "502_B_2_v2.pdf"
FIGD = ROOT / "Prototipo" / "Figma"
R2 = json.loads((SCR / "qa" / "resultados.json").read_text(encoding="utf-8")); R2a = json.loads((SCR / "qa" / "ronda1.json").read_text(encoding="utf-8"))
RV1 = json.loads((SCR / "qa_v1" / "resultados.json").read_text(encoding="utf-8"))
HL = "REHABILITA AGENDA · 502-B · Equipo 2"

def cover(title, pill, sub):
    return f"""<div class="cover" style="height:236mm"><div><div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca · Ingeniería de software<br><b style="color:#4d8de6">GRUPO 502-B · EQUIPO 2</b></div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">{title}</div><div class="vpill">{pill}</div><p style="color:#b9c4d6;margin-top:5mm">{sub}</p></div>
<div class="box"><b>INTEGRANTES</b><p style="margin:3px 0 6px;color:#dfe6f2">{' · '.join(t[0] for t in TEAM)}</p><b>DOCENTE · CLIENTE SIMULADO</b><p style="margin:3px 0 0;color:#dfe6f2">Mario Alberto Moreno Rocha · Miguel Herrera, administrador del centro</p></div></div>"""

def kpis(items):
    return '<div class="cols3" style="grid-template-columns:repeat(4,1fr)">' + "".join(f'<div class="card" style="text-align:center"><b style="font-size:20pt">{a}</b>{b}</div>' for a, b in items) + "</div>"

def res(ok): return '<span class="tag tn">PASA</span>' if ok else '<span class="tag" style="background:#a33636">FALLA</span>'

# ---------------- Figma docs ----------------
def figma_doc(v):
    one = v == 1; url = FIG1 if one else FIG2
    b = cover(f"Prototipo v{v} en Figma", f"PÁGINA «VERSIÓN {v}» · ARCHIVO DE FIGMA", f"Tablero de pantallas y guía de interfaz del prototipo v{v} montados en Figma.")
    b += f'<div class="sec"><h1>Prototipo v{v} · tablero de pantallas</h1><p>Archivo: <a href="{url}"><b>Rehabilita Agenda · Prototipo v2 (página «Versión {v}»)</b></a><br><span class="small">{url}</span></p>'
    b += fig(IMG / f"fig_v{v}_board.png", f"Tablero «Rehabilita Agenda · Prototipo v{v}» ({13 if one else 17} pantallas).", "92%") + "</div>"
    b += f'<div class="sec"><h1>Guía de interfaz v{v} en Figma</h1>' + fig(IMG / f"fig_v{v}_guide.png", f"Documento Guia_de_Interfaz_v{v}.pdf montado en Figma ({8 if one else 13} páginas).", "100%")
    b += table(["Elemento en Figma", "Contenido", "Documento local"], [["Tablero de pantallas", f"{13 if one else 17} capturas del prototipo con título y descripción", f"Prototipo/Funcional/Version{v}/Interfaz_Prototipo_v{v}.pdf"], ["Guía de interfaz", f"{8 if one else 13} páginas de la guía", f"Prototipo/Funcional/Version{v}/Guia_de_Interfaz_v{v}.pdf"], ["Prototipo funcional", "Archivo HTML interactivo", f"Prototipo/Funcional/Version{v}/{'Rehabilita_Agenda_v1.html' if one else 'Rehabilita_Agenda_v2.html'}"]], ["24%", "40%", "36%"])
    b += note("Las pantallas en Figma son capturas del prototipo funcional (imágenes), organizadas para revisión y comentarios con el cliente; no son componentes editables.") + "</div>"
    return page_html(f"Figma v{v}", b, "a{color:#0e4c9a}")

# ---------------- Informe v1 ----------------
def informe_v1():
    p = sum(r["ok"] for r in RV1)
    b = cover("Informe de la versión 1", "RESUMEN EJECUTIVO · 3 DE NOVIEMBRE DE 2026", "Puntos centrales del documento 502-B (versión 1), el prototipo v1 (en Figma) y sus pruebas. Incluye como anexo el SRS 0.3 completo.")
    b += '<div class="sec"><h1>1. Qué se hizo</h1>' + kpis([("20", "preguntas al cliente (P01–P20)"), ("178 pp.", "documento 502-B v1"), ("24", "requisitos funcionales"), (f"{p}/{len(RV1)}", "pruebas aprobadas")])
    b += table(["Entregable", "Ubicación", "Contenido central"], [
        ["Documento guía 502-B v1", "Documentacion/Informes/Version1/502_B_2_v1.pdf", "Evidencia de entrevistas, SRS 0.3, método y métricas, plan, minuta 0.3 y prototipo."],
        ["SRS 0.3", "Documentacion/Informes/Version1/SRS_502_B_v1.pdf · Anexo de este informe", "Especificación de requisitos de la versión 1."],
        ["Prototipo v1", "Prototipo/Funcional/Version1/Rehabilita_Agenda_v1.html", "Agenda, sesiones, pagos e historial; sin penalización."],
        ["Interfaz y guía v1", "Prototipo/Funcional/Version1", "PDF de pantallas y guía de uso."],
        ["Prototipo v1 en Figma", f'<a href="{FIG1}">Figma · página «Versión 1»</a> · Prototipo/Figma/Version1', "13 pantallas y la guía de interfaz."],
        ["Pruebas v1", "Este informe (sección 5)", "Batería adaptada a las reglas de la versión 1."]], ["22%", "40%", "38%"]) + "</div>"
    b += '<div class="sec"><h1>2. Problema y entrevista</h1><p><b>Rehabilita Agenda</b> es una aplicación web interna para un centro de rehabilitación. El cliente (Miguel Herrera, personaje del docente) describió horarios encimados, cancelaciones sin actualizar, sesiones que no cuadran y abonos sin referencia. La entrevista se hizo en Slack: 20 preguntas (3 nov 2026, 01:59) y respuestas el mismo día (07:04).</p>'
    b += table(["Acuerdo", "Regla obtenida"], [["AC-01 Datos", "Nombre, nacimiento y teléfono obligatorios; identificador del sistema; aviso de duplicados sin fusión; solo personal usa el sistema."], ["AC-02 Agenda", "Bloques de 1 h (50 + 10 min); L–V 9–18, descanso 13–14; 3 terapeutas, 2 espacios; máx. 2 simultáneos; hoy a 30 días."], ["AC-03 Cambios", "Administración confirma cambios de terapeuta; cancelaciones antes del inicio con motivo; el centro registra contacto manual."], ["AC-04 Sesiones", "Reservar compromete; confirmar consume. <b>Cancelaciones e inasistencias no consumen</b> (v1)."], ["AC-05 Paquetes", "$400 / $1,800 / $3,400; personales, sin vencimiento; se usa primero la compra más antigua."], ["AC-06 Pagos", "Abonos por compra con medio y referencia; adeudo autorizado por administración."], ["AC-07 Historial", "Precios nuevos solo para compras futuras; correcciones con anterior, nuevo, responsable y motivo."], ["AC-08 Uso", "Cuentas individuales; 3 usuarios; consultas en pantalla; sin impresión."], ["AC-09 Interrupciones", "Sin modo sin conexión; avisar operaciones no confirmadas; respaldo por proponer."]], ["20%", "80%"]) + "</div>"
    b += '<div class="sec"><h1>3. Documento 502-B v1 · puntos centrales</h1>' + table(["Sección", "Puntos centrales"], [
        ["01 Evidencia", "Fuentes FUE-01 a FUE-03, P01–P20, acuerdos AC-01 a AC-09, preguntas complementarias PC-01 a PC-09, reglas RA-01 a RA-09 y RP-01 a RP-08, escenarios CE-01 a CE-09, pendientes PEN-01 a PEN-08 y capturas."],
        ["02 SRS 0.3", "Plantilla IEEE 830 adaptada: alcance, usuarios, restricciones, interfaces INT-01 a INT-07, requisitos RF-01 a RF-24, datos DAT-01 a DAT-11, calidad CAL-01 a CAL-08, permisos PER-01 a PER-20, estados EST-01 a EST-07, reglas RN-01 a RN-19, errores ERR-01 a ERR-11, criterios CA-01 a CA-14 y pruebas CP-01 a CP-14."],
        ["03 Método", "Scrum con prácticas de Kanban; cinco métricas: cumplimiento de pruebas, densidad de defectos, tiempo de respuesta, disponibilidad y vulnerabilidades."],
        ["04 Plan", "13 pasos, 9 entregas en 10 semanas, hitos de pago propuestos y 4 familias de riesgo."],
        ["05 Minuta 0.3", "Alcance, exclusiones, prioridades y reglas; pendiente de validación explícita del cliente."],
        ["06 Prototipo", "UML (casos de uso, clases, estados, secuencias), flujos, ~60 funciones, esquemático y justificación del diseño."]], ["16%", "84%"])
    b += note("<b>Observación de la v1 que llevó a la v2:</b> sin penalización, un paciente podía cancelar tarde o faltar sin perder sesiones (4.4 del plan). Al revisar la minuta 0.3, el cliente pidió la regla de 4 horas (SC-01), atendida en la versión 2.", "warn") + "</div>"
    b += f'<div class="sec"><h1>4. Prototipo v1 en Figma</h1><p>Página «Versión 1» del archivo de Figma: <a href="{FIG1}"><b>{FIG1}</b></a></p>' + fig(IMG / "fig_v1_board.png", "Tablero «Rehabilita Agenda · Prototipo v1» (13 pantallas).", "70%") + "</div>"
    b += '<div class="sec"><h1>5. Pruebas del prototipo v1</h1><p>Se ejecutó sobre la v1 la batería del equipo adaptada a sus reglas (sin regla de 4 horas), con Chrome automatizado y reloj fijo el 30 de noviembre de 2026.</p>' + kpis([(f"{p}/{len(RV1)}", "pruebas aprobadas"), ("0", "errores de JavaScript"), ("300", "operaciones de estrés sin fallas"), ("1", "defecto (contraste)")])
    b += table(["ID", "Prueba", "Obtenido", "Resultado"], [[r["id"], e(r["nombre"]), e(r["obtenido"]), res(r["ok"])] for r in RV1], ["7%", "33%", "50%", "10%"])
    b += note("<b>Diagnóstico v1:</b> reglas de agenda, sesiones y pagos correctas y estables. Defecto de accesibilidad: contraste del texto secundario (4.40:1) y de «+ Reservar» (3.19:1) bajo el mínimo de 4.5:1; se corrigió en la versión 2.1 (COR-04 y COR-05). Limitación de negocio: sin penalización por cancelación tardía o inasistencia.", "ok")
    b += '<div style="margin-top:6mm" class="secband"><b>A</b><span>Anexo · SRS 0.3 completo</span><p>A partir de la página siguiente se reproduce íntegra la sección 02 del documento 502-B v1 (formato horizontal, numeración original «n / 178»).</p></div></div>'
    return page_html("Informe v1", b, "a{color:#0e4c9a}")

# ---------------- Informe v2 (actualizado) ----------------
def informe_v2():
    p1 = sum(r["ok"] for r in R2a); p2 = sum(r["ok"] for r in R2)
    b = cover("Informe de la versión 2", "RESUMEN EJECUTIVO · 29 DE NOVIEMBRE DE 2026", "Puntos centrales del documento 502-B v2, los cambios para aprobación, el prototipo v2 (en Figma) y las pruebas. Incluye como anexo el SRS 0.4 completo.")
    b += '<div class="sec"><h1>1. Qué se hizo</h1>' + kpis([("SC-01", "solicitud de cambio atendida"), ("101 pp.", "documento 502-B v2 unificado"), ("18", "cambios para aprobación"), (f"{p2}/{len(R2)}", "pruebas aprobadas")])
    b += table(["Entregable", "Ubicación", "Contenido central"], [
        ["Documento guía 502-B v2", "Documentacion/Informes/Version2/502_B_2_v2.pdf", "Evidencia, SRS 0.4 integrado, método, plan, minuta 0.4, prototipo y anexo de cambios."],
        ["SRS 0.4", "Documentacion/Informes/Version2/SRS_502_B_v2.pdf · Anexo de este informe", "Requisitos con la regla de 4 horas."],
        ["Cambios realizados", "Documentacion/Informes/Version2/Cambios_realizados_v2.pdf", "CR-01 a CR-18 con tabla de aprobación."],
        ["Prototipo v2.1", "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html", "Regla de 4 horas funcionando; simulador."],
        ["Prototipo v2 en Figma", f'<a href="{FIG2}">Figma · página «Versión 2»</a> · Prototipo/Figma/Version2', "12 pantallas y la guía de interfaz."],
        ["Interfaz y guía v2", "Prototipo/Funcional/Version2", "PDF de pantallas y guía de uso."],
        ["Pruebas", "Pruebas/PruebasFasePrototipo/Pruebas_Prototipo_v2.pdf", "Fiabilidad, interfaz, correcciones y diagnóstico."],
        ["Pitch de 5 minutos", "Presentacion/Pitch_Rehabilita_Agenda_v2.html", "10 diapositivas animadas con demo guiada del prototipo; guion en PDF."]], ["22%", "40%", "38%"]) + "</div>"
    b += '<div class="sec"><h1>2. Solicitud del cliente y respuesta</h1>' + note("<b>SC-01 (Miguel Herrera, sobre la minuta 0.3):</b> en paquetes, cancelar con al menos 4 h conserva la sesión; con menos de 4 h o sin presentarse se descuenta una. El horario se libera de inmediato, cada cita genera un solo descuento y el historial dice si fue cancelación tardía o inasistencia. Si cancela el centro, no hay descuento; recepción registra quién canceló.")
    b += "<h3>Respuesta del equipo</h3><ul><li><b>Viable:</b> ya funciona en el prototipo. 4 h = 240 min; exactamente 4 h conserva la sesión, 3 h 59 min la descuenta.</li><li><b>Riesgo:</b> para citas de 9:00 y 10:00 el límite cae de madrugada; se propone contar la hora del mensaje del paciente (PC-12).</li><li><b>Impacto:</b> ≈ 26 horas-persona; la entrega 5 pasa de 1 a 1.5 semanas.</li><li><b>RF-24:</b> falta fijar RPO y RTO; se relaciona de forma indirecta. Propuesta: nada confirmado se pierde; RTO ≤ 4 h hábiles.</li></ul>" + timeline() + "<h3>Qué ve recepción</h3>" + cases_table() + "</div>"
    b += '<div class="sec"><h1>3. Documento 502-B v2 · puntos centrales</h1>' + table(["Sección", "Puntos centrales de la versión 2"], [
        ["01 Evidencia", "Nuevas 1.9 (SC-01) y 1.10 (respuesta); RA-06, RA-07 y RP-05 actualizadas; CE-10 a CE-12 y PC-10 a PC-13."],
        ["02 SRS 0.4", "RF-08, RF-11, RF-12 y RF-20 modificados; nuevos RF-25 a RF-27; RN-20 a RN-25; EST-08; ERR-12 a ERR-14; CA-15 a CA-22; CP-15 a CP-22."],
        ["03 Método", "Scrum con Kanban; SC-01 como ejemplo de control de cambios."], ["04 Plan", "Entregas 5 y 6 ajustadas; riesgo de disputas por hora del aviso."],
        ["05 Minuta 0.4", "Reglas 5.4 y 5.5 con la regla de 4 horas; PEN-09."], ["06 Prototipo", "Diagramas de estados, flujo y secuencia de la cancelación v2."], ["Anexo A", "Cambios CR-01 a CR-18 con tabla de aprobación."]], ["18%", "82%"])
    b += "<h3>Pendientes que decide el cliente</h3>" + table(["ID", "Pregunta"], [["PC-10", "¿La regla aplica también a la sesión individual?"], ["PC-11", "¿Reprogramar con menos de 4 h cuenta como cancelación tardía?"], ["PC-12", "¿Cuenta la hora del aviso del paciente o la del registro?"], ["PC-13", "¿Qué excepciones permiten revertir un descuento?"], ["RF-24", "¿Acepta RPO «nada confirmado se pierde» y RTO ≤ 4 h hábiles?"]], ["12%", "88%"]) + "</div>"
    b += '<div class="sec"><h1>4. Cambios realizados (para aprobación)</h1>' + table(["ID", "Cambio", "Secciones"], [[r[0], r[1], r[2]] for r in cr_rows()], ["8%", "70%", "22%"]) + "</div>"
    b += f'<div class="sec"><h1>5. Prototipo v2 en Figma</h1><p>Página «Versión 2» del archivo de Figma: <a href="{FIG2}"><b>{FIG2}</b></a></p>' + fig(IMG / "fig_v2_board.png", "Tablero «Rehabilita Agenda · Prototipo v2» (12 pantallas).", "72%")
    b += table(["Función nueva", "Para qué sirve"], [["Diálogo «¿Quién cancela?» con hora del aviso", "Aplica la regla correcta."], ["Vista previa con color", "Consecuencia antes de confirmar."], ["Descuento único con tipo", "Historial claro."], ["Reversión por administración", "Excepciones con motivo."], ["Simulador de la regla", "Explicar los casos."]], ["40%", "60%"]) + "</div>"
    b += '<div class="sec"><h1>6. Pruebas del prototipo</h1>' + kpis([(f"{p2}/{len(R2)}", "pruebas aprobadas"), (f"{p1}/{len(R2)}", "en la ronda 1"), ("0", "errores de JavaScript"), ("300", "operaciones de estrés sin fallas")])
    b += table(["Tipo", "Qué se comprobó", "Resultado"], [["Fiabilidad (27)", "Regla de 4 h en sus límites, descuento único, centro, inasistencia, permisos, agenda, pagos, robustez, estrés y tiempos.", "27/27"], ["Interfaz (15)", "Roles, vistas, etiquetas, Escape, vista previa, simulador, 4 tamaños de pantalla, contraste AA.", "15/15"], ["Seguridad (1)", "Inyección de HTML.", "Sin ejecución"]], ["16%", "66%", "18%"])
    b += "<h3>Correcciones derivadas</h3>" + table(["ID", "Corrección", "Origen"], [["COR-01", "Etiqueta «Cancelada sin descuento» para cancelaciones del centro.", "Revisión visual"], ["COR-02", "La vista previa resta el descuento.", "Revisión"], ["COR-03", "Etiqueta del campo «Inicio de la cita».", "PI-04"], ["COR-04", "Contraste texto secundario 4.40 → 5.23:1.", "PI-15"], ["COR-05", "Contraste «+ Reservar» 3.19 → 5.27:1.", "PI-15"]], ["10%", "70%", "20%"])
    b += note("<b>Diagnóstico:</b> prototipo v2.1 <b>apto para demostración</b>; no es un sistema de producción (sin servidor, cuentas reales ni respaldo).", "ok")
    b += '<div style="margin-top:6mm" class="secband"><b>A</b><span>Anexo · SRS 0.4 completo</span><p>Se reproduce íntegra la sección 02 del documento 502-B v2; esas páginas conservan su numeración original («n / 101»).</p></div></div>'
    return page_html("Informe v2", b, "a{color:#0e4c9a}")

def srs_range(doc, start_prefix, next_prefix):
    toc = doc.get_toc()
    if toc:
        s = next(p for l, t, p in toc if l == 1 and t.startswith(start_prefix)); e_ = next(p for l, t, p in toc if l == 1 and t.startswith(next_prefix)) - 1
        return s, e_, [[l, t, p] for l, t, p in toc if l == 2 and s <= p <= e_]
    return None

def merge(tmp, src, rng, out, title, heads):
    o = pymupdf.open(tmp); base = len(o); s, e_, sub = rng
    o.insert_pdf(src, from_page=s - 1, to_page=e_ - 1)
    tl = [[1, title, 1]]
    for i in range(base):
        t = o[i].get_text()
        for h in heads:
            if h in t and not any(x[1] == h for x in tl): tl.append([2, h, i + 1])
    tl.append([1, "Anexo · SRS completo", base + 1]); tl += [[2, t, p - s + base + 1] for l, t, p in sub]
    o.set_toc(tl); o.save(str(out), garbage=3, deflate=True); return len(o)

if __name__ == "__main__":
    (FIGD / "Version1").mkdir(parents=True, exist_ok=True); (FIGD / "Version2").mkdir(parents=True, exist_ok=True)
    render_pdf([(figma_doc(1), FIGD / "Version1" / "Prototipo_v1_Figma.pdf", HL, "Prototipo v1 · Figma", "Prototipo v1 en Figma", False),
                (figma_doc(2), FIGD / "Version2" / "Prototipo_v2_Figma.pdf", HL, "Prototipo v2 · Figma", "Prototipo v2 en Figma", False),
                (informe_v1(), SCR / "inf1_tmp.pdf", HL, "Informe de la versión 1 · 3 nov 2026", "Informe ejecutivo · versión 1", False),
                (informe_v2(), SCR / "inf2_tmp.pdf", HL, "Informe de la versión 2 · 29 nov 2026", "Informe ejecutivo · versión 2", False)])
    for v, u in [(1, FIG1), (2, FIG2)]:
        (FIGD / f"Version{v}" / f"Abrir_Prototipo_v{v}_en_Figma.url").write_text(f"[InternetShortcut]\nURL={u}\n", encoding="utf-8")
    # SRS v1: sección 02 del documento v1 (páginas 47 a 100)
    d1 = pymupdf.open(V1DOC)
    srs1 = pymupdf.open(); srs1.insert_pdf(d1, from_page=46, to_page=99)
    pages_sub = [[1, "SRS 0.3 · Especificación de requisitos (sección 02 del 502-B v1)", 1]]
    srs1.set_toc(pages_sub); srs1.save(str(INF / "Version1" / "SRS_502_B_v1.pdf"), garbage=3, deflate=True)
    rng1 = (47, 100, [])
    n1 = merge(SCR / "inf1_tmp.pdf", d1, rng1, INF / "Version1" / "Informe_Version1_Rehabilita_Agenda.pdf", "Informe de la versión 1", ["2. Problema y entrevista", "3. Documento 502-B v1", "4. Prototipo v1 en Figma", "5. Pruebas del prototipo v1"])
    d2 = pymupdf.open(V2DOC); rng2 = srs_range(d2, "02 ·", "03 ·")
    n2 = merge(SCR / "inf2_tmp.pdf", d2, rng2, INF / "Version2" / "Informe_Version2_Rehabilita_Agenda.pdf", "Informe de la versión 2", ["2. Solicitud del cliente", "3. Documento 502-B v2", "4. Cambios realizados", "5. Prototipo v2 en Figma", "6. Pruebas del prototipo"])
    shutil.copy(SCR / "qa_v1" / "resultados.json", ROOT / "Pruebas" / "PruebasFasePrototipo" / "resultados_prototipo_v1.json")
    for t in ("inf1_tmp.pdf", "inf2_tmp.pdf"): (SCR / t).unlink(missing_ok=True)
    print("informe v1", n1, "informe v2", n2, "srs v1", len(srs1))
