"""502-B v3 · Documento guía de la entrega final, unificado.

Parte propia (índice dinámico): presentación, trayectoria, minuta de cierre con la aceptación del cliente,
requisitos (SRS 1.1), prototipo v3.0, pruebas, plan y evidencias. Anexos insertados como PDF:
A · SRS 1.1 · B · Pruebas del prototipo v3.0 · C · Cambios realizados v3 · D · Informe de la entrega final (enviado al cliente).

Orden: pruebas_v3.py → build_qa_v3.py → build_v3_1.py → build_502_v3.py
"""
import re, json
import pymupdf
import build_v3_1 as B3
from pitch_v3_data import SCENES as _SC
DEMO = [x for x in _SC if x.get("io")]
DEMO_SLIDE = {"login": "03_login.png", "pacientes": "04_pacientes.png", "citas": "05_citas.png", "paquetes": "06_paquetes.png", "regla": "07_regla.png"}
DEMO_AC = {"login": "AC-09 · cumple", "pacientes": "AC-01, AC-11 · cumple", "citas": "AC-01, AC-08 · cumple", "paquetes": "AC-01, AC-06, AC-11 · cumple", "regla": "AC-02 a AC-04, AC-07 · cumple"}
from common import *

V3DIR = ROOT / "Documentacion/Informes/Version3"
OUT = V3DIR / "502_B_2_v3.pdf"
QA3 = ROOT / "Pruebas/PruebasPrototipoV3"
CAP = QA3 / "capturas"
T3 = json.loads((QA3 / "resultados/resultados_v3.json").read_text(encoding="utf-8"))
R3 = T3["resultados"]; N3, P3 = len(R3), sum(r["ok"] for r in R3)
AC30 = json.loads((ROOT / "Pruebas/PruebasAceptacionV3_0/resultados_aceptacion_v3_0.json").read_text(encoding="utf-8"))
RES = B3.RES
FECHA = "10 de diciembre de 2026"  # fecha de esta edición (el SRS 1.1 conserva la suya)
PAGES_V3 = "https://tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/v3/"
TAG = "v3.0-entrega"
COMMIT_ENTREGA = None  # se completa con el commit de la etiqueta después de subirla
SLIDES = ROOT / "Presentacion/assets/diapositivas"; DEMO_IMG = ROOT / "Presentacion/assets/demo"
CAP30 = ROOT / "Pruebas/PruebasAceptacionV3_0"
TEAM = [["Sánchez Aguilar Luis Angel", "Líder y desarrollador"], ["López Osorio Haniel", "Gestor y desarrollador"],
        ["Martínez Cesar Zaid", "Desarrollador"], ["Álvarez Olivera Irving Damian", "Desarrollador"]]
DIF = '<span class="tag tp">CERRADO EN V3 · DE-01</span>'
OK = '<span class="tag tn">COMPLETADO</span>'
GITHUB = "https://github.com/Tyrfing831/Proyecto_ingenieria_de_softwere_eq2"
PAGES = "https://tyrfing831.github.io/Proyecto_ingenieria_de_softwere_eq2/"
FIGMA = "https://www.figma.com/design/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda"
COMMIT = "1e2f2cb3f4afb1f76272cfbc81aeb84ad557755e"
FIGMA_PROTO = "https://www.figma.com/proto/Rz7D9lTIutPmhFaO5O4RN1/Rehabilita-Agenda-%C2%B7-Prototipo-v2?node-id=21-3&starting-point-node-id=21%3A3"
import re as _re
_SRC = (Path(__file__).resolve().parent / "build_v3.py").read_text(encoding="utf-8")
CA_TXT = {m[0]: (m[1], m[4]) for m in _re.findall(r'\["(CA-\d\d)", "([^"]*)", "([^"]*)", "([^"]*)", "([^"]*)"\]', _SRC)}
CA_TXT["CA-26"] = ("RN-18, RF-06", "ERR-03 «El paciente ya tiene otra cita en ese bloque»; no se crea")
CA_TXT["CA-27"] = ("RF-01, RF-21, RN-29", "Cada persona entra con su cuenta, ve solo lo de su rol y cada movimiento lleva persona y rol")
CA_TXT["CA-28"] = ("RF-10, ERR-15", "Segundo intento de confirmar: «La cita ya está completada», sin segundo consumo")
ACC = '<span class="tag tn">ACEPTADO</span>'; PARC = '<span class="tag tm">PARCIAL</span>'; OPEN = '<span class="tag tm">ABIERTO</span>'; DONE = '<span class="tag tn">ATENDIDO</span>'

ANNEX = [("A", "SRS 1.1 · Especificación de requisitos", V3DIR / "SRS_502_B_v3.pdf", None),
         ("B", "Pruebas del prototipo v3.0", QA3 / "Pruebas_Prototipo_v3.pdf", None),
         ("C", "Cambios realizados v3 (CR-19 a CR-38)", V3DIR / "Cambios_realizados_v3.pdf", None),
         ("D", "Informe de la entrega final (enviado al cliente el 8 dic 2026)", V3DIR / "Informe_Version3_Rehabilita_Agenda.pdf", "Anexo · SRS 1.0 completo"),
         ("E", "Antecedente v2 · Evidencia de entrevistas en Slack", ROOT / "Documentacion/Informes/Version2/502_B_2_v2.pdf", (7, 28)),
         ("F", "Antecedente v2 · Método y métricas de calidad", ROOT / "Documentacion/Informes/Version2/502_B_2_v2.pdf", (53, 57)),
         ("G", "Antecedente v2 · Plan de desarrollo", ROOT / "Documentacion/Informes/Version2/502_B_2_v2.pdf", (58, 63)),
         ("H", "Antecedente v2 · Prototipo v2.2: UML, funciones e interfaz", ROOT / "Documentacion/Informes/Version2/502_B_2_v2.pdf", (70, 100))]
FIRST = {}  # primera página (base 0) de los anexos que toman solo un tramo de otro PDF


class Doc:
    def __init__(s): s.secs = []; s.n = 0
    def sec(s, num, title, sub): s.secs.append({"num": num, "title": title, "sub": sub, "items": [], "id": f"sec{len(s.secs)}"})
    def add(s, title, html, brk=False): s.n += 1; s.secs[-1]["items"].append({"id": f"s{s.n}", "title": title, "html": html, "brk": brk})


def quote(title, paras):
    return f'<div class="qa"><div class="q"><span class="h">{title}</span></div><div class="a">' + "".join(f"<p>{x if '<br>' in x else e(x)}</p>" for x in paras) + "</div></div>"


def module(r):
    i = r["id"]
    if i.startswith(("SES", "SEG")): return {"SES": "Sesión y cuentas", "SEG": "Seguridad"}[i[:3]]
    if i.startswith("MOD"): return r["tipo"]
    return "Regresión v2.2 (agenda, atención, pagos, robustez, interfaz)"


def build():
    D = Doc()
    # ---------------- 00 PRESENTACIÓN
    D.sec("", "Presentación", "Resumen del proyecto, estado de la entrega, equipo y guía de lectura.")
    D.add("Resumen del proyecto", "<p><b>Rehabilita Agenda</b> es una aplicación web interna para un centro de rehabilitación (ficticio): reúne pacientes, citas con terapeutas, paquetes de sesiones y pagos, para que recepción, terapeutas y administración trabajen con la misma información. Resuelve los problemas que describió el cliente: horarios encimados, cancelaciones sin actualizar, sesiones que no cuadran y abonos sin referencia, y aplica la <b>regla de 4 horas</b> que pidió para los paquetes.</p>"
          + kv([["Estado de la entrega", f"<b>Entrega final aceptada parcialmente</b> por el cliente el 8 de diciembre de 2026 (FUE-12): AC-01 a AC-08 y AC-11 aceptados; AC-09 (cuentas) y AC-10 (restauración en servidor) parcialmente. Sobre el prototipo v3.0, que es el que se demuestra, las mismas pruebas de aceptación cumplen {AC30['pasos_ok']} de {AC30['pasos']} pasos (sección 5.1)."],
                ["Versión entregada", f"Prototipo v3.0 · etiqueta <b>{TAG}</b> en GitHub · SRS 1.1 (Anexo A) · {P3}/{N3} pruebas del prototipo v3.0. La v2.2 aceptada se conserva como antecedente."],
                ["Aplicación y código", f'Aplicación: <a href="{PAGES_V3}">{PAGES_V3}</a> · código: <a href="{GITHUB}">{GITHUB}</a> · cuentas en la sección 4.2.'],
                ["Siguiente incremento", "Lo que requiere servidor (inicio de sesión verificado, datos compartidos entre las dos computadoras y la tableta, restauración medida) se difiere al siguiente incremento por decisión ejecutiva del equipo (DE-01, sección 2.2)."]])
          + note("Material educativo: el cliente (Miguel Herrera) es un personaje interpretado por el docente y todos los datos son ficticios. Es una guía de referencia, no un sistema para operar.", "warn"), True)
    D.add("Equipo y partes interesadas", table(["Integrante", "Rol"], TEAM, ["50%", "50%"])
          + table(["Parte interesada", "Papel"], [["Mario Alberto Moreno Rocha", "Docente; interpreta al cliente en Slack"], ["Miguel Herrera (personaje)", "Administrador del centro; acepta el funcionamiento"], ["Recepción, terapeutas y administración", "Usuarios previstos, cada uno con su cuenta"]], ["50%", "50%"]))
    D.add("Cómo leer este documento", table(["Sección", "Contenido"], [
        ["01", "Trayectoria: versiones, decisiones y fuentes FUE-01 a FUE-13."], ["02", "Minuta de cierre: decisiones de la entrega final y decisiones ejecutivas, aceptación del cliente por caso, precisiones, pendientes conocidos y su impacto."],
        ["03", "Requisitos del SRS 1.1 y qué cambió respecto al 1.0."], ["04", "Prototipo v3.0: instrucciones de uso, cuentas y la demostración de las cinco tareas con datos de entrada, prueba y resultado."],
        ["05", "Pruebas: aceptación sobre la v3.0 con evidencia, criterios CA-01 a CA-28 cumplidos, fallidos y sin probar, aceptación de la v2.2, pruebas por módulo y vulnerabilidades."], ["06", "Plan del siguiente incremento con responsable y fecha."],
        ["07", "Evidencias, versión entregada, alcance comprobado, registro final de todos los aspectos de las versiones 1 a 3 y declaración de uso de IA."], ["Anexos A–H", "A–D: SRS 1.1, informe de pruebas v3.0, cambios v3 e informe de la entrega final, completos. E–H: antecedentes de la v2 (entrevistas, método y métricas, plan de desarrollo y UML del prototipo)."]], ["16%", "84%"])
          + "<p class='small'>Códigos: FUE fuente · RF/RN/ERR requisito, regla y error · CA/CP criterio y caso de prueba · AC prueba de aceptación · SES/MOD/SEG pruebas del prototipo v3.0 · PEN pendiente · DE decisión ejecutiva · CR cambio · V vulnerabilidad · COR corrección.</p>")

    # ---------------- 01 TRAYECTORIA
    D.sec("01", "Trayectoria del proyecto", "De la entrevista a la entrega final: versiones, decisiones del cliente y fuentes.")
    D.add("1.1 Versiones", table(["Versión", "Fecha", "Hito", "Fuente"], [
        ["v1 · SRS 0.3", "3 nov 2026", "Entrevista P01–P20; prototipo v1 sin penalización.", "FUE-01 a FUE-03"],
        ["v2 · SRS 0.4", "29 nov 2026", "Solicitud SC-01: regla de 4 horas para paquetes; prototipo v2/v2.1.", "FUE-07"],
        ["v2 aprobada", "30 nov 2026", "Aceptación de SC-01 y PC-10 a PC-13; prototipo v2.2; 48/48 pruebas.", "FUE-08"],
        ["v3 · SRS 1.0", "8 dic 2026", "Decisiones de cierre (cuentas, traslapes, sobrepagos, devoluciones); pruebas de aceptación AC-01 a AC-11.", "FUE-09 a FUE-11"],
        ["v3 · SRS 1.1", "9 dic 2026", f"Aceptación funcional parcial; prototipo v3.0 con cuentas individuales y OBS-01; {P3}/{N3} pruebas.", "FUE-12, FUE-13"],
        ["<b>v3.0 · entrega</b>", "<b>10 dic 2026</b>", f"<b>Aceptación AC-01 a AC-11 repetida sobre la v3.0 ({AC30['pasos_ok']}/{AC30['pasos']}); decisiones ejecutivas DE-01 y DE-02; Figma navegable; presentación final.</b>", "<b>Equipo 2</b>"]], ["14%", "12%", "56%", "18%"])
          + fig(SLIDES / "09_evolucion.png", "Escena «Cambios y evolución» de la presentación final: las tres versiones y las aceptaciones del cliente.", "92%"), True)
    D.add("1.2 Fuentes", table(["ID", "Fuente", "Fecha"], [
        ["FUE-01 a FUE-03", "Planteamiento, preguntas P01–P20 y respuestas del cliente (Slack)", "31 oct – 3 nov 2026"], ["FUE-04 a FUE-06", "Lineamientos del docente, prototipos y plantilla SRS", "Nov 2026"],
        ["FUE-07", "Solicitud de cambio SC-01 (regla de 4 horas)", "Nov 2026"], ["FUE-08", "Aceptación de SC-01 y decisiones PC-10 a PC-13", "30 nov 2026"],
        ["FUE-09 · FUE-10", "Preguntas de cierre del líder y respuesta del cliente («Confirmo los cinco puntos»)", "Dic 2026"], ["FUE-11", "Plantilla SRS con guía de implementación mediante LLM", "Dic 2026"],
        ["FUE-12", "Aceptación funcional parcial del prototipo v2.2", "8 dic 2026, 21:17"], ["FUE-13", "Precisiones a la aceptación: datos compartidos, historial por persona y OBS-01", "8 dic 2026"]], ["18%", "60%", "22%"])
          + note("Precedencia: FUE-12 prevalece sobre FUE-10, FUE-08, FUE-07 y FUE-03 en lo que decide; FUE-13 precisa condiciones sin contradecir fuentes anteriores.", ""))

    # ---------------- 02 MINUTA DE CIERRE
    D.sec("02", "Minuta de cierre", "Decisiones de la entrega final, aceptación funcional del cliente por caso, precisiones y pendientes.")
    D.add("2.1 Registro de la minuta", kv([["Proyecto", "Rehabilita Agenda · grupo 502-B · equipo 2"], ["Revisión", "Hilo de Slack: preguntas de cierre (FUE-09), respuesta (FUE-10), informe de la entrega final (8 dic 2026) y respuesta del cliente (FUE-12) y precisiones a la aceptación (FUE-13)."],
        ["Versión revisada por el cliente", f"Prototipo v2.2 (Rehabilita_Agenda_v2.html): {RES['pasos_ok']} de {RES['pasos']} pasos de aceptación con el resultado esperado."],
        ["Participantes", "Miguel Herrera (cliente, personaje del docente) · Sánchez Aguilar Luis Angel (líder) · López Osorio Haniel (gestor) · equipo 2"],
        ["Resultado", "<b>Aceptación funcional parcial</b>: AC-01 a AC-08 y AC-11 aceptados; AC-09 y AC-10 parcialmente. El cliente se reservó dos decisiones de operación (matriz definitiva de permisos y plazo de conservación de datos); mientras las toma, se aplica la decisión ejecutiva DE-02."],
        ["Alcance de la decisión", "El cliente decide sobre el funcionamiento acordado; la evaluación académica corresponde al profesor (FUE-10)."],
        ["Fecha de registro", FECHA]]), True)
    D.add("2.2 Decisiones de la entrega final (FUE-10) y decisiones ejecutivas", table(["ID", "Punto", "Decisión", "Requisitos", "Estado"], B3.DECISIONES + [
        ["<b>DE-01</b>", "Decisión ejecutiva del equipo (10 dic 2026)", "La versión 3 se entrega y se cierra con el prototipo v3.0. Todo lo que requiere servidor (inicio de sesión verificado en servidor, datos compartidos entre las dos computadoras y la tableta, restauración medida en ≤ 4 h hábiles, repetición en el sistema integrado, usabilidad y rendimiento con tres usuarios) se difiere al siguiente incremento, con responsable y fecha (sección 6.1).", "PEN-03, PEN-10 a PEN-15 · RF-01, RF-24 · REN-01 a REN-03 · CAL-04", '<span class="tag tn">VIGENTE</span>'],
        ["<b>DE-02</b>", "Decisión ejecutiva del equipo (10 dic 2026)", "Mientras el cliente define la matriz de permisos y el plazo de conservación (PC-04, PC-05), se aplica la matriz propuesta por el equipo (PER-01 a PER-21) y no se borra ningún dato administrativo.", "PEN-02 · PER-01 a PER-21 · DAT-01 a DAT-11", '<span class="tag tn">VIGENTE</span>']], ["7%", "15%", "44%", "24%", "10%"])
          + note("Las decisiones ejecutivas no cambian lo que el cliente aceptó (FUE-12); ordenan cuándo y cómo se atiende lo que falta. Por eso, en esta versión los pendientes aparecen como «Cerrado en v3 · DE-01», cada uno con el requisito que afecta y su impacto (sección 2.5).", ""))
    D.add("2.3 Aceptación funcional por caso (FUE-12)", table(["Caso", "Escenario", "Decisión del cliente", "Condición del cliente y cómo se atiende"], [[c["id"], c["titulo"], PARC if c["id"] in B3.ACEPT else ACC, B3.ACEPT.get(c["id"], ("", "—"))[1].replace("falta la verificación en servidor (PEN-10)", "la verificación en servidor se difiere por DE-01 (PEN-10)").replace("(PEN-12).", "(PEN-12, diferido por DE-01).")] for c in RES["casos"]], ["8%", "40%", "13%", "39%"])
          + note("El cliente confirmó en particular: la cancelación exactamente 4 h antes conserva la sesión; la cancelación tardía descuenta una sola sesión; la reprogramación aplica la regla según quién la solicita; Administración revierte un descuento dejando el motivo.", "ok"), True)
    D.add("2.4 Precisiones a la aceptación y cómo se atienden (FUE-13)", table(["Precisión", "Acción del equipo", "Dónde", "Estado"], [
        ["Para aceptar el sistema en operación, verificar los datos compartidos entre las dos computadoras y la tableta.", "Se registra como condición de aceptación en operación; requiere el servidor y la base de datos compartida. Diferido al siguiente incremento por DE-01.", "PEN-13 · CR-37", DIF],
        ["AC-09: además del inicio de sesión con una cuenta por persona, el historial deberá identificar quién realizó cada operación.", "Prototipo v3.0: usuario y PIN por persona; cada movimiento lleva persona y rol, también el inicio y cierre de sesión (AC-09 cumple sobre la v3.0). La verificación en servidor se difiere por DE-01.", "RF-01, RF-21, CA-27 · SES-01 a SES-12 · PEN-10", DONE],
        ["OBS-01: al confirmar por segunda vez una atención, mostrar «La cita ya está completada».", "Programado e implementado en el prototipo v3.0 (ERR-15); sigue sin generar un segundo consumo.", "RF-10, ERR-15, CA-28 · PF-18", DONE]], ["32%", "36%", "20%", "12%"]))
    D.add("2.5 Pendientes conocidos y limitaciones", "<p>Lista completa de lo que no se cubre en esta versión. Para cada punto se indica el requisito o proceso que afecta y su impacto para el cliente. Todos quedan diferidos al siguiente incremento por la decisión ejecutiva DE-01 (DE-02 en el caso de PEN-02), con responsable y fecha.</p>"
          + table(["ID", "Pendiente", "Requisito o proceso afectado", "Impacto para el cliente", "Responsable · fecha", "Estado"], [[f"<b>{p[0]}</b>", p[1], p[2], p[3], f"{p[4]} · {p[5]}", DIF.replace("DE-01", "DE-02") if p[0] == "PEN-02" else DIF] for p in B3.PENDS], ["6%", "22%", "17%", "28%", "15%", "12%"])
          + table(["ID", "Limitación aceptada o conocida", "Estado"], [[f"<b>{l[0]}</b>", l[1] + " " + l[3], l[4]] for l in B3.LIMS], ["8%", "78%", "14%"]), True)
    D.add("2.6 Condiciones para la aceptación en operación", "<ol><li>Datos compartidos entre las dos computadoras y la tableta, con tres usuarios simultáneos (PEN-13, FUE-13).</li><li>Inicio de sesión con cuenta individual verificado en el servidor, también en la tableta, y historial por persona (PEN-10, AC-09).</li><li>Restauración en el servidor en ≤ 4 h hábiles sin perder operaciones confirmadas, recuperando cita, descuento y saldo (PEN-12, AC-10).</li><li>Repetir en el sistema integrado los casos aceptados en el prototipo (PEN-11).</li><li>Decisiones del cliente sobre la matriz definitiva de permisos y el plazo de conservación de datos (PEN-02; mientras tanto rige DE-02).</li></ol>"
          + note("La aceptación actual se basa en pruebas con datos ficticios (FUE-13). Las condiciones 1 a 4 se atienden en el siguiente incremento (DE-01).", "warn"))
    D.add("2.7 Transcripción de la aceptación y sus precisiones", quote("FUE-12 · Aceptación funcional del cliente (8 dic 2026, 21:17)", B3.FUE12) + quote("FUE-13 · Precisiones a la aceptación (8 dic 2026)", B3.FUE13) + "<p class='small'>Transcritas sin cambios. Las preguntas de cierre (FUE-09) y la respuesta FUE-10 están en el Anexo A (SRS 1.1, Anexo D) y en el Anexo D (informe).</p>", True)

    # ---------------- 03 REQUISITOS
    D.sec("03", "Requisitos · SRS 1.1", "Resumen del alcance y de las reglas; el SRS completo está en el Anexo A.")
    D.add("3.1 Alcance y reglas clave", table(["Tema", "Requisito"], [
        ["Agenda", "Bloques de 1 h (50 min + 10 de preparación), L–V 9–18 con descanso 13–14; 3 terapeutas y 2 espacios; sin empalmes de terapeuta, espacio ni paciente (RN-18); reservas de hoy a 30 días."],
        ["Sesiones", "Reservar compromete; confirmar consume (RF-10). Un solo descuento por cita (RN-21)."],
        ["Regla de 4 horas", "Paquetes de 5 y 10: cancelar con 4 h exactas o más conserva la sesión; con menos o inasistencia se descuenta 1; si cancela o reprograma el centro, no hay descuento; sesión individual sin descuento (RN-20, RN-26, PC-10)."],
        ["Pagos", "Abonos por compra que no superan el saldo (RN-28); devoluciones fuera del sistema; precios históricos inmutables."],
        ["Cuentas e historial", "Cada persona con su cuenta, también en la tableta (RF-01); cierre tras 5 min sin uso y bloqueo por intentos (RN-29); el historial identifica persona y rol (RF-21)."],
        ["Recuperación", "No perder operaciones confirmadas y recuperar en ≤ 4 h hábiles (RF-24)."],
        ["Fuera de alcance", "Expediente clínico, anticipo y pagos por etapas, cobros reales, mensajes automáticos (RES-10 a RES-12)."]], ["18%", "82%"]), True)
    D.add("3.2 Cambios del SRS 1.0 al 1.1", table(["Elemento", "Cambio"], [
        ["Estado", "Aceptación funcional parcial registrada (FUE-12)."], ["RF-01", "Prototipo v3.0 con usuario y PIN; cierre por inactividad."], ["RF-10 · ERR-15", "Mensaje «La cita ya está completada» (OBS-01)."],
        ["RF-21", "Historial con persona y rol, incluidos inicio y cierre de sesión (FUE-13)."], ["RN-29", "Sesión e intentos: 5 min sin uso, 5 intentos y 60 s de bloqueo."], ["CA-27, CA-28 · CP-28, CP-29", "Criterios y casos de cuentas, historial y OBS-01."],
        ["PEN-10, PEN-12, PEN-13", "Parciales o condición de aceptación en operación; diferidos por DE-01 (10 dic)."], ["DEC-06, DEC-07", "Cuentas del prototipo y herramientas de demostración solo para Administración."]], ["28%", "72%"])
          + table(["Prefijo", "Rango vigente"], [["RF", "RF-01 a RF-27"], ["RN", "RN-01 a RN-29"], ["ERR", "ERR-01 a ERR-15"], ["CA · CP", "CA-01 a CA-28 · CP-01 a CP-29"], ["PEN", "PEN-01 a PEN-15"], ["CR", "CR-01 a CR-38"]], ["30%", "70%"]))

    # ---------------- 04 PROTOTIPO v3.0
    D.sec("04", "Prototipo v3.0", "Qué cambió, instrucciones de uso y cuentas, y la demostración de las cinco tareas con datos de entrada, prueba y resultado.")
    D.add("4.1 Qué cambió respecto a la v2.2", table(["Cambio", "Origen", "Prueba"], [
        ["Inicio de sesión con usuario y PIN de 4 dígitos; cinco cuentas (Miguel, Elena, Ana, Diego, Sofía)", "AC-09 (FUE-12) · DEC-06", "SES-01 a SES-07"],
        ["Cierre de sesión tras 5 minutos sin uso (tableta compartida)", "RN-29", "SES-08"], ["Cada terapeuta ve y confirma solo sus citas", "PER-04, PER-07", "SES-03, SES-12"],
        ["Historial con persona y rol; inicio y cierre de sesión registrados", "FUE-13 · RF-21", "SES-09, SES-11"], ["«La cita ya está completada» al confirmar dos veces", "OBS-01 (FUE-13)", "PF-18"],
        ["Reloj de demostración y reinicio solo para Administración; bloqueo por intentos persistente", "Revisión de seguridad · DEC-07", "SEG-05, SES-06"]], ["50%", "26%", "24%"])
          + note("La v2.2 aceptada se conserva sin cambios en Prototipo/Funcional/Version2 (es la que publica la página del repositorio). La v3.0 está en Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html, con su guía de interfaz (Guia_de_Interfaz_v3.pdf).", ""), True)
    D.add("4.2 Instrucciones de uso y cuentas de demostración", f'<p>En línea: <a href="{PAGES_V3}">{PAGES_V3}</a>. En local: abrir Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html en Chrome o Edge, sin instalación. Los datos son ficticios y se guardan en el navegador.</p>'
          + "<ol><li><b>Entrar:</b> escribir usuario y PIN (tabla siguiente). Tras 5 intentos fallidos la cuenta se bloquea 60 s; tras 5 minutos sin uso la sesión se cierra.</li><li><b>Registrar paciente</b> (Recepción): Pacientes → «Registrar paciente»; nombre, fecha de nacimiento y teléfono son obligatorios. Si se parece a otro, el sistema avisa antes de guardar.</li><li><b>Vender un paquete y abonar</b> (Recepción): en la ficha del paciente, «Adquirir paquete»; después, en Paquetes y pagos, registrar el abono con medio y referencia. No se aceptan abonos mayores al saldo.</li><li><b>Agendar</b> (Recepción): Agenda → «+ Nueva cita» (o «+ Reservar» en un horario libre); elegir paciente, fecha, bloque, terapeuta y espacio. Al llegar el paciente, registrar la llegada.</li><li><b>Confirmar la atención</b> (Terapeuta): en su agenda, confirmar la atención. Solo entonces se consume la sesión.</li><li><b>Cancelar o reprogramar</b> (Recepción): abrir la cita y elegir cancelar o reprogramar; capturar la hora del aviso. La vista previa indica si se conserva la sesión (4 h o más) o se descuenta.</li><li><b>Consultar el historial</b> (Administración): Movimientos muestra cada operación con persona, rol, hora y motivo. Administración también corrige pagos y revierte descuentos con motivo.</li><li><b>Salir:</b> «Cerrar sesión», arriba a la derecha.</li></ol>" + table(["Usuario", "Persona", "Rol", "PIN"], [["miguel", "Miguel Herrera", "Administración", "2580"], ["elena", "Elena Ramírez", "Recepción", "1357"], ["ana", "Ana López", "Terapeuta", "2468"], ["diego", "Diego Ruiz", "Terapeuta", "3691"], ["sofia", "Sofía Pérez", "Terapeuta", "4826"]], ["18%", "32%", "28%", "22%"])
          + note("PIN solo para la demostración; en el código se guardan como hash. El reloj de demostración (para recorrer el día) solo lo cambia Administración.", "warn")
          + '<div class="cols"><div>' + fig(CAP / "01_inicio_sesion.png", "Inicio de sesión.") + '</div><div>' + fig(CAP / "03_agenda_terapeuta.png", "Agenda de la terapeuta Ana López: solo sus citas.") + '</div></div>')
    D.add("4.3 Historial por persona y OBS-01", fig(CAP / "05_movimientos_con_persona.png", "Movimientos: cada operación con persona y rol, incluidos inicio y cierre de sesión.", "88%") + fig(CAP / "04_obs01_confirmar_dos_veces.png", "OBS-01: segundo intento de confirmar una atención.", "60%"), True)
    D.add("4.4 Demostración: cinco tareas con datos de entrada, prueba y resultado", "<p>Son las cinco tareas que se demuestran en la presentación final (escenas 3 a 7), grabadas sobre el prototipo v3.0 entregado. Cada una va de un inicio hasta un resultado verificable, con el rol y las reglas que corresponden. En cada tarea, a la izquierda, la escena de la presentación con los datos de entrada; a la derecha, el último cuadro del video con el resultado.</p>"
          + table(["#", "Tarea", "Rol (cuenta)", "Datos de entrada", "Prueba que se hizo", "Resultado obtenido", "Aceptación v3.0"], [
              [str(i + 1), e(sc["title"].split("·")[-1].strip()), e(sc["user"][0] + " · " + sc["user"][1]), e(sc["io"][0]), e(sc["io"][1]), e(sc["io"][2]), DEMO_AC[sc["key"]]] for i, sc in enumerate(DEMO)], ["4%", "12%", "13%", "21%", "20%", "18%", "12%"]), True)
    for i, sc in enumerate(DEMO):
        D.add(f"4.4.{i + 1} {sc['title']}", '<div class="cols"><div>' + fig(SLIDES / DEMO_SLIDE[sc["key"]], "Escena de la presentación: datos de entrada, prueba y resultado.") + '</div><div>' + fig(DEMO_IMG / f'{sc["video"]}_resultado.png', "Resultado al final del video de la tarea.") + "</div></div>"
              + "<ul>" + "".join(f"<li>{e(x)}</li>" for x in sc["points"]) + "</ul>", i % 2 == 0)

    # ---------------- 05 PRUEBAS
    D.sec("05", "Pruebas", "Aceptación sobre la v3.0 que se demuestra, criterios del SRS cumplidos, fallidos y sin probar, aceptación de la v2.2 que revisó el cliente, pruebas por módulo y vulnerabilidades. Detalle en los Anexos B y D.")
    acc_rows = []
    for c in RES["casos"]:
        acc_rows.append([c["id"], c["titulo"], f'{sum(s["ok"] for s in c["pasos"])} / {len(c["pasos"])}', PARC if c["id"] in B3.ACEPT else ACC])
    D.add("5.4 Pruebas de aceptación del prototipo v2.2 (revisadas por el cliente)", table(["Caso", "Escenario", "Pasos que cumplen", "Decisión del cliente"], acc_rows, ["8%", "56%", "14%", "22%"])
          + note(f'{RES["pasos_ok"]} de {RES["pasos"]} pasos con el resultado esperado en el prototipo v2.2 (reloj fijo {RES["reloj_fijo"]}). Evidencia: Pruebas/PruebasAceptacion y Anexo D.', ""), True)
    def acc30_row(c):
        ok, tot = sum(x["ok"] for x in c["pasos"]), len(c["pasos"])
        estado = '<span class="tag" style="background:#a33636">FALLA</span>' if ok < tot else (PARC if c.get("parcial") else '<span class="tag tn">CUMPLE</span>')
        caps = sorted({x["captura"].split("/")[-1] for x in c["pasos"] if x.get("captura")})
        return [f'<b>{c["id"]}</b>', e(c["requisitos"]), e(c["objetivo"]), f"{ok} / {tot} pasos como se esperaba" + (f'<br><span class="small">{e(c["nota"])}</span>' if c.get("nota") else ""), f"{len(caps)} captura(s); figura en 5.2", estado]
    cas = AC30["casos"]
    n_ok = sum(1 for c in cas if all(x["ok"] for x in c["pasos"]) and not c.get("parcial"))
    n_par = sum(1 for c in cas if all(x["ok"] for x in c["pasos"]) and c.get("parcial"))
    n_bad = sum(1 for c in cas if not all(x["ok"] for x in c["pasos"]))
    D.add("5.1 Pruebas de aceptación sobre la v3.0 entregada (misma versión que la demostración)",
          "<p>Para que la demostración y las pruebas de aceptación correspondan a la misma versión, los casos AC-01 a AC-11 se repitieron sobre el prototipo v3.0 con los mismos datos y el mismo reloj (" + AC30["reloj_fijo"] + "). La única diferencia es que cada rol entra con su propia cuenta y PIN, y AC-09 ahora prueba ese inicio de sesión. Ejecutado el " + AC30["ejecutado"][:10] + " en " + AC30["navegador"] + ".</p>"
          + table(["Caso", "Requisitos del SRS", "Resultado esperado", "Resultado obtenido", "Evidencia (capturas)", "Estado"], [acc30_row(c) for c in cas], ["7%", "20%", "27%", "20%", "16%", "10%"])
          + table(["Criterios", "Casos", "Detalle"], [
              ["<b>Cumplidos</b>", str(n_ok), "AC-01 a AC-09 y AC-11: flujo completo, cancelación tardía, exactamente 4 h, 3 h 59 min, reprogramación tardía, reversión, inasistencia y cancelación del centro, traslapes, cuentas individuales y reglas complementarias."],
              ["<b>Parciales</b>", str(n_par), "AC-10 (RF-24): la restauración con doble de prueba recupera cita, descuento y saldo; el RTO de 4 horas hábiles en un servidor real (CP-26) no se puede medir en el prototipo."],
              ["<b>Fallidos</b>", str(n_bad), "Ninguno." if n_bad == 0 else "Ver tabla anterior."],
              ["<b>Sin probar</b>", "0", "Ningún caso quedó sin ejecutar. Lo que requiere servidor se detalla por criterio en la sección 5.3."]], ["16%", "10%", "74%"])
          + note(f'{AC30["pasos_ok"]} de {AC30["pasos"]} pasos con el resultado esperado en el prototipo v3.0. Script, resultados (resultados_aceptacion_v3_0.json) y capturas en Pruebas/PruebasAceptacionV3_0. La corrida sobre la v2.2 (sección 5.4) se conserva sin cambios como historial de la aceptación del cliente.', "ok"), True)
    shots = []
    for c in cas:
        cp = [x["captura"] for x in c["pasos"] if x.get("captura")]
        if cp: shots.append(fig(CAP30 / cp[-1], f'{c["id"]} · {c["titulo"]}'))
    D.add("5.2 Evidencia de las pruebas de aceptación sobre la v3.0", "<p>Una captura por caso, tomada por el script en el paso que demuestra el resultado. El resto de las capturas está en Pruebas/PruebasAceptacionV3_0/capturas.</p>"
          + "".join('<div class="cols">' + "".join(f"<div>{x}</div>" for x in shots[k:k + 2]) + "</div>" for k in range(0, len(shots), 2)), True)
    st = {"P": '<span class="tag tn">CUMPLE</span>', "I": '<span class="tag tn">CUMPLE</span>', "X": PARC}
    rows = [[f"<b>{k}</b>", e(CA_TXT[k][0]), e(CA_TXT[k][1]), e(v[0]) + (" (inspección)" if v[1] == "I" else ""), st[v[1]]] for k, v in sorted(B3.CA_COV.items())]
    nP = sum(1 for v in B3.CA_COV.values() if v[1] in "PI"); nX = sum(1 for v in B3.CA_COV.values() if v[1] == "X")
    D.add("5.3 Criterios de aceptación del SRS 1.1: cumplidos, fallidos y sin probar", "<p>Cada criterio CA del SRS vigente (Anexo A) con la prueba que lo verifica en el prototipo v3.0: casos de aceptación AC (secciones 5.1 y 5.2) y pruebas automatizadas PF, SES y SEG (sección 5.5 y Anexo B, 75/75).</p>"
          + table(["Criterio", "Requisito", "Resultado esperado (SRS)", "Prueba y evidencia", "Estado"], rows, ["8%", "13%", "37%", "30%", "12%"])
          + table(["Resumen", "Criterios", "Detalle"], [["<b>Cumplidos</b>", str(nP), "Verificados con prueba ejecutada; CA-02, por inspección del selector de horario."],
              ["<b>Parciales</b>", str(nX), "CA-14 (sin corte de red real), CA-21 (la misma regla se verificó con otros datos de partida) y CA-23 (tiempo de recuperación en servidor). Diferidos por DE-01."],
              ["<b>Fallidos</b>", "0", "Ninguno."],
              ["<b>Sin probar</b>", "0 criterios CA", "Fuera de los CA quedan sin probar, por requerir servidor o personal real: CAL-04 (registrar una cita en 2 min o menos, PEN-14), REN-01 y REN-02 (2 s y 3 s con la red del centro, PEN-15), REN-03 y RES-04 (tres usuarios simultáneos, PEN-13) y CAL-05 (recuperación en 4 h hábiles o menos, PEN-12). Diferidos por DE-01."]], ["16%", "14%", "70%"]), True)
    mods = {}
    for r in R3: mods.setdefault(module(r), []).append(r)
    D.add("5.5 Pruebas del prototipo v3.0 por módulo", table(["Módulo", "Casos", "Pasan"], [[m, str(len(v)), f"{sum(x['ok'] for x in v)}/{len(v)}"] for m, v in mods.items()] + [["<b>Total</b>", f"<b>{N3}</b>", f"<b>{P3}/{N3}</b>"]], ["60%", "20%", "20%"])
          + table(["ID", "Prueba nueva de la v3.0", "Resultado"], [[r["id"], e(r["nombre"]), '<span class="tag tn">PASA</span>' if r["ok"] else '<span class="tag" style="background:#a33636">FALLA</span>'] for r in R3 if r["id"][:3] in ("SES", "MOD", "SEG") or r["id"] == "PF-18"], ["10%", "76%", "14%"])
          + note("Ronda 1: 73/75 (aviso de almacenamiento ausente en el inicio de sesión, PF-22 y SEG-03); corregido (COR-10). Ronda final: " + f"{P3}/{N3}.", "ok")
          + fig(SLIDES / "08_pruebas.png", "Escena «Pruebas» de la presentación final.", "86%"), True)
    D.add("5.6 Vulnerabilidades", table(["ID", "Severidad", "Hallazgo", "Estado"], [
        ["V-01", "Alta (inherente)", "Autenticación en el navegador: el PIN de 4 dígitos se recupera sin conexión a partir del hash (medido en milisegundos).", "Cerrado en v3 · DE-01 (servidor, PEN-10)"],
        ["V-02", "Alta (inherente)", "Permisos comprobados en el navegador; modificables con herramientas del desarrollador.", "Cerrado en v3 · DE-01 (servidor)"],
        ["V-03", "Media", "El reloj de demostración permitía evadir la regla de 4 horas.", "Corregido (COR-08)"], ["V-04", "Media", "El bloqueo por intentos se reiniciaba al recargar.", "Corregido (COR-07)"],
        ["V-05", "Baja", "Reiniciar datos disponible para cualquier rol.", "Corregido (COR-09)"], ["V-06", "Baja", "Aviso de almacenamiento ausente en el inicio de sesión.", "Corregido (COR-10)"],
        ["V-07", "Informativa", "Datos sin cifrar en el navegador (ficticios).", "Informativo"]], ["7%", "15%", "56%", "22%"])
          + note("Resistieron: inyección de HTML/JS en formularios y en el almacenamiento, datos manipulados, intentos de escalar privilegios, contaminación de objetos, entradas extremas y operaciones fuera del rol.", "ok"))

    D.secs[-1]["items"].sort(key=lambda it: it["title"][:3])  # 5.1 … 5.6 en orden

    # ---------------- 06 PLAN
    D.sec("06", "Plan y siguientes pasos", "Lo diferido por DE-01, con responsable y fecha propuesta para el siguiente incremento.")
    D.add("6.1 Hoja de ruta propuesta", table(["Paso", "Qué incluye", "Atiende", "Fecha propuesta"], [
        ["1 · Propuesta técnica", "Servidor, base de datos compartida, cuentas y reintentos con clave única.", "PEN-03", "2027-01-29"],
        ["2 · Servidor y cuentas", "Inicio de sesión verificado en el servidor; permisos por solicitud; datos compartidos entre los tres equipos.", "PEN-10, PEN-13", "2027-02-26"],
        ["3 · Sistema integrado", "Repetir los casos aceptados (4 h exactas, reprogramación tardía, reversión) y las baterías SES/SEG.", "PEN-11", "2027-03-12"],
        ["4 · Respaldo y rendimiento", "Prueba de restauración con medición del tiempo; rendimiento con tres usuarios.", "PEN-12, PEN-15", "2027-03-19"],
        ["5 · Usabilidad y cierre", "Prueba con el personal; decisiones del cliente sobre permisos y conservación.", "PEN-14, PEN-02", "2027-03-26"]], ["18%", "46%", "16%", "20%"])
          + note("Fechas propuestas por el equipo; dependen de la aprobación del siguiente incremento.", ""), True)

    # ---------------- 07 CONSTRUIR Y VALIDAR
    D.sec("07", "Construir y validar · entrega final", "Evidencias, versión entregada, alcance comprobado y declaración de uso de IA.")
    D.add("7.1 Evidencias", table(["Evidencia", "Dónde"], [
        ["Prototipos en Figma (v1, v2 y v3)", f'<a href="{FIGMA}?node-id=1-2">{FIGMA}</a> · Prototipo/Figma'],
        ["Prototipo navegable v3.0 en Figma (índice, 9 pantallas, 52 conexiones)", f'<a href="{FIGMA_PROTO}">{FIGMA_PROTO}</a> · iniciar en «00 · Índice»; cada botón y la barra lateral llevan a su sección'],
        ["Aplicación entregada (v3.0, en línea)", f'<a href="{PAGES_V3}">{PAGES_V3}</a> · cuentas en la sección 4.2 · guía de interfaz: Prototipo/Funcional/Version3/Guia_de_Interfaz_v3.pdf'],
        ["Código e historial de versiones", f'<a href="{GITHUB}">{GITHUB}</a> · la v2.2 aceptada sigue publicada en <a href="{PAGES}">{PAGES}</a>'],
        ["Versión entregada (demostración y pruebas de aceptación)", f'Etiqueta <b>{TAG}</b>' + (f' · commit <b>{COMMIT_ENTREGA[:7]}</b>' if COMMIT_ENTREGA else '') + f' (<a href="{GITHUB}/tree/{TAG}">{GITHUB}/tree/{TAG}</a>), {FECHA}. Prototipo: Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html, idéntico al de la etiqueta v3.0 (commit {COMMIT[:7]}) · aceptación: Pruebas/PruebasAceptacionV3_0'],
        ["Cómo acceder y ejecutar", f'Abrir la aplicación en línea, o descargar el ZIP de la etiqueta (<a href="{GITHUB}/archive/refs/tags/{TAG}.zip">{GITHUB}/archive/refs/tags/{TAG}.zip</a>) o clonar el repositorio; abrir Rehabilita_Agenda_v3.html en Chrome o Edge (sin instalación) y entrar con una cuenta de la sección 4.2. Para repetir las pruebas: Python 3.10+, Google Chrome, <code>pip install playwright</code> y <code>python Pruebas/PruebasAceptacionV3_0/pruebas_aceptacion_v3_0.py</code>'],
        ["Pruebas con resultados y problemas", f"Aceptación AC-01 a AC-11 sobre la v3.0: {AC30['pasos_ok']}/{AC30['pasos']} pasos (secciones 5.1 a 5.3) y sobre la v2.2 (5.4, Anexo D) · pruebas v3.0: {P3}/{N3} y vulnerabilidades (Anexo B)"],
        ["Revisión con el cliente y SRS actualizado", "Minuta de cierre (sección 02) · SRS 1.1 (Anexo A)"],
        ["Registro de cambios", "CR-19 a CR-38 (Anexo C)"],
        ["Presentación final", "Presentacion/Pitch_Rehabilita_Agenda_v3.html en el repositorio: 11 escenas, 5 videos de tareas y el prototipo en vivo (sección 4.4)"]], ["34%", "66%"])
          + table(["Condición", "Resultado"], [["Proceso principal funcional", f"Cumple: casos indispensables aceptados (FUE-12), aceptación sobre la v3.0 {AC30['pasos_ok']}/{AC30['pasos']} y {P3}/{N3} pruebas."], ["Demostración y pruebas en la misma versión", f"Cumple: prototipo v3.0, etiqueta {TAG}."], ["Evidencia de revisión", "Cumple: aceptación funcional parcial registrada en la minuta."], ["Cambios documentados", "Cumple: CR-33 a CR-38 y SRS 1.1."], ["Aceptación en operación", "Diferida al siguiente incremento por DE-01 (requiere servidor: PEN-10, PEN-12 y PEN-13)."]], ["34%", "66%"]), True)
    D.add("7.2 Alcance comprobado e impacto para el cliente", table(["Proceso", "Comprobado con", "Resultado", "Impacto para el cliente"], [
        ["Cuentas, roles e historial por persona", "AC-09, SES-01 a SES-12, demostración tarea 1", '<span class="tag tn">COMPROBADO</span>', "Cada persona entra con su cuenta y queda registrada en cada operación. Sin servidor, la verificación ocurre en el navegador (DE-01, PEN-10)."],
        ["Registro de pacientes", "AC-01, AC-11, MOD-01 a MOD-03, demostración tarea 2", '<span class="tag tn">COMPROBADO</span>', "Sin impacto: funciona como se acordó."],
        ["Agenda y citas sin traslapes", "AC-01, AC-08, PF-13, PF-14, demostración tarea 3", '<span class="tag tn">COMPROBADO</span>', "En un mismo equipo no hay empalmes; entre varios equipos se requiere la base compartida (DE-01, PEN-13)."],
        ["Paquetes, abonos y correcciones", "AC-01, AC-06, AC-11, demostración tarea 4", '<span class="tag tn">COMPROBADO</span>', "Sin impacto; las devoluciones de dinero se llevan fuera del sistema (LIM-01, aceptada por el cliente)."],
        ["Regla de 4 horas y reprogramación", "AC-02 a AC-05, AC-07, demostración tarea 5", '<span class="tag tn">COMPROBADO</span>', "Sin impacto en el prototipo; se repetirá en el sistema integrado (DE-01, PEN-11)."],
        ["Respaldo y recuperación", "AC-10 (doble de prueba)", PARC, "La copia recupera cita, descuento y saldo; el tiempo de recuperación en servidor se medirá en el siguiente incremento (DE-01, PEN-12)."],
        ["Operación en el centro (tres equipos, rendimiento, usabilidad)", "—", DIF, "No se puede operar con pacientes reales hasta construir el servidor (PEN-03, PEN-13 a PEN-15)."]], ["22%", "22%", "14%", "42%"]), True)
    D.add("7.3 Registro final de todos los aspectos (versiones 1 a 3)", "<p>Estado final, en esta entrega, de cada aspecto abierto a lo largo del proyecto. «Completado» indica que se resolvió y tiene evidencia; «Cerrado en v3 · DE-01/DE-02» indica que se cerró para esta versión por decisión ejecutiva y continúa, con responsable y fecha, en el siguiente incremento (sección 6.1). Los anexos conservan el estado con el que se emitieron; este registro es el que vale para la entrega final.</p>"
          + table(["ID", "Aspecto", "Abierto en", "Cómo se cerró", "Estado final"], [
              ["PEN-01", "Prioridad y criterio de aceptación", "v1", "Definidos por el cliente (FUE-10, DC-01, DC-08)", OK],
              ["PEN-02", "Matriz de permisos y plazo de conservación (PC-04, PC-05)", "v1", "Rige la matriz del equipo y no se borran datos mientras decide el cliente", DIF.replace("DE-01", "DE-02")],
              ["PEN-03", "Propuesta técnica: servidor, almacenamiento compartido, cuentas", "v1", "Siguiente incremento, paso 1 (2027-01-29)", DIF],
              ["PEN-04", "SRS completo", "v1", "SRS 0.4 aprobado (v2) y SRS 1.1 vigente (Anexo A)", OK],
              ["PEN-05", "Método y métricas de calidad", "v1", "Scrum con Kanban y cinco métricas (Anexo F)", OK],
              ["PEN-06", "Condiciones comerciales", "v1", "Anticipo y pagos por etapas fuera de alcance (DC-07)", OK],
              ["PEN-07", "Prototipo revisado por el cliente", "v1", "Prototipo v2.2 aceptado (FUE-08) y v3.0 entregado", OK],
              ["PEN-08", "Citas simultáneas del paciente y expediente clínico", "v1", "Traslapes prohibidos (RN-18) y expediente fuera (DC-03, DC-04)", OK],
              ["PEN-09", "Precisiones de la solicitud SC-01", "v2", "PC-10 a PC-13 aprobados (FUE-08)", OK],
              ["PEN-10", "Inicio de sesión con cuenta individual verificado en servidor", "v3", "En el prototipo: cuentas, PIN e historial por persona (AC-09 cumple). En servidor: siguiente incremento", DIF],
              ["PEN-11", "Repetir los casos aceptados en el sistema integrado", "v3", "Siguiente incremento, paso 3 (2027-03-12)", DIF],
              ["PEN-12", "Restauración en servidor en 4 h hábiles o menos", "v3", "En el prototipo: restauración con doble de prueba (AC-10). En servidor: paso 4", DIF],
              ["PEN-13", "Datos compartidos entre los tres equipos", "v3", "Siguiente incremento, paso 2 (2027-02-26)", DIF],
              ["PEN-14", "Prueba de usabilidad con el personal", "v3", "Siguiente incremento, paso 5 (2027-03-26)", DIF],
              ["PEN-15", "Rendimiento con la red del centro", "v3", "Siguiente incremento, paso 4 (2027-03-19)", DIF]], ["8%", "30%", "9%", "39%", "14%"])
          + table(["Aspecto", "Abierto en", "Cómo se cerró", "Estado final"], [
              ["Solicitud de cambio SC-01: regla de 4 horas", "v2", "Implementada y aceptada (FUE-08); AC-02 a AC-05 y AC-07 cumplen sobre la v3.0", OK],
              ["AC-09: una cuenta por persona e historial por persona", "v3 (FUE-12, FUE-13)", "Prototipo v3.0 con usuario y PIN; AC-09 cumple sobre la v3.0 (sección 5.1)", OK],
              ["OBS-01: «La cita ya está completada»", "v3 (FUE-13)", "Implementado (ERR-15, PF-18)", OK],
              ["AC-10: restauración", "v3 (FUE-12)", "Restauración en el prototipo comprobada; la medición en servidor sigue PEN-12", '<span class="tag tn">COMPLETADO EN PROTOTIPO</span>'],
              ["Vulnerabilidades V-03 a V-06", "v3", "Corregidas (COR-07 a COR-10)", OK],
              ["Vulnerabilidades V-01 y V-02 (autenticación y permisos en el navegador)", "v3", "Inherentes al prototipo; se resuelven con el servidor (PEN-10)", DIF],
              ["Cambios CR-01 a CR-38", "v1 a v3", "Aplicados y registrados (Anexo C y antecedentes)", OK],
              ["Declaración de uso de IA con herramienta y compañía", "v2 (evaluación)", "Claude, de Anthropic (sección 7.4)", OK]], ["32%", "14%", "40%", "14%"])
          + table(["Requisito de la entrega final", "Dónde se cumple", "Estado"], [
              ["Demostración de 3 a 5 tareas con datos de entrada, prueba y resultado", "4.4 (cinco tareas con imágenes de la presentación y del resultado)", OK],
              ["Pruebas de aceptación contra los requisitos del documento", "5.1 a 5.3: AC-01 a AC-11 y CA-01 a CA-28; cumplidos, parciales, fallidos y sin probar", OK],
              ["Enlace a GitHub con la versión exacta e instrucciones para ejecutarla", "Portada y 7.1 (etiqueta v3.0-entrega, ZIP y comando de pruebas)", OK],
              ["Instrucciones de uso y pendientes conocidos con requisito afectado e impacto", "4.2 y 2.5", OK],
              ["Un solo PDF con nombre del proyecto, equipo, GitHub y aplicación", "Este documento, portada", OK],
              ["Demostración y pruebas sobre la misma versión", "Prototipo v3.0 en 4.4 y 5.1", OK],
              ["Parte del alcance comprobada e impacto de las limitaciones", "7.2", OK],
              ["Declaración de uso de IA", "7.4", OK]], ["40%", "46%", "14%"]), True)
    D.add("7.4 Declaración de uso de IA", "<p>Para la elaboración de este trabajo se utilizó Claude, de Anthropic, como apoyo en la organización y redacción de la documentación (SRS 1.1, minuta de cierre, informes de pruebas y registro de cambios), el ajuste del prototipo v3.0, el prototipo navegable en Figma (v3), la automatización y el registro de las pruebas, y la publicación de la versión entregada. La presentación final, sus videos de demostración y su guion fueron generados con Claude, bajo la guía y revisión del equipo. Quienes firman este trabajo han revisado y editado el contenido, verificado las fuentes y asumen plena responsabilidad por la versión final.</p><p class='small'>Esta declaración cubre todo el documento, incluidos los anexos A a H, que conservan el texto con el que se emitieron.</p><p>Sánchez Aguilar Luis Angel · López Osorio Haniel · Martínez Cesar Zaid · Álvarez Olivera Irving Damian · Equipo 2 · Grupo 502-B · Ingeniería de software · Universidad Tecnológica de la Mixteca · " + FECHA + ".</p>")

    # ---------------- ANEXOS (portadas; las páginas se insertan después)
    D.sec("A–H", "Anexos", "Documentos de la versión 3 completos (A–D) y antecedentes de la versión 2 (E–H), insertados a continuación.")
    D.add("Contenido de los anexos", table(["Anexo", "Documento", "Archivo"], [[a, t, str(p.relative_to(ROOT)).replace("\\", "/") + (f" · págs. {st[0]}–{st[1]}" if isinstance(st, tuple) else "")] for a, t, p, st in ANNEX], ["10%", "50%", "40%"])
          + "<p class='small'>Cada anexo conserva su portada, su índice y su numeración propios. Los anexos conservan los estados con los que se emitieron; en esta versión, las decisiones ejecutivas DE-01 y DE-02 (sección 2.2) reclasifican esos pendientes como diferidos al siguiente incremento. Los anexos E a H son las secciones del 502-B de la versión 2 que esta versión no repite (entrevistas en Slack, método y métricas, plan de desarrollo y UML, funciones e interfaz del prototipo v2.2), insertadas sin cambios como antecedente; su numeración y sus enlaces internos son los de ese documento. El Anexo D incluye el informe tal como se envió al cliente, sin su SRS 1.0 anexo (sustituido por el SRS 1.1 del Anexo A).</p>", True)
    return D


EXTRA = """
body{font-size:10pt;line-height:1.45}h2{font-size:14pt;break-after:avoid}.brk{break-before:page}.flow{margin-top:6mm}
h2 .up{float:right;font-size:8pt;font-weight:600;color:#0e4c9a;text-decoration:none;border:1px solid #c7d5ea;border-radius:3px;padding:1px 6px;margin-top:4px}
.mk{font-size:1px;color:#fff}.cvs{break-before:page;height:236mm;background:#0b0f17;color:#fff;padding:16mm 14mm;border-left:8mm solid #0e4c9a;display:flex;flex-direction:column}
.cvs .n{font-size:84pt;font-weight:800;color:#2a6dd0;line-height:1}.cvs h1{color:#fff;font-size:28pt;margin:2mm 0 4mm}.cvs p{color:#b9c4d6;font-size:11pt}.cvs .mk{color:#0b0f17}
.toc a{color:#14202b;text-decoration:none;display:flex;justify-content:space-between;gap:6px}.toc .l1{font-weight:700;color:#0e4c9a;margin-top:6px}.toc .l2{padding-left:10px;font-size:9pt;border-bottom:1px dotted #c7d5ea}.toc .pg{font-weight:700;color:#0e4c9a}
figure img{max-height:150mm}table{break-inside:auto}tr{break-inside:avoid}.qa{break-inside:auto}
"""


def render(D, pages=None, annex_pages=None):
    pages = pages or {}; annex_pages = annex_pages or {}
    pg = lambda i: f'<span class="pg">{pages.get(i, "00")}</span>'
    out = B3.cover("Documento guía · Versión 3 · entrega final", "Minuta de cierre con la aceptación funcional del cliente · SRS 1.1 · prototipo v3.0 con cuentas individuales · pruebas por módulo y seguridad · plan · anexos completos.",
                  f'Pruebas de aceptación, instrucciones de uso y pendientes conocidos en un solo PDF.<br><b>GitHub:</b> <a style="color:#9cc3ff" href="{GITHUB}">{GITHUB}</a><br><b>Versión entregada:</b> etiqueta {TAG} (prototipo v3.0)<br><b>Aplicación:</b> <a style="color:#9cc3ff" href="{PAGES_V3}">{PAGES_V3}</a><br><b>Figma:</b> <a style="color:#9cc3ff" href="{FIGMA_PROTO}">prototipo navegable v3.0</a>', f"VERSIÓN 3 · ENTREGA FINAL · {FECHA}")
    out += '<div class="sec" id="toc"><h1>Índice general <span class="mk">⟦toc⟧</span></h1><div class="toc">'
    for s in D.secs:
        out += f'<a class="l1" href="#{s["id"]}"><span>{(s["num"] + " · ") if s["num"] else ""}{s["title"]}</span>{pg(s["id"])}</a>'
        out += "".join(f'<a class="l2" href="#{it["id"]}"><span>{it["title"]}</span>{pg(it["id"])}</a>' for it in s["items"])
    out += "".join(f'<a class="l2"><span>Anexo {a} · {t}</span><span class="pg">{annex_pages.get(a, "00")}</span></a>' for a, t, _, _ in ANNEX)
    out += "</div></div>"
    for s in D.secs:
        out += f'<div class="cvs" id="{s["id"]}"><div class="n">{s["num"] or "·"}</div><h1>{s["title"]} <span class="mk">⟦{s["id"]}⟧</span></h1><p>{s["sub"]}</p></div>'
        for k, it in enumerate(s["items"]):
            cls = "brk" if (k == 0 or it["brk"]) else "flow"
            out += f'<div class="{cls}" id="{it["id"]}"><h2>{it["title"]} <span class="mk">⟦{it["id"]}⟧</span><a class="up" href="#toc">Índice ↑</a></h2>{it["html"]}</div>'
    return page_html("502-B v3", out, EXTRA)


def find_pages(pdf):
    d = pymupdf.open(pdf); res = {}
    for i, p in enumerate(d):
        for m in re.findall(r"⟦(\w+)⟧", p.get_text()):
            res.setdefault(m, i + 1)
    n = len(d); d.close(); return res, n


def annex_ranges():
    out = []
    for a, t, p, stop in ANNEX:
        d = pymupdf.open(p); n = len(d)
        if isinstance(stop, tuple):
            a0, b0 = stop; FIRST[a] = a0 - 1
            sub = [[l, tt, pp - a0 + 1] for l, tt, pp in d.get_toc() if a0 <= pp <= b0 and l <= 2]
            out.append((a, t, p, b0 - a0 + 1, sub)); d.close(); continue
        if stop:
            idx = next((i for i in range(n) if stop in d[i].get_text()), n)
            n = idx
        out.append((a, t, p, n, d.get_toc())); d.close()
    return out


if __name__ == "__main__":
    D = build()
    hl, hr, fl = "REHABILITA AGENDA · 502-B · Equipo 2", "Versión 3 · entrega final · " + FECHA, "Documento guía unificado · minuta de cierre, SRS 1.1, prototipo v3.0 y pruebas"
    ranges = annex_ranges()
    render_pdf([(render(D), OUT, hl, hr, fl, False)])
    pages, n = find_pages(OUT)
    ap, start = {}, n + 1
    for a, t, p, cnt, _ in ranges: ap[a] = start; start += cnt
    render_pdf([(render(D, pages, ap), OUT, hl, hr, fl, False)])
    pages2, n2 = find_pages(OUT)
    if n2 != n:  # el índice cambió de tamaño: una pasada más
        ap, start = {}, n2 + 1
        for a, t, p, cnt, _ in ranges: ap[a] = start; start += cnt
        render_pdf([(render(D, pages2, ap), OUT, hl, hr, fl, False)]); pages2, n2 = find_pages(OUT)
    doc = pymupdf.open(OUT); toc = [[1, "Índice general", pages2["toc"]]]
    for s in D.secs:
        toc.append([1, ((s["num"] + " · ") if s["num"] else "") + s["title"], pages2.get(s["id"], 1)])
        toc += [[2, it["title"], pages2.get(it["id"], 1)] for it in s["items"]]
    for a, t, p, cnt, sub in ranges:
        base = len(doc); src = pymupdf.open(p); f0 = FIRST.get(a, 0); doc.insert_pdf(src, from_page=f0, to_page=f0 + cnt - 1, links=False); src.close()
        toc.append([1, f"Anexo {a} · {t}", base + 1])
        toc += [[min(l + 1, 3), tt, pp + base] for l, tt, pp in sub if 1 <= pp <= cnt]
    doc.set_toc(toc); doc.save(str(OUT) + ".tmp", garbage=3, deflate=True); doc.close()
    Path(str(OUT) + ".tmp").replace(OUT)
    print("propias:", n2, "total:", pymupdf.open(OUT).page_count, "anexos:", ap)
