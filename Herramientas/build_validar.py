"""Contenido nuevo del 502-B v2 tras la aceptación del cliente (FUE-08):
1.11 Aceptación formal · 5.10 Decisiones en la minuta · 6.0 Proceso principal (5 tareas)
· 07 Construir y validar · B Anexo de pruebas."""
import json
from common import *
from content import *

GITHUB = "https://github.com/Tyrfing831/Proyecto_ingenieria_de_softwere_eq2"
FIGMA = "https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda"
FIG1, FIG2 = FIGMA + "?node-id=3-3", FIGMA + "?node-id=1-2"
TESTS_PDF = ROOT / "Pruebas" / "PruebasFasePrototipo" / "Pruebas_Prototipo_v2.pdf"
QA = json.loads((SCR / "qa" / "resultados.json").read_text(encoding="utf-8"))
NQA, PQA = len(QA), sum(r["ok"] for r in QA)
OK = '<span class="tag tn">CUMPLE</span>'
PEND = '<span class="tag tm">PENDIENTE</span>'


def link(u, t=None):
    return f'<a href="{u}" style="color:#0e4c9a">{t or u}</a>'


def two(a, ca, b, cb, w="100%"):
    return f'<div class="cols"><div>{fig(V / a, ca, w)}</div><div>{fig(V / b, cb, w)}</div></div>'


# ------------------------------------------------------------------ 1.11
def items_aceptacion(D):
    D.add("1.11 Aceptación formal del cliente (FUE-08)",
          "<p>El cliente respondió al informe rápido de la versión 2 con su aprobación. El equipo toma este mensaje como <b>aceptación formal</b> de SC-01 y de las decisiones PC-10 a PC-13, RF-24 y el ajuste del plan. Se transcribe sin cambios.</p>" + acceptance_quote())
    D.add("1.11 Decisiones aprobadas y dónde se registran", decisions_table()
          + note("Con esta respuesta se cierra PEN-09 y el SRS 0.4 y la minuta 0.4 quedan aprobados. El prototipo se actualizó a v2.2 para implementar la reprogramación tardía (PC-11) y reflejar las decisiones.", "ok"), False)
    D.add("1.11 Lo que el cliente pide comprobar", verify_table()
          + note("Estas verificaciones no impiden avanzar: el cliente aprobó el alcance y pidió que los resultados del flujo integrado y de la restauración se compartan en el mismo hilo de Slack cuando existan.", "warn"), False)


# ------------------------------------------------------------------ 5.10
def item_minuta(D):
    D.add("5.10 Decisiones aprobadas por el cliente (FUE-08)",
          f"<p>Registro en la minuta 0.4 de la aprobación del {FAPR}. Sustituye las preguntas abiertas de 5.8 (PEN-09).</p>" + decisions_table()
          + "<h3>Verificaciones pendientes</h3>" + verify_table(), True)


# ------------------------------------------------------------------ 6.0
TAREAS = [
    ("Organización de la agenda (incluye la regla de cancelación)",
     "Recepción ve el día en una cuadrícula por hora y espacio, agenda en tres pasos (disponibilidad, sesión libre, confirmación), reprograma y cancela. Al cancelar o reprogramar indica quién lo pidió y la hora del aviso, y ve la consecuencia antes de confirmar: con 4 h o más conserva la sesión; con menos se descuenta 1 sesión del paquete; si fue el centro, no hay descuento. El horario se libera de inmediato.",
     "RF-05 a RF-12, RF-25 a RF-27 · RN-01 a RN-08, RN-20 a RN-27", "PF-02 a PF-15, PF-28 a PF-32",
     ("01_agenda_admin.png", "Agenda del día con indicadores y descuentos por la regla."), ("23_reprogramacion_tardia.png", "Reprogramación tardía (PC-11) con vista previa.")),
    ("Agregar pacientes",
     "Recepción registra al paciente con nombre, fecha de nacimiento y teléfono obligatorios. El sistema valida los datos, avisa de posibles duplicados (mismo nombre y fecha) sin fusionarlos y abre la ficha con sus compras, citas y saldo de sesiones.",
     "RF-02 a RF-04 · RN-18 · DAT-01", "PI-02, PI-04, PS-01 · CP-07",
     ("05_registrar_paciente.png", "Registro con validación y aviso de duplicados."), ("06_ficha_paciente.png", "Ficha: utilizadas, reservadas y libres.")),
    ("Seguimiento de paquetes y pagos",
     "Se registran compras (sesión individual, paquete de 5 o de 10) con el precio vigente, abonos con medio y referencia, y el saldo por compra. Cada compra muestra sesiones utilizadas por tipo (atención, cancelación tardía, inasistencia), reservadas y libres; se usa primero la compra más antigua.",
     "RF-13 a RF-19, RF-26 · RN-12 a RN-17, RN-24", "PF-14, PF-16, PF-17, PF-19, PF-24",
     ("07_paquetes.png", "Paquetes y pagos: compras, saldos y catálogo."), ("09_registrar_abono.png", "Registro de abono con referencia.")),
    ("Roles y reglas del personal",
     "Tres roles con permisos distintos: administración (control total, sin confirmar atenciones), recepción (pacientes, citas, cobros y cancelaciones, sin autorizar excepciones) y terapeuta (solo su agenda y confirmar la atención, sin ver importes). «Reglas y equipo» muestra los acuerdos aprobados, la disponibilidad y bloqueos del equipo y el simulador de la regla de 4 horas.",
     "RF-01, RF-10, RF-21 · PER-01 a PER-21", "PF-09, PI-01, PI-02, PI-03, PI-09",
     ("27_reglas_aprobadas.png", "Reglas y equipo con las decisiones aprobadas."), ("11_agenda_terapeuta.png", "Vista del terapeuta: solo su agenda.")),
    ("Bitácora de movimientos",
     "Cada operación queda registrada con fecha, responsable y detalle: altas, citas, cancelaciones con anticipación y tipo de descuento, reprogramaciones, abonos, bloqueos y reversiones. Las correcciones conservan el movimiento original y registran quién, cuándo y por qué.",
     "RF-20, RF-22 · RN-17, RN-25 · CAL-06", "PF-10, PF-21, PF-33",
     ("26_movimientos_v22.png", "Movimientos: reprogramación tardía y reversión con su registro."), ("21_movimientos.png", "Movimientos con anticipación y tipo de descuento.")),
]


def proceso_svg():
    steps = [("1", "Agregar paciente", "Datos y duplicados"), ("2", "Compra y pago", "Paquete, abonos, saldo"), ("3", "Agendar", "Reserva una sesión"), ("4", "Atender o cancelar", "Regla de 4 h · roles"), ("5", "Bitácora", "Quién, cuándo, por qué")]
    s = ['<figure><svg viewBox="0 0 1000 130" style="width:100%;font-family:Segoe UI,Arial"><defs><marker id="ap" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9z" fill="#176b64"/></marker></defs>']
    for i, (n, a, b) in enumerate(steps):
        x = 8 + i * 200
        s.append(f'<rect x="{x}" y="22" width="172" height="78" rx="12" fill="{"#176b64" if i == 3 else "#e4f0e9"}" stroke="#176b64"/>')
        s.append(f'<circle cx="{x + 24}" cy="48" r="13" fill="{"#fff" if i == 3 else "#176b64"}"/><text x="{x + 24}" y="53" text-anchor="middle" font-size="13" font-weight="700" fill="{"#176b64" if i == 3 else "#fff"}">{n}</text>')
        s.append(f'<text x="{x + 44}" y="53" font-size="14" font-weight="700" fill="{"#fff" if i == 3 else "#183e43"}">{a}</text><text x="{x + 14}" y="84" font-size="11.5" fill="{"#e4f0e9" if i == 3 else "#566b6f"}">{b}</text>')
        if i < 4: s.append(f'<line x1="{x + 174}" y1="61" x2="{x + 198}" y2="61" stroke="#176b64" stroke-width="2.5" marker-end="url(#ap)"/>')
    s.append('<text x="500" y="122" text-anchor="middle" font-size="11" fill="#566b6f">La tarea «Roles y reglas del personal» atraviesa todo el proceso: define quién puede hacer cada paso.</text></svg><figcaption>Proceso principal: del registro del paciente a la sesión utilizada o descontada.</figcaption></figure>')
    return "".join(s)


def items_tareas(D):
    D.add("6.0 Proceso principal funcional: las cinco tareas del prototipo",
          "<p>El prototipo <b>Rehabilita_Agenda_v2.html (v2.2)</b> implementa completo el proceso principal del centro: <b>atender a un paciente con paquete desde su registro hasta la sesión utilizada o descontada</b>, con su pago y su rastro. Lo componen cinco tareas que se pueden recorrer de principio a fin en la demostración.</p>"
          + proceso_svg()
          + table(["#", "Tarea", "Requisitos", "Pruebas"], [[str(i), f"<b>{t}</b>", r, p] for i, (t, _, r, p, *_x) in enumerate(TAREAS, 1)], ["5%", "37%", "33%", "25%"]))
    for i, (t, d, r, p, a, b) in enumerate(TAREAS, 1):
        D.add(f"6.0 Tarea {i} · {t}", f"<p>{d}</p>" + kv([["Requisitos", r], ["Pruebas", p]]) + two(a[0], a[1], b[0], b[1]))
    D.add("6.0 Decisiones del cliente en el prototipo (v2.2)",
          two("24_reprogramacion_centro.png", "PC-11 · Si el cambio lo pide el centro, no hay descuento.", "25_aviso_captura.png", "PC-12 · Aviso 10:00 capturado 10:07: conserva la sesión.", "54%")
          + table(["Decisión", "Cómo se ve en el prototipo"], [["PC-10", "Sesión individual: el diálogo indica «manejo actual, sin descuento»."], ["PC-11", "Reprogramar pide quién solicita el cambio y la hora del aviso, y muestra la consecuencia antes de confirmar."], ["PC-12", "Se guarda la hora del aviso y la de captura; el historial señala el aviso capturado con retraso."], ["PC-13", "«Revertir descuento…» solo para administración; el registro original se conserva con quién, cuándo y por qué."]], ["14%", "86%"]), False)


# ------------------------------------------------------------------ estructura del repositorio (SVG)
def estructura_svg():
    cols = [
        ("Documentacion/", "#0e4c9a", ["LEEME.md", "Informes/Version1/", "· 502_B_2_v1.pdf", "· SRS_502_B_v1.pdf", "· Informe_Version1…pdf", "Informes/Version2/", "· 502_B_2_v2.pdf", "· SRS_502_B_v2.pdf", "· Cambios_realizados_v2.pdf", "· Informe_Version2…pdf"]),
        ("Prototipo/", "#176b64", ["Funcional/Version1/", "· Rehabilita_Agenda_v1.html", "· Interfaz y guía v1 (PDF)", "Funcional/Version2/", "· Rehabilita_Agenda_v2.html", "· Interfaz y guía v2 (PDF)", "Figma/Version1/ · Version2/", "· PDF + acceso a Figma"]),
        ("Pruebas/", "#895719", ["PruebasFasePrototipo/", "· Pruebas_Prototipo_v2.pdf", "· pruebas_automatizadas.py", "· resultados_*.json"]),
        ("Herramientas/", "#444f5a", ["LEEME.md", "build_*.py (generan los PDF)", "qa_tests.py · qa_v1.py", "shots*.py (capturas)", "img/ · shots/ · qa/"]),
    ]
    W, colw, gap = 1000, 232, 18
    svg = [f'<svg viewBox="0 0 {W} 340" style="width:100%;font-family:Segoe UI,Arial">',
           '<rect x="330" y="8" width="340" height="40" rx="8" fill="#0b0f17"/><text x="500" y="26" text-anchor="middle" fill="#fff" font-size="13" font-weight="700">Proyecto_ingenieria_de_softwere_eq2</text><text x="500" y="41" text-anchor="middle" fill="#9fb0c8" font-size="10">README.md · LICENSE (uso educativo)</text>']
    for k, (name, c, items) in enumerate(cols):
        x = (W - (len(cols) * colw + (len(cols) - 1) * gap)) / 2 + k * (colw + gap); cx = x + colw / 2
        svg.append(f'<path d="M500 48 V64 H{cx} V84" fill="none" stroke="#9aa7b4" stroke-width="1.5"/>')
        svg.append(f'<rect x="{x}" y="84" width="{colw}" height="30" rx="6" fill="{c}"/><text x="{cx}" y="104" text-anchor="middle" fill="#fff" font-size="12.5" font-weight="700">{name}</text>')
        h = 14 + 19 * len(items)
        svg.append(f'<rect x="{x}" y="118" width="{colw}" height="{h}" rx="6" fill="#f6f7f9" stroke="{c}" stroke-opacity=".45"/>')
        for j, it in enumerate(items):
            sub = it.startswith("·")
            svg.append(f'<text x="{x + (16 if sub else 9)}" y="{138 + j * 19}" font-size="{10 if sub else 10.8}" fill="{"#3b4552" if sub else "#14202b"}" font-weight="{400 if sub else 600}">{e(it.lstrip("· ") if sub else it)}</text>')
    svg.append('</svg>')
    return "<figure>" + "".join(svg) + "<figcaption>Estructura del repositorio del proyecto.</figcaption></figure>"


# ------------------------------------------------------------------ 07
def seccion07(D):
    D.sec("07", "Construir y validar", "Evidencias de la evaluación: proceso principal funcional, retroalimentación del cliente y cambios documentados respecto al alcance.")
    D.add("7.1 Objetivo, evidencias y condición para avanzar",
          "<p><b>Objetivo:</b> demostrar un proceso principal funcional y gestionar la retroalimentación del cliente.</p>"
          + table(["#", "Evidencia", "Dónde se encuentra", "Estado"], [
              ["1", "Desarrollo de prototipos (Figma)", "7.2 · Prototipo/Figma · enlaces a Figma", OK],
              ["2", "Aplicación parcial con un proceso principal completo (5 tareas)", "6.0 · 7.3 · Prototipo/Funcional/Version2", OK],
              ["3", "Código e historial de versiones (GitHub)", "7.4 · repositorio del proyecto", OK],
              ["4", "Pruebas con resultados y problemas identificados", "7.5 · Anexo B (informe completo)", OK],
              ["5", "Revisión con el cliente y SRS actualizado", "1.11 · 7.6 · SRS 0.4 aprobado", OK],
              ["6", "Registro de cambios y uso de IA", "7.7 · Anexo A", OK]], ["5%", "43%", "38%", "14%"])
          + note("<b>Condición para avanzar:</b> proceso principal funcional, con evidencia de revisión y cambios documentados respecto al alcance. El cumplimiento se resume en 7.8.", "ok"))

    D.add("7.2 Evidencia 1 · Prototipos en Figma",
          "<p>Las pantallas y guías de ambas versiones están montadas en un archivo de Figma, con una página por versión: el tablero de pantallas y la guía de interfaz de cada una.</p>"
          + table(["Recurso", "Enlace o ubicación"], [
              ["Figma · prototipo v2.2 (17 pantallas y guía de 13 páginas)", link(FIG2)],
              ["Figma · prototipo v1 (13 pantallas y guía)", link(FIG1)],
              ["Documentos de Figma", "Prototipo/Figma/Version1/Prototipo_v1_Figma.pdf · Prototipo/Figma/Version2/Prototipo_v2_Figma.pdf"]], ["36%", "64%"])
          + fig(IMG / "fig_v2_board.png", "Tablero «Rehabilita Agenda · Prototipo v2.2» en Figma (17 pantallas).", "86%"))
    D.add("7.2 Guía de interfaz v2.2 en Figma",
          fig(IMG / "fig_v2_guide.png", "Documento Guia_de_Interfaz_v2.pdf montado en Figma (13 páginas).", "100%"), False)

    D.add("7.3 Evidencia 2 · Aplicación parcial con el proceso principal completo",
          "<p>El prototipo funcional cubre de punta a punta el proceso principal con cinco tareas (detalle y capturas en 6.0). Se abre en cualquier navegador actual, sin instalación, con datos ficticios.</p>"
          + table(["#", "Tarea", "Qué demuestra", "Pruebas"], [[str(i), f"<b>{t}</b>", d.split(". ")[0] + ".", p] for i, (t, d, r, p, *_x) in enumerate(TAREAS, 1)], ["5%", "25%", "48%", "22%"])
          + note(f"Resultado: {PQA} de {NQA} pruebas automatizadas aprobadas sobre la versión v2.2 (ver 7.5 y Anexo B).", "ok"))

    D.add("7.4 Evidencia 3 · Código e historial de versiones (GitHub)",
          f"<p>Repositorio del proyecto: <b>{link(GITHUB)}</b>. Contiene los prototipos, la documentación, las pruebas automatizadas y los scripts que regeneran cada documento. Se distribuye con licencia de <b>uso exclusivamente educativo</b> y un README con la descripción del proyecto.</p>"
          + estructura_svg())
    D.add("7.4 Historial de versiones del desarrollo",
          table(["Versión", "Fecha", "Cambios principales", "Origen"], [
              ["Prototipo v1", "3 nov 2026", "Agenda sin empalmes, reservar ≠ consumir, paquetes y abonos por compra, historial, roles simulados. Sin penalización.", "Entrevista (FUE-03)"],
              ["Prototipo v2", "29 nov 2026", "Regla de 4 horas; «¿quién cancela?» con hora del aviso y vista previa; descuento único con tipo; reversión; simulador.", "SC-01 (FUE-07)"],
              ["Prototipo v2.1", "29 nov 2026", "Correcciones de accesibilidad COR-03 a COR-05 detectadas por las pruebas.", "Pruebas"],
              ["Prototipo v2.2", FAPR, "Reprogramación tardía (PC-11) con vista previa; textos de PC-10, PC-12 y PC-13; patrón del teléfono corregido.", "Aceptación (FUE-08)"],
              ["SRS 0.3 → 0.4", "3 → 29 nov", "Regla de 4 h, RF-25 a RF-27, CA/CP-15 a 22.", "SC-01"],
              ["SRS 0.4 aprobado", FAPR, "PC-10 a PC-13 decididos; RN-26, RN-27; CA-23 a CA-25; CP-23 a CP-26; RF-24 con criterio de aceptación.", "FUE-08"],
              ["Pruebas", "29 → 30 nov", "42 casos (ronda 1: 37/42; final: 42/42) → 48 casos en v2.2 (48/48).", "Esta fase"]], ["16%", "13%", "53%", "18%"])
          + note("El historial de commits del repositorio refleja estas versiones al publicarse; cada documento puede regenerarse con los scripts de la carpeta Herramientas.", ""), False)

    D.add("7.5 Evidencia 4 · Pruebas con resultados y problemas identificados",
          kv([["Batería", f"{NQA} casos automatizados (fiabilidad e interfaz) más una verificación de seguridad, ejecutados con Chrome sobre la v2.2."],
              ["Resultado", f"<b>{PQA} / {NQA} aprobados</b> · 0 errores de ejecución · 300 operaciones de estrés sin violar invariantes."],
              ["Ronda 1 (v2)", "37 de 42: 2 defectos reales y 3 criterios de prueba mal planteados."],
              ["Ronda v2.2", "6 casos nuevos para las decisiones del cliente (PF-28 a PF-33): reprogramación tardía, aviso capturado después y reversión."]])
          + "<h3>Problemas identificados y su atención</h3>"
          + table(["ID", "Problema", "Atención", "Estado"], [
              ["COR-01", "Cancelación del centro mostrada como «a tiempo».", "Etiqueta «Cancelada sin descuento».", OK],
              ["COR-02", "Vista previa sin restar el descuento.", "Se resta la sesión descontada.", OK],
              ["COR-03", "Campo sin etiqueta asociada.", "Etiqueta agregada.", OK],
              ["COR-04/05", "Contraste por debajo de 4.5:1.", "Colores ajustados (5.23:1 y 5.27:1).", OK],
              ["AJ-01 a 03", "Criterios de prueba mal planteados.", "Batería ajustada.", OK],
              ["VER-01 a 04", "Verificación en el flujo integrado y restauración de RF-24.", "Se ejecutarán con el entorno de servidor.", PEND]], ["12%", "40%", "34%", "14%"])
          + note("El informe completo de pruebas (fiabilidad, interfaz, historial de correcciones y diagnóstico) se reproduce en el <b>Anexo B</b>.", "ok"))

    D.add("7.6 Evidencia 5 · Revisión con el cliente y SRS actualizado",
          table(["Fecha", "Revisión", "Resultado"], [
              ["3 nov 2026", "Entrevista P01–P20 (FUE-03)", "Acepta las reglas para preparar el prototipo."],
              ["Tras la minuta 0.3", "Solicitud de cambio SC-01 (FUE-07)", "Pide la regla de 4 horas; el equipo responde con viabilidad, ejemplos e impacto (1.9, 1.10)."],
              ["29 nov 2026", "Informe rápido v2, SRS 0.4, cambios CR-01 a CR-18 y prototipo", "Se envían para revisión."],
              [FAPR, "Respuesta al informe (FUE-08)", "<b>Aprobación formal</b> de SC-01, PC-10 a PC-13, RF-24 y plan de 10.5 semanas, con verificaciones pendientes."]], ["16%", "38%", "46%"])
          + "<h3>Cambios en el SRS por la aprobación</h3>"
          + table(["Decisión", "Cambio en el SRS 0.4", "Sección"], [
              ["SC-01 · PC-10", "RN-20 precisa «solo paquetes de 5 y 10»; sesión individual sin descuento; SUP-05 confirmada.", "3.7.2, 2.5"],
              ["PC-11", "Nueva RN-26; RF-07 modificado; transición «reprogramar» actualizada; CA-24 y CP-23.", "3.2, 3.7.2, 3.8"],
              ["PC-12", "Nueva RN-27 (hora del aviso y de captura); CA-25 y CP-24.", "3.7.2, 3.8"],
              ["PC-13", "RN-25 y PER-21 pasan a confirmados; CP-25.", "3.7.1, 3.7.2, 3.8"],
              ["RF-24", "RPO/RTO confirmados; nuevo CA-23 y CP-26 con verificación pendiente.", "3.2, 3.6, 3.8, 3.9"],
              ["Estado", "SRS 0.4 aprobado; historial «0.4 · aprobada»; PEN-09 cerrado.", "Datos generales, 3.9"]], ["15%", "65%", "20%"]), True)
    D.add("7.6 Cambios documentados respecto al alcance",
          table(["Aspecto del alcance", "Minuta 0.3 (antes)", "Minuta 0.4 aprobada (ahora)"], [
              ["Cancelación tardía", "Sin consecuencia", "Paquetes: −1 sesión con menos de 4 h"],
              ["Inasistencia", "Sin consecuencia", "Paquetes: −1 sesión"],
              ["Sesión individual", "—", "Manejo actual, sin descuento (PC-10)"],
              ["Reprogramación con menos de 4 h", "Sin regla", "Paciente: cancelación tardía · Centro: sin descuento (PC-11)"],
              ["Hora que cuenta", "—", "Aviso del paciente; se guarda la de captura (PC-12)"],
              ["Excepciones", "Correcciones con motivo", "Reversión por administración con quién, cuándo y por qué (PC-13)"],
              ["Recuperación (RF-24)", "RPO/RTO por acordar", "RTO ≤ 4 h hábiles, sin pérdida de operaciones confirmadas"],
              ["Plan", "10 semanas", "10.5 semanas (entrega 5: 1.5 semanas)"]], ["28%", "30%", "42%"])
          + note("Cada cambio tiene su identificador en el Anexo A (CR-01 a CR-18) y en esta sección para las decisiones de FUE-08. Lo no aprobado no se implementa.", ""), False)

    D.add("7.7 Evidencia 6 · Registro de cambios y uso de IA",
          table(["Registro", "Contenido", "Ubicación"], [
              ["Cambios de la versión 2", "CR-01 a CR-18 aprobados por el cliente.", "Anexo A · Cambios_realizados_v2.pdf"],
              ["Cambios por la aceptación", "Decisiones PC-10 a PC-13 y RF-24; prototipo v2.2; RN-26, RN-27; CA-23 a CA-25; CP-23 a CP-26.", "1.11 · 5.10 · 7.6"],
              ["Correcciones del prototipo", "COR-01 a COR-05 y ajustes de pruebas AJ-01 a AJ-03.", "7.5 · Anexo B"],
              ["Versiones", "Prototipo v1 → v2.2; SRS 0.3 → 0.4 aprobado.", "7.4"]], ["24%", "50%", "26%"])
          + "<h3>Uso de inteligencia artificial</h3><p>Durante esta fase el equipo se apoyó en herramientas de inteligencia artificial como asistencia en la elaboración del prototipo, en la organización de este documento y en la actualización de los cambios. Las propuestas obtenidas se revisaron, ajustaron y validaron por el equipo antes de incorporarse; las decisiones de alcance y la responsabilidad del contenido final corresponden al equipo.</p>")

    D.add("7.8 Verificación de la condición para avanzar",
          table(["Condición", "Evidencia", "Resultado"], [
              ["Proceso principal funcional", f"Cinco tareas implementadas en el prototipo v2.2 (6.0); {PQA}/{NQA} pruebas aprobadas.", OK],
              ["Evidencia de revisión", "Aceptación formal del cliente (FUE-08, 1.11) y registro en la minuta (5.10).", OK],
              ["Cambios documentados respecto al alcance", "Anexo A, 7.6 y SRS 0.4 aprobado con su historial.", OK]], ["28%", "58%", "14%"])
          + note("<b>Conclusión:</b> se cumple la condición para avanzar a la construcción de la entrega 5. Quedan como seguimiento las verificaciones VER-01 a VER-04 en el sistema integrado, que se compartirán con el cliente en el hilo de Slack.", "ok"))


# ------------------------------------------------------------------ B
def seccion_b(D, n_pages):
    D.sec("B", "Anexo · Informe de pruebas del prototipo", "Documento completo de la fase de pruebas: fiabilidad, interfaz, historial de correcciones y diagnóstico del prototipo v2.2.")
    D.add("B.1 Informe de pruebas (documento completo)",
          f"<p>Las páginas siguientes reproducen íntegro el documento <b>Pruebas/PruebasFasePrototipo/Pruebas_Prototipo_v2.pdf</b> ({n_pages} páginas), con su propia portada, índice y numeración «n / {n_pages}».</p>"
          + kv([["Resultado", f"{PQA} de {NQA} pruebas aprobadas sobre el prototipo v2.2"], ["Contenido", "01 Resumen y método · 02 Fiabilidad · 03 Interfaz · 04 Historial de correcciones y de cambios · 05 Diagnóstico · Cierre"], ["Pendiente", "VER-01 a VER-04 en el sistema integrado (CA-23 incluido)"]]))
