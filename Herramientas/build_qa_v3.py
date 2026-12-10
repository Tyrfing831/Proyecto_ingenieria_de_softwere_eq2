"""Genera Pruebas/PruebasPrototipoV3/Pruebas_Prototipo_v3.pdf a partir de resultados/resultados_v3.json.

Uso: python ../Pruebas/PruebasPrototipoV3/pruebas_v3.py  y después  python build_qa_v3.py
"""
import json
from common import *

DIR = ROOT / "Pruebas/PruebasPrototipoV3"
D = json.loads((DIR / "resultados/resultados_v3.json").read_text(encoding="utf-8"))
R1 = json.loads((DIR / "resultados/ronda1_v3.json").read_text(encoding="utf-8"))
R, FIND = D["resultados"], D["hallazgos"]
CAP = DIR / "capturas"
OUTPDF = DIR / "Pruebas_Prototipo_v3.pdf"
FECHA = "9 de diciembre de 2026"
N, P = len(R), sum(r["ok"] for r in R)
OK = '<span class="tag tn">PASA</span>'; KO = '<span class="tag" style="background:#a33636">FALLA</span>'
FIXED = '<span class="tag tn">CORREGIDO</span>'; OPEN = '<span class="tag tm">ABIERTO</span>'; INFO = '<span class="tag tp">INFORMATIVO</span>'

AGENDA = {"PF-02", "PF-03", "PF-04", "PF-05", "PF-06", "PF-07", "PF-08", "PF-11", "PF-12", "PF-13", "PF-14", "PF-15", "PF-20", "PF-28", "PF-29", "PF-30", "PF-31", "PF-32"}
def module(r):
    i = r["id"]
    if i.startswith("SES"): return "Sesión y cuentas"
    if i.startswith("SEG"): return "Seguridad"
    if i.startswith("MOD"): return r["tipo"]
    if i in AGENDA: return "Agenda y regla de 4 horas"
    if i == "PF-18": return "Atención"
    if i in ("PF-09", "PF-10", "PF-33"): return "Movimientos y reversiones"
    if i in ("PF-16", "PF-17", "PF-19"): return "Paquetes y pagos"
    if i in ("PF-24", "PF-25", "PF-26"): return "Estrés y desempeño"
    if i.startswith("PF"): return "Almacenamiento y robustez"
    return "Interfaz"
ORDER = ["Sesión y cuentas", "Agenda y regla de 4 horas", "Atención", "Pacientes", "Paquetes y pagos", "Movimientos y reversiones", "Reglas y equipo", "Almacenamiento y robustez", "Estrés y desempeño", "Interfaz", "Seguridad"]
BYMOD = {m: [r for r in R if module(r) == m] for m in ORDER}
assert sum(len(v) for v in BYMOD.values()) == N

REVIEW = [
    ("Sesión y cuentas (nuevo)", "Inicio con usuario y PIN, mensajes de error, bloqueo por intentos, cierre por inactividad, sesión al recargar, visibilidad por terapeuta, registro en Movimientos.", "Bloqueo que se reiniciaba al recargar (V-04) y aviso de almacenamiento ausente en la pantalla de inicio (V-06): corregidos. Autenticación solo en el navegador (V-01, V-02): abierto, requiere servidor.", "SES-01 a SES-12"),
    ("Agenda y regla de 4 horas", "Reservas, empalmes, ventana de 30 días, cancelación a tiempo/tardía/centro, límite exacto, inasistencia, reprogramación tardía, hora del aviso y de captura, doble clic.", "Sin defectos. El reloj de demostración permitía a recepción evadir la regla (V-03): ahora solo Administración y queda registrado.", "PF-02 a PF-15, PF-20, PF-28 a PF-32"),
    ("Atención", "Confirmación del terapeuta y segundo intento.", "OBS-01 resuelto: el segundo intento muestra «La cita ya está completada» y no genera otro consumo.", "PF-18"),
    ("Pacientes", "Alta válida, duplicados sin acentos, validación de fecha y teléfono, carga maliciosa en el nombre.", "Sin defectos.", "MOD-01 a MOD-03, SEG-01"),
    ("Paquetes y pagos", "Compra, abono válido, abono mayor al saldo, cero, negativo y 1e9, cambio de precio.", "Sin defectos.", "PF-16, PF-17, PF-19, MOD-04, MOD-05, SEG-07"),
    ("Movimientos y reversiones", "Permisos de reversión, conservación del movimiento original, persona y rol en cada operación.", "Sin defectos; ahora cada movimiento identifica a la persona (AC-09).", "PF-09, PF-10, PF-33, SES-11"),
    ("Reglas y equipo", "Bloqueos y citas afectadas, permisos de precio y bloqueo, simulador.", "Reiniciar la demostración estaba abierto a cualquier rol (V-05): ahora solo Administración.", "MOD-06, MOD-07, PI-09, SEG-05"),
    ("Almacenamiento y robustez", "Persistencia, datos dañados, almacenamiento bloqueado, datos manipulados, intento de escalamiento y contaminación de objetos.", "Datos alterados se rechazan sin sobrescribirlos. Datos sin cifrar en el navegador (V-07): informativo.", "PF-01, PF-21 a PF-23, PF-27, SEG-02 a SEG-04"),
    ("Estrés y desempeño", "300 operaciones aleatorias con invariantes; tiempos de operación y dibujo.", "Sin violaciones de invariantes; tiempos referenciales muy por debajo de las metas.", "PF-24 a PF-26"),
    ("Interfaz", "Navegación por rol, 15 vistas, importes ocultos al terapeuta, etiquetas, Escape, vista previa, simulador, 4 tamaños de pantalla, contraste AA.", "Sin defectos.", "PI-01 a PI-15"),
]

VULNS = [
    ("V-01", "Alta (inherente)", "La verificación del PIN ocurre en el navegador y los hashes están en el código. Un PIN de 4 dígitos se recupera sin conexión probando las 10,000 combinaciones.", f"Medido: se recuperó el PIN en {FIND.get('offline_crack_ms', '—')} ms.", "Verificar credenciales en el servidor con hash lento (bcrypt/Argon2) y límite de intentos en el servidor; considerar PIN de 6 dígitos o contraseña (PEN-10, PEN-03).", OPEN),
    ("V-02", "Alta (inherente)", "Los permisos se comprueban en el navegador: con las herramientas del desarrollador se pueden modificar variables o datos.", "Sin servidor no es evitable; el prototipo usa datos ficticios.", "Comprobar cada permiso en el servidor (regla por defecto: denegar).", OPEN),
    ("V-03", "Media", "Cualquier rol podía ajustar el reloj de demostración y registrar una cancelación tardía como si fuera a tiempo.", "Detectado en la revisión de código antes de la batería.", "Reloj solo para Administración; cada ajuste queda en Movimientos (COR-08). Verificado en SEG-05.", FIXED),
    ("V-04", "Media", "El bloqueo por intentos fallidos se reiniciaba al recargar la página.", "Detectado en la revisión de código.", "El contador se guarda en el navegador (COR-07). Verificado en SES-06. Residual: borrar los datos del navegador lo reinicia (cubierto por V-01).", FIXED),
    ("V-05", "Baja", "«Reiniciar demostración» estaba disponible para cualquier rol y borraba los datos.", "Detectado en la revisión por módulo.", "Solo Administración, con registro (COR-09). Verificado en SEG-05.", FIXED),
    ("V-06", "Baja", "El aviso de datos dañados no se mostraba en la pantalla de inicio de sesión.", "Detectado por la batería (ronda 1: PF-22 y SEG-03).", "Se muestra antes de iniciar sesión (COR-10). Verificado en PF-22 y SEG-03.", FIXED),
    ("V-07", "Informativa", "Los datos se guardan sin cifrar en el almacenamiento del navegador.", "Datos ficticios.", "En el sistema real: base de datos en servidor, cifrado en tránsito y en reposo (RF-24, PEN-03).", INFO),
]

CORS = [
    ("COR-06", "Desarrollo", "La función SHA-256 devolvía un valor fijo; ningún usuario podía entrar.", "Prueba de humo", "Se reemplazó por una implementación estándar y se comparó con Python en 5 cadenas.", "Prueba de humo, SES-02"),
    ("COR-07", "v3.0", "El bloqueo por intentos se perdía al recargar (V-04).", "Revisión de código", "Contador persistente en el navegador.", "SES-06"),
    ("COR-08", "v3.0", "El reloj de demostración permitía evadir la regla de 4 horas (V-03).", "Revisión de código", "Solo Administración y registro del cambio.", "SEG-05"),
    ("COR-09", "v3.0", "Reiniciar la demostración disponible para cualquier rol (V-05).", "Revisión por módulo", "Solo Administración y registro.", "SEG-05"),
    ("COR-10", "v3.0", "Aviso de almacenamiento ausente en el inicio de sesión (V-06).", "Ronda 1 (PF-22, SEG-03)", "storageNotice() también en la pantalla de inicio.", "PF-22, SEG-03"),
]


def rows(m):
    return [[f"<b>{r['id']}</b>", e(r["nombre"]), e(r["esperado"]), e(r["obtenido"]), OK if r["ok"] else KO, e(r.get("ref", ""))] for r in BYMOD[m]]


def body():
    b = f"""<div class="cover"><div><div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca · Ingeniería de software<br><b style="color:#4d8de6">GRUPO 502-B · EQUIPO 2</b></div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">Pruebas del prototipo v3.0</div><div class="vpill">MÓDULO POR MÓDULO · SEGURIDAD · CORRECCIONES · DIAGNÓSTICO</div>
<p style="color:#b9c4d6;margin-top:5mm">Rehabilita_Agenda_v3.html con cuentas individuales (usuario y PIN) y el ajuste OBS-01. {FECHA}.</p></div>
<div class="box"><b>RESULTADO</b><p style="margin:3px 0 6px;color:#dfe6f2;font-size:13pt">{P} de {N} pruebas aprobadas · 7 hallazgos de seguridad (5 corregidos o informativos, 2 inherentes al prototipo)</p></div></div>"""
    b += '<div class="sec"><h1>1. Resumen y método</h1>' + kv([
        ["Objeto de prueba", "Prototipo <b>Rehabilita_Agenda_v3.html</b> (v3.0), Prototipo/Funcional/Version3. Se genera a partir de la v2.2 aceptada por el cliente, que se conserva sin cambios."],
        ["Qué cambió en la v3.0", "Inicio de sesión con usuario y PIN de 4 dígitos para cinco personas (AC-09); cierre de sesión tras 5 minutos sin uso; cada terapeuta ve solo su agenda; el historial registra persona y rol; OBS-01; reloj de demostración y reinicio solo para Administración."],
        ["Pruebas", f"<b>{N}</b> casos automatizados: {len(BYMOD['Sesión y cuentas'])} de sesión y cuentas, {sum(1 for r in R if r['id'].startswith('MOD'))} de módulos, {len(BYMOD['Seguridad'])} de seguridad y {sum(1 for r in R if r['id'][:2] in ('PF', 'PI'))} de regresión de la v2.2 adaptados a las cuentas."],
        ["Ronda 1", f"{R1['pasan']} de {R1['total']}: fallaron {', '.join(f['id'] for f in R1['fallas'])}. Causa: {e(R1['causa'])}"],
        ["Ronda final", f"<b>{P} de {N} pasan</b> después de la corrección COR-10."],
        ["Diagnóstico", "<b>Apto para demostración</b> con cuentas individuales. No apto para operar con pacientes reales: la autenticación y los permisos se verifican en el navegador (V-01, V-02) y los datos no se comparten entre equipos (PEN-13)."],
        ["Entorno", "Windows 11, Google Chrome automatizado con Playwright para Python; reloj de la aplicación fijado el 30 nov 2026; reloj del navegador simulado para la inactividad (SES-08)."],
        ["Fecha y responsables", f"{FECHA} · Equipo 2, grupo 502-B."]])
    b += "<h3>Cuentas de demostración (datos ficticios)</h3>" + table(["Usuario", "Persona", "Rol", "PIN de demostración"], [["miguel", "Miguel Herrera", "Administración", "2580"], ["elena", "Elena Ramírez", "Recepción", "1357"], ["ana", "Ana López", "Terapeuta", "2468"], ["diego", "Diego Ruiz", "Terapeuta", "3691"], ["sofia", "Sofía Pérez", "Terapeuta", "4826"]], ["18%", "30%", "26%", "26%"])
    b += note("Los PIN se publican solo para la demostración. En el código se guardan como hash SHA-256 (SEG-08); en el sistema real cada persona definirá su propia credencial.", "warn")
    b += "<h3>Resultados por módulo</h3>" + table(["Módulo", "Casos", "Pasan"], [[m, str(len(BYMOD[m])), f"{sum(r['ok'] for r in BYMOD[m])}/{len(BYMOD[m])}"] for m in ORDER] + [["<b>Total</b>", f"<b>{N}</b>", f"<b>{P}/{N}</b>"]], ["60%", "20%", "20%"]) + "</div>"
    b += '<div class="sec"><h1>2. Pruebas por módulo</h1>'
    W = ["7%", "18%", "21%", "36%", "7%", "11%"]; H = ["ID", "Prueba", "Resultado esperado", "Resultado obtenido", "Final", "Requisito"]
    for k, m in enumerate(ORDER, 1):
        b += f"<h2>2.{k} {m}</h2>" + table(H, rows(m), W)
        if m == "Sesión y cuentas":
            b += '<div class="cols"><div>' + fig(CAP / "01_inicio_sesion.png", "Pantalla de inicio de sesión.") + '</div><div>' + fig(CAP / "02_bloqueo.png", "Bloqueo tras cinco intentos fallidos (SES-05).") + '</div></div>'
            b += fig(CAP / "05_movimientos_con_persona.png", "Movimientos: cada operación con la persona y su rol (SES-11).", "86%")
        if m == "Atención":
            b += fig(CAP / "04_obs01_confirmar_dos_veces.png", "OBS-01: segundo intento de confirmar la atención.", "62%")
    b += "</div>"
    b += '<div class="sec"><h1>3. Revisión módulo por módulo</h1>' + table(["Módulo", "Qué se revisó", "Hallazgos y estado", "Pruebas"], [[f"<b>{a}</b>", b_, c, d] for a, b_, c, d in REVIEW], ["16%", "34%", "34%", "16%"]) + "</div>"
    b += '<div class="sec"><h1>4. Vulnerabilidades</h1><p>Se intentó explotar el prototipo con inyección de HTML y JavaScript (en formularios y directamente en el almacenamiento), datos manipulados, intentos de escalar privilegios, contaminación de objetos, entradas extremas, fuerza bruta en línea y sin conexión, y operaciones fuera del rol.</p>'
    b += table(["ID", "Severidad", "Hallazgo", "Evidencia", "Mitigación", "Estado"], [[f"<b>{v[0]}</b>", v[1], v[2], v[3], v[4], v[5]] for v in VULNS], ["6%", "11%", "27%", "17%", "29%", "10%"])
    b += note("<b>Controles que resistieron:</b> no se ejecutó código inyectado (SEG-01, SEG-02); los datos alterados se rechazan (SEG-03); no se puede iniciar sesión ni obtener un rol desde el almacenamiento (SEG-04); cada rol queda limitado a sus operaciones (SEG-05, SEG-06, MOD-07); las entradas extremas se rechazan (SEG-07); los PIN no aparecen en claro (SEG-08); el bloqueo frena la fuerza bruta en línea (SES-05, SES-06).", "ok") + "</div>"
    b += '<div class="sec"><h1>5. Historial de correcciones y rondas</h1>' + table(["ID", "Versión", "Defecto", "Cómo se detectó", "Corrección", "Verificación"], [list(c) for c in CORS], ["7%", "9%", "26%", "14%", "28%", "16%"])
    b += table(["Ronda", "Pasan", "Observación"], [["Ronda 1", f"{R1['pasan']} / {R1['total']}", "PF-22 y SEG-03: aviso de almacenamiento ausente en el inicio de sesión."], ["Ronda final", f"{P} / {N}", "Tras COR-10; sin regresiones en los casos de la v2.2."]], ["16%", "14%", "70%"])
    b += "<h3>Cambios de la v3.0 respecto a la v2.2</h3>" + table(["Cambio", "Origen", "Prueba"], [
        ["Inicio de sesión con usuario y PIN; cinco cuentas individuales", "AC-09 (FUE-12), decisión del equipo del 9 dic", "SES-01 a SES-07"],
        ["Cierre de sesión tras 5 minutos sin uso", "AC-09: tableta compartida", "SES-08"],
        ["Cada terapeuta ve y confirma solo sus citas", "PER-04, PER-07", "SES-03, SES-12"],
        ["El historial identifica persona y rol; inicio y cierre de sesión registrados", "AC-09 (FUE-13)", "SES-09, SES-11"],
        ["Mensaje «La cita ya está completada»", "OBS-01 (FUE-13)", "PF-18"],
        ["Reloj de demostración y reinicio solo para Administración", "Revisión de seguridad", "SEG-05"]], ["50%", "28%", "22%"]) + "</div>"
    b += '<div class="sec"><h1>6. Diagnóstico y recomendaciones</h1>' + kv([
        ["Veredicto", f"<b>Apto para demostrar</b> el proceso completo con cuentas individuales: {P}/{N} pruebas aprobadas y 0 errores de JavaScript."],
        ["Lo que resuelve", "AC-09 en el prototipo: cada persona entra con su cuenta, también en la tableta, y el historial dice quién hizo cada operación. OBS-01 resuelto."],
        ["Lo que no resuelve", "Autenticación y permisos en servidor (V-01, V-02, PEN-10), datos compartidos entre las dos computadoras y la tableta (PEN-13) y restauración de RF-24 en servidor (PEN-12)."]])
    b += table(["Prioridad", "Recomendación", "Relación"], [
        ["Alta", "Construir el servidor: verificación de credenciales con hash lento, permisos por solicitud y límite de intentos en el servidor.", "V-01, V-02, PEN-10, PEN-03"],
        ["Alta", "Base de datos compartida para las dos computadoras y la tableta; repetir SES y AGENDA con tres usuarios simultáneos.", "PEN-13, RES-04"],
        ["Alta", "Prueba de restauración en el servidor con medición del tiempo (≤ 4 h hábiles).", "PEN-12, RF-24"],
        ["Media", "Repetir esta batería en cada sprint como regresión.", "Métrica 1"],
        ["Media", "Prueba de usabilidad del inicio de sesión en la tableta con el personal.", "PEN-14"]], ["12%", "64%", "24%"])
    b += '<p class="small" style="margin-top:8mm">Para la elaboración de este trabajo se utilizó Claude, de Anthropic, como apoyo en la automatización de las pruebas y la organización de este documento. Quienes firman este trabajo han revisado y editado el contenido, verificado las fuentes y asumen plena responsabilidad por la versión final.</p></div>'
    return b


if __name__ == "__main__":
    render_pdf([(page_html("Pruebas prototipo v3.0", body(), "td{word-break:break-word}table{break-inside:auto}h2{break-after:avoid}"), OUTPDF, "REHABILITA AGENDA · 502-B · Equipo 2", "Pruebas del prototipo v3.0 · " + FECHA, "Pruebas módulo por módulo, seguridad y diagnóstico", False)])
    import fitz
    print("páginas:", fitz.open(OUTPDF).page_count)
