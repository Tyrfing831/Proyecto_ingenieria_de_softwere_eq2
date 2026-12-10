"""Guía de interfaz del prototipo v3.0 → Prototipo/Funcional/Version3/Guia_de_Interfaz_v3.pdf

Toma sus propias capturas (Herramientas/shots/v3) con el reloj fijo en 2026-11-30 y arma la guía:
cómo abrir, cuentas, inicio de sesión, qué ve cada rol, tareas principales, OBS-01, movimientos y límites.
Uso: python build_guia_v3.py
"""
from playwright.sync_api import sync_playwright
from common import *

PROTO = ROOT / "Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html"
OUT = ROOT / "Prototipo/Funcional/Version3/Guia_de_Interfaz_v3.pdf"
SH = SCR / "shots/v3"; SH.mkdir(parents=True, exist_ok=True)
FIX = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;
const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));
db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';save();render();}"""
CSS = "#toast{transition:none!important}"
ACCOUNTS = [["miguel", "Miguel Herrera", "Administración", "2580"], ["elena", "Elena Ramírez", "Recepción", "1357"],
            ["ana", "Ana López", "Terapeuta", "2468"], ["diego", "Diego Ruiz", "Terapeuta", "3691"], ["sofia", "Sofía Pérez", "Terapeuta", "4826"]]


def shots():
    def login(pg, u, pin):
        pg.fill("#loginUser", u); pg.fill("#loginPin", pin); pg.click("#loginForm button[type=submit]"); pg.wait_for_timeout(200)

    def go(pg, name, file):
        pg.evaluate(f"()=>{{page='{name}';render();scrollTo(0,0)}}"); pg.wait_for_timeout(250); pg.screenshot(path=str(SH / file))

    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1.1); pg.on("dialog", lambda d: d.accept())
        pg.goto(PROTO.as_uri()); pg.add_style_tag(content=CSS); pg.evaluate(FIX, "2026-11-30")
        pg.screenshot(path=str(SH / "01_login.png"))
        login(pg, "elena", "1357"); pg.wait_for_timeout(300); pg.screenshot(path=str(SH / "02_agenda_recepcion.png"))
        go(pg, "patients", "03_pacientes.png"); go(pg, "packages", "04_paquetes.png")
        pg.click("#logoutBtn"); login(pg, "miguel", "2580"); go(pg, "settings", "05_reglas_admin.png"); go(pg, "history", "06_movimientos.png")
        pg.click("#logoutBtn"); login(pg, "diego", "3691"); pg.wait_for_timeout(300); pg.screenshot(path=str(SH / "07_agenda_terapeuta.png"))
        b.close()


def body():
    cap = ROOT / "Pruebas/PruebasPrototipoV3/capturas"
    b = f"""<div class="cover" style="height:236mm"><div><div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca · Ingeniería de software · Grupo 502-B · Equipo 2</div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">Guía de interfaz · prototipo v3.0</div><div class="vpill">Prototipo v3.0</div></div>
<div class="box"><b>CONTENIDO</b><p style="margin:4px 0 0;color:#dfe6f2">Cómo abrir el prototipo, cuentas de demostración, inicio y cierre de sesión, qué ve cada rol, tareas principales, mensaje OBS-01, movimientos con persona y límites. 9 de diciembre de 2026.</p></div></div>"""
    b += '<div class="sec"><h1>1. Cómo abrir el prototipo</h1>' + table(["Paso", "Qué hacer"], [
        ["1", "Abrir <b>Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html</b> en Chrome o Edge. No requiere instalación ni internet."],
        ["2", "Iniciar sesión con un usuario y su PIN (tabla siguiente). Cada persona ve solo lo que corresponde a su rol."],
        ["3", "Para salir, usar «Cerrar sesión» junto al nombre. La sesión también se cierra sola tras 5 minutos sin uso (tableta compartida)."],
        ["4", "Los datos son ficticios y se guardan en el navegador. Solo Administración puede ajustar el reloj de demostración y reiniciar los datos; ambos cambios quedan en Movimientos."]], ["8%", "92%"])
    b += '<h2>Cuentas de demostración</h2>' + table(["Usuario", "Persona", "Rol", "PIN"], ACCOUNTS, ["18%", "34%", "28%", "20%"])
    b += note("PIN solo para la demostración. En el código se guarda un hash, pero la verificación ocurre en el navegador: el sistema real debe verificar en el servidor (PEN-10, V-01).", "warn") + "</div>"
    b += '<div class="sec"><h1>2. Inicio de sesión</h1><div class="cols"><div>' + fig(SH / "01_login.png", "Pantalla de inicio de sesión.") + '</div><div>' + fig(cap / "02_bloqueo.png", "Tras 5 intentos fallidos la cuenta se bloquea 60 s.") + '</div></div>'
    b += table(["Situación", "Mensaje"], [["Usuario o PIN incorrecto", "«Usuario o PIN incorrectos.» (no indica cuál de los dos falló)"], ["Quinto intento fallido", "«Demasiados intentos. La cuenta queda bloqueada 60 s.»"],
        ["Cuenta bloqueada", "«Cuenta bloqueada por intentos fallidos. Intenta de nuevo en N s.»"], ["5 min sin uso", "Se cierra la sesión y queda «Sesión cerrada por inactividad» en Movimientos"]], ["34%", "66%"]) + "</div>"
    b += '<div class="sec"><h1>3. Qué ve cada rol</h1>' + table(["Rol", "Pantallas", "Puede", "No puede"], [
        ["Recepción (Elena)", "Agenda, Pacientes, Paquetes y pagos, Movimientos, Reglas", "Registrar pacientes, reservar, cancelar, reprogramar, registrar llegadas, vender paquetes y abonos", "Confirmar atenciones, revertir descuentos, ajustar reloj o reiniciar"],
        ["Terapeuta (Ana, Diego, Sofía)", "Agenda (solo sus citas) y Reglas", "Confirmar la atención de sus citas", "Ver citas de otros terapeutas, cobrar, cancelar"],
        ["Administración (Miguel)", "Todas", "Todo lo de Recepción, revertir descuentos con motivo, corregir pagos, ajustar reloj y reiniciar", "Confirmar atenciones (es tarea del terapeuta)"]], ["20%", "24%", "32%", "24%"])
    b += fig(SH / "02_agenda_recepcion.png", "Agenda de Recepción (Elena Ramírez).", "92%") + "</div>"
    b += '<div class="sec"><h1>4. Tareas principales</h1>' + table(["#", "Tarea", "Dónde", "Qué observar"], [
        ["1", "Organizar la agenda", "Agenda", "Reservar con vista previa; cancelar o reprogramar muestra la consecuencia (regla de 4 horas) antes de confirmar."],
        ["2", "Agregar pacientes", "Pacientes", "Datos obligatorios y aviso de posibles duplicados."], ["3", "Paquetes y pagos", "Paquetes y pagos", "Abonos limitados al saldo; sesiones usadas por tipo."],
        ["4", "Roles y reglas", "Reglas y equipo", "Reglas aprobadas, simulador y equipo."], ["5", "Movimientos", "Movimientos", "Cada operación con persona, rol, hora y motivo."]], ["5%", "22%", "20%", "53%"])
    b += '<div class="cols"><div>' + fig(SH / "03_pacientes.png", "Pacientes.") + '</div><div>' + fig(SH / "04_paquetes.png", "Paquetes y pagos.") + '</div></div></div>'
    b += '<div class="sec"><h1>5. Terapeuta y mensaje OBS-01</h1><p>El terapeuta solo ve sus citas. Confirma la atención cuando Recepción ya registró la llegada. Si intenta confirmar otra vez una cita completada, el sistema muestra «La cita ya está completada» y no descuenta otra sesión (OBS-01, ERR-15).</p>'
    b += '<div class="cols"><div>' + fig(SH / "07_agenda_terapeuta.png", "Agenda del terapeuta Diego Ruiz.") + '</div><div>' + fig(cap / "04_obs01_confirmar_dos_veces.png", "Segundo intento de confirmar.") + '</div></div></div>'
    b += '<div class="sec"><h1>6. Administración y movimientos</h1>' + fig(SH / "06_movimientos.png", "Movimientos: persona y rol en cada operación, incluidos inicio y cierre de sesión.", "92%") + fig(SH / "05_reglas_admin.png", "Reglas y equipo (Administración).", "80%") + "</div>"
    b += '<div class="sec"><h1>7. Límites del prototipo</h1><ul><li>Los datos viven en un solo navegador: las dos computadoras y la tableta no comparten información (PEN-13, condición para la aceptación en operación).</li><li>La verificación del PIN y de los permisos ocurre en el navegador; el sistema real los verificará en el servidor (PEN-10, V-01, V-02).</li><li>No hay respaldo ni restauración real (PEN-12).</li><li>Datos ficticios; material educativo.</li></ul></div>'
    return b


if __name__ == "__main__":
    shots()
    render_pdf([(page_html("Guía de interfaz v3.0", body()), OUT, "REHABILITA AGENDA · Guía de interfaz", "Prototipo v3.0 · 9 de diciembre de 2026", "Guía de interfaz del prototipo v3.0", False)])
