"""Pruebas de aceptación AC-01 a AC-11 repetidas sobre el prototipo Rehabilita_Agenda_v3.html (v3.0).

Es una copia de Pruebas/PruebasAceptacion/pruebas_aceptacion_v3.py (que probó la v2.2 y se conserva sin cambios),
adaptada para que la demostración y las pruebas de aceptación correspondan a la misma versión. Cambios respecto a
la copia original: cada rol entra con su propia cuenta y PIN (CR-19, ya no hay selector de perfil) y AC-09 prueba
el inicio de sesión individual. Los pasos, datos y resultados esperados del resto de los casos son los mismos.

Uso:  python pruebas_aceptacion_v3_0.py
Requisitos: Python 3.10+, Google Chrome, `pip install playwright`.
Escribe resultados_aceptacion_v3_0.json y capturas/ en esta carpeta. El reloj del prototipo se fija en el
30 de noviembre de 2026, igual que en la corrida sobre la v2.2, para poder comparar.
"""
import json, time, datetime
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PROTO = ROOT / "Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html"
URL = PROTO.as_uri()
OUT = Path(__file__).resolve().parent
SHOTS = OUT / "capturas"; SHOTS.mkdir(exist_ok=True)
FIXED = "2026-11-30"
KEY = "proto:rehabilita-agenda:v3"
ACC = {"admin": ("miguel", "2580"), "reception": ("elena", "1357"), "therapist": ("ana", "2468")}

# Mismo arranque que la batería del prototipo (Herramientas/qa_tests.py): datos de ejemplo con fecha fija.
FIX_JS = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;
const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));
db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';save();render();}"""

SNAP_JS = """(pid)=>{const b=purchase(pid);return {compra:pid,paquete:b.name,adquiridas:b.sessions,utilizadas:used(pid),
comprometidas:committed(pid),libres:free(pid),pagado:paid(pid)/100,saldo:owed(pid)/100,movimientos:db.audit.length}}"""

CASES = []

def now_iso():
    return datetime.datetime.now().isoformat(timespec="seconds")

class Case:
    def __init__(self, cid, title, reqs, rol, goal):
        self.d = {"id": cid, "titulo": title, "requisitos": reqs, "roles": rol, "objetivo": goal, "pasos": [], "ok": True}
        CASES.append(self.d)

    def step(self, accion, rol, regla, esperado, observado, ok, antes=None, despues=None, historial=None, captura=None):
        self.d["pasos"].append({"accion": accion, "rol": rol, "regla": regla, "esperado": esperado, "observado": observado,
                                "ok": bool(ok), "antes": antes, "despues": despues, "historial": historial or [], "captura": captura})
        self.d["ok"] = self.d["ok"] and bool(ok)
        print(("  PASA " if ok else "  FALLA") + f" [{self.d['id']}] {accion} :: {observado}")

def new_page(b):
    ctx = b.new_context(viewport={"width": 1440, "height": 960})
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("dialog", lambda d: d.accept())
    pg.goto(URL); pg.evaluate(FIX_JS, FIXED); set_role(pg, "admin")
    return ctx, pg, errs

def ev(pg, js, *a):
    return pg.evaluate(js, *a)

def try_js(pg, js):
    try:
        return True, pg.evaluate(js)
    except Exception as e:
        return False, str(e).split("\n")[0].replace("Page.evaluate: Error: ", "")

def login_ui(pg, u, pin):
    pg.fill("#loginUser", u); pg.fill("#loginPin", pin); pg.click("#loginForm button[type=submit]"); pg.wait_for_timeout(80)
    return ev(pg, "()=>session?session.user:null")

def set_role(pg, r):
    """v3.0: no hay selector de perfil; se cierra la sesión y se entra con la cuenta del rol."""
    if ev(pg, "()=>session&&session.role") == r: return r
    ev(pg, "()=>{if(typeof close==='function'&&document.getElementById('modal').open)close();if(session)logout()}")
    u, pin = ACC[r]; login_ui(pg, u, pin)
    return ev(pg, "()=>role")

def clock(pg, hhmm, day=FIXED):
    ev(pg, f"()=>{{close();db.clock='{day}T{hhmm}';save();render();}}")

def snap(pg, pid):
    return ev(pg, SNAP_JS, pid)

def new_audit(pg, before_len):
    n = ev(pg, "()=>db.audit.length") - before_len
    rows = ev(pg, f"()=>db.audit.slice(0,{max(n,0)}).map(a=>({{fecha:a.at,responsable:a.by,operacion:a.action,detalle:a.detail}}))")
    return list(reversed(rows))

def shot(pg, name):
    p = SHOTS / f"{name}.png"; pg.screenshot(path=str(p)); return f"capturas/{p.name}"

def submit(pg):
    pg.click("#form button[type=submit]")
    pg.wait_for_timeout(80)
    return pg.inner_text("#formError") if ev(pg, "()=>document.getElementById('modal').open") else ""

def cancel(pg, cid, who="paciente", notice=None, reason="Prueba de aceptación"):
    ev(pg, f"()=>{{close();cancelAppointment('{cid}')}}")
    if who == "centro": pg.check("input[name=who][value=centro]")
    if notice: pg.fill("#noticeAt", notice)
    pg.wait_for_timeout(60)
    prev = pg.inner_text("#cancelPreview")
    pg.fill("textarea[name=reason]", reason)
    return prev, submit(pg)

def kinds(pg, cid):
    return ev(pg, f"()=>db.consumptions.filter(c=>c.appointment==='{cid}'&&c.valid).map(c=>c.kind)")

def status(pg, cid):
    return ev(pg, f"()=>db.appointments.find(a=>a.id==='{cid}').status")

def fmt(s):
    return f"{s['adquiridas']} adquiridas · {s['utilizadas']} utilizadas · {s['comprometidas']} comprometidas · {s['libres']} libres · saldo ${s['saldo']:,.2f}"

def main():
    t_start = now_iso()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        browser_version = b.version

        # ============ AC-01 · Flujo completo con atención ============
        c = Case("AC-01", "Flujo completo: perfil → paciente → paquete y abonos → cita → llegada → atención confirmada",
                 "RF-01, RF-02, RF-15, RF-17, RF-06, RF-09, RF-10, RF-16, RF-21 · RN-13, RN-16 · PER-02, PER-05, PER-07, PER-13/14",
                 "Recepción · Terapeuta", "Seguir un paciente nuevo de principio a fin y ver qué cambia en el paquete, el saldo y el historial.")
        ctx, pg, errs = new_page(b)
        r = set_role(pg, "reception")
        nav = ev(pg, "()=>[...document.querySelectorAll('nav button, .nav button, aside button')].map(x=>x.innerText.trim()).filter(Boolean)")
        c.step("Iniciar sesión con la cuenta de Recepción (elena + PIN)", "Recepción", "RF-01 · PER-01", "La aplicación muestra solo las opciones de recepción; los movimientos se firman como «Elena · Recepción».",
               f"Perfil activo: {r}. Cuenta: {ev(pg, '()=>session.label')}. Entró con usuario «elena» y su PIN.", r == "reception",
               captura=shot(pg, "ac01_1_perfil_recepcion"))
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>newPatient()")
        pg.fill("input[name=name]", "Mariana Prueba Final"); pg.fill("input[name=dob]", "1990-05-10"); pg.fill("input[name=phone]", "9510000999")
        err = submit(pg)
        if err and "coincid" in err.lower(): err = submit(pg)
        pid = ev(pg, "()=>db.patients.find(x=>x.name==='Mariana Prueba Final')?.id")
        c.step("Registrar paciente con nombre, nacimiento y teléfono", "Recepción", "RF-02 · PER-02 · DAT-01",
               "Se crea el paciente con identificador del sistema y queda en el historial.",
               f"Paciente {pid} creado. {('Mensaje: ' + err) if err else 'Sin errores.'}", bool(pid),
               historial=new_audit(pg, a0), captura=shot(pg, "ac01_2_paciente"))
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();newPurchase('{pid}')}}"); pg.select_option("select[name=catalog]", "C5"); submit(pg)
        com = ev(pg, f"()=>db.purchases.find(x=>x.patient==='{pid}')?.id")
        s1 = snap(pg, com)
        c.step("Registrar adquisición de un paquete de 5 sesiones ($1,800)", "Recepción", "RF-15 · RN-10 · PER-13",
               "Paquete con 5 sesiones libres y saldo de $1,800 (la adquisición no registra pago).", fmt(s1),
               s1["libres"] == 5 and s1["saldo"] == 1800, despues=s1, historial=new_audit(pg, a0), captura=shot(pg, "ac01_3_paquete"))
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();paymentForm('{com}')}}"); pg.fill("input[name=amount]", "1000"); submit(pg)
        s2 = snap(pg, com)
        c.step("Registrar abono de $1,000 en efectivo", "Recepción", "RF-17 · RN-16 · PER-14",
               "Saldo de la compra $800; las sesiones no cambian.", fmt(s2), s2["saldo"] == 800 and s2["libres"] == 5,
               antes=s1, despues=s2, historial=new_audit(pg, a0))
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();paymentForm('{com}')}}"); pg.fill("input[name=amount]", "900")
        err = submit(pg)
        valid = ev(pg, "()=>document.querySelector('input[name=amount]')?.validity.valid")
        mx = ev(pg, "()=>document.querySelector('input[name=amount]')?.max")
        blocked_msg = err or (f"el campo rechaza el importe (máximo permitido ${float(mx):,.2f})" if valid is False else "")
        s3 = snap(pg, com)
        c.step("Intentar un abono de $900 que supera el saldo pendiente", "Recepción", "RN-16 · ERR-06 · RN-28 (FUE-10)",
               "Se bloquea el abono; el saldo sigue en $800 y no se agrega movimiento.",
               f"Bloqueado: {blocked_msg}. Saldo ${s3['saldo']:,.2f}. Movimientos nuevos: {len(new_audit(pg, a0))}.",
               bool(blocked_msg) and s3["saldo"] == 800 and not new_audit(pg, a0), antes=s2, despues=s3, captura=shot(pg, "ac01_4_sobrepago"))
        ev(pg, "()=>close()")
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();paymentForm('{com}')}}"); pg.fill("input[name=amount]", "800.01")
        err = submit(pg)
        valid = ev(pg, "()=>document.querySelector('input[name=amount]')?.validity.valid")
        lim_msg = err or ("el campo rechaza el importe" if valid is False else "")
        s3b = snap(pg, com)
        c.step("Intentar un abono de $800.01 (un centavo sobre el saldo)", "Recepción", "RN-28 (límite siguiente)",
               "Se bloquea; saldo $800 sin movimiento nuevo.", f"Bloqueado: {lim_msg}. Saldo ${s3b['saldo']:,.2f}. Movimientos nuevos: {len(new_audit(pg, a0))}.",
               bool(lim_msg) and s3b["saldo"] == 800 and not new_audit(pg, a0), antes=s3, despues=s3b)
        ev(pg, "()=>close()")
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();paymentForm('{com}')}}"); pg.fill("input[name=amount]", "800"); submit(pg)
        s4 = snap(pg, com)
        c.step("Registrar abono de $800 para liquidar", "Recepción", "RF-17 · RN-16", "Saldo $0.", fmt(s4), s4["saldo"] == 0,
               antes=s3, despues=s4, historial=new_audit(pg, a0))
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, f"()=>{{close();newAppointment({{patient:'{pid}',hour:16,room:'1'}})}}")
        pg.fill("input[name=date]", FIXED); pg.select_option("select[name=hour]", "16"); pg.select_option("select[name=therapist]", "T1"); pg.select_option("select[name=room]", "1")
        err = submit(pg)
        cit = ev(pg, f"()=>db.appointments.find(x=>x.patient==='{pid}')?.id")
        s5 = snap(pg, com)
        c.step("Reservar cita hoy 16:00 con Ana López en Espacio 01", "Recepción", "RF-06 · RN-03 · RN-12 · RN-13 · PER-05",
               "Cita reservada; compromete 1 sesión: 1 comprometida, 4 libres.", f"Cita {cit} · {fmt(s5)}{(' · ' + err) if err else ''}",
               bool(cit) and s5["comprometidas"] == 1 and s5["libres"] == 4, antes=s4, despues=s5, historial=new_audit(pg, a0), captura=shot(pg, "ac01_5_cita"))
        clock(pg, "16:05")
        a0 = ev(pg, "()=>db.audit.length")
        ok, msg = try_js(pg, f"()=>arrive('{cit}')")
        c.step("Registrar la llegada a las 16:05", "Recepción", "RF-09 · PER-06 · EST-02", "Estado «llegó»; la sesión sigue comprometida.",
               f"Estado: {status(pg, cit)}{'' if ok else ' · ' + msg}", status(pg, cit) == "llegó", historial=new_audit(pg, a0))
        ev(pg, "()=>close()")
        r = set_role(pg, "therapist")
        clock(pg, "16:50")
        amounts_hidden = "$" not in pg.inner_text("main")
        a0 = ev(pg, "()=>db.audit.length")
        ok, msg = try_js(pg, f"()=>finish('{cit}')")
        pg.wait_for_timeout(80)
        s6 = snap(pg, com)
        c.step("Cerrar sesión, entrar con la cuenta de Ana (Terapeuta) y confirmar la atención a las 16:50", "Terapeuta", "RF-10 · PER-07 · RN-13 · EST-03",
               "Cita «completada»; 1 consumo tipo «atención»: 1 utilizada, 0 comprometidas, 4 libres. El terapeuta no ve importes.",
               f"Estado: {status(pg, cit)} · consumos: {kinds(pg, cit)} · {fmt(s6)} · importes ocultos en su vista: {amounts_hidden}{'' if ok else ' · ' + msg}",
               status(pg, cit) == "completada" and kinds(pg, cit) == ["atención"] and s6["utilizadas"] == 1 and s6["libres"] == 4,
               antes=s5, despues=s6, historial=new_audit(pg, a0), captura=shot(pg, "ac01_6_atencion"))
        ok, msg = try_js(pg, f"()=>finish('{cit}')")
        c.step("Intentar confirmar la misma atención otra vez", "Terapeuta", "RN-21 · CA-05", "Rechazo; sigue un solo consumo.",
               f"{msg} · consumos: {kinds(pg, cit)}", (not ok) and len(kinds(pg, cit)) == 1)
        ok, msg = try_js(pg, "()=>finish('CIT-002')")
        c.step("Intentar confirmar una cita de otro terapeuta (CIT-002, Diego Ruiz)", "Terapeuta", "PER-07",
               "Rechazo: el terapeuta solo confirma sus propias atenciones.", msg, not ok)
        E2E_STATE = {"pid": pid, "com": com}
        ctx.close()

        # ============ AC-02 · Flujo completo con cancelación tardía ============
        c = Case("AC-02", "Flujo completo con cancelación: paciente nuevo → paquete → cita → cancelación con menos de 4 h",
                 "RF-02, RF-15, RF-06, RF-08, RF-25, RF-26, RF-27 · RN-20, RN-21, RN-23, RN-24", "Recepción",
                 "Comprobar la rama de cancelación del flujo completo y su efecto en paquete, saldo e historial.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception")
        ev(pg, "()=>newPatient()"); pg.fill("input[name=name]", "Tomás Prueba Cancelación"); pg.fill("input[name=dob]", "1987-03-02"); pg.fill("input[name=phone]", "9510000888"); submit(pg)
        pid2 = ev(pg, "()=>db.patients.find(x=>x.name==='Tomás Prueba Cancelación')?.id")
        ev(pg, f"()=>{{close();newPurchase('{pid2}')}}"); pg.select_option("select[name=catalog]", "C10"); submit(pg)
        com2 = ev(pg, f"()=>db.purchases.find(x=>x.patient==='{pid2}')?.id")
        ev(pg, f"()=>{{close();paymentForm('{com2}')}}"); pg.fill("input[name=amount]", "1500"); submit(pg)
        s0 = snap(pg, com2)
        c.step("Registrar paciente, paquete de 10 ($3,400) y abono de $1,500", "Recepción", "RF-02 · RF-15 · RF-17",
               "Paquete con 10 sesiones libres; saldo $1,900.", f"{pid2} · {com2} · {fmt(s0)}", s0["libres"] == 10 and s0["saldo"] == 1900, despues=s0)
        def book2():
            ev(pg, f"()=>{{close();newAppointment({{patient:'{pid2}',hour:15,room:'2'}})}}")
            pg.fill("input[name=date]", "2026-12-01"); pg.select_option("select[name=hour]", "15"); pg.select_option("select[name=therapist]", "T3"); pg.select_option("select[name=room]", "2")
        book2(); err = submit(pg)
        n_cit = ev(pg, f"()=>db.appointments.filter(x=>x.patient==='{pid2}').length")
        c.step("Recepción intenta reservar una cita con saldo pendiente sin autorización", "Recepción", "RF-18 · RN-15 · ERR-07",
               "Rechazo: Administración debe autorizar la atención con adeudo; no se crea la cita.", f"Mensaje: «{err}» · citas creadas: {n_cit}",
               bool(err) and n_cit == 0)
        ev(pg, "()=>close()"); set_role(pg, "admin")
        a0 = ev(pg, "()=>db.audit.length")
        book2(); pg.fill("textarea[name=debtReason]", "Liquida el resto en la siguiente visita"); err = submit(pg)
        cit2 = ev(pg, f"()=>db.appointments.find(x=>x.patient==='{pid2}')?.id")
        s1 = snap(pg, com2)
        c.step("Administración autoriza el adeudo y reserva la cita del 1 de diciembre a las 15:00 (Sofía Pérez, Espacio 02)", "Administración",
               "RF-18 · RF-06 · PER-16", "Cita reservada con autorización registrada: 1 comprometida, 9 libres; saldo $1,900.",
               f"{cit2} · {fmt(s1)}{(' · ' + err) if err else ''}", bool(cit2) and s1["libres"] == 9 and s1["comprometidas"] == 1 and s1["saldo"] == 1900,
               antes=s0, despues=s1, historial=new_audit(pg, a0))
        set_role(pg, "reception")
        clock(pg, "12:00", "2026-12-01")
        a0 = ev(pg, "()=>db.audit.length")
        prev, err = cancel(pg, cit2, notice="2026-12-01T12:00", reason="El paciente avisó por WhatsApp que no puede asistir")
        s2 = snap(pg, com2)
        free_slot, msg = try_js(pg, f"()=>validateBooking({{patient:'PAC-001',date:'2026-12-01',hour:15,therapist:'T3',room:'2'}})")
        c.step("Cancelar a petición del paciente; avisó a las 12:00 (3 h antes)", "Recepción", "RN-20 · RN-21 · RN-23 · RN-24 · RF-27",
               "Vista previa «Cancelación tardía · 3 h 00 min»; −1 sesión tipo «cancelación tardía»; 1 utilizada, 0 comprometidas, 9 libres; saldo sin cambio; horario libre.",
               f"Vista previa: «{prev.splitlines()[0]}» · estado: {status(pg, cit2)} · descuentos: {kinds(pg, cit2)} · {fmt(s2)} · horario libre para otro paciente: {free_slot}",
               "tardía" in prev.lower() and kinds(pg, cit2) == ["cancelación tardía"] and s2["utilizadas"] == 1 and s2["libres"] == 9 and s2["saldo"] == 1900 and free_slot,
               antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac02_cancelacion_tardia"))
        ctx.close()

        # ============ AC-03 · Exactamente 4 horas ============
        c = Case("AC-03", "Cancelación exactamente cuatro horas antes conserva la sesión (caso indispensable)",
                 "RN-20 · RF-08 · RF-25 · RF-27 · CA-16 · CP-16 · VER-01", "Recepción", "Comprobar el límite incluido de 240 minutos.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "10:00")
        s1 = snap(pg, "COM-004"); a0 = ev(pg, "()=>db.audit.length")
        prev, err = cancel(pg, "CIT-004", reason="El paciente avisó por teléfono a las 10:00")
        s2 = snap(pg, "COM-004")
        free_slot, _ = try_js(pg, "()=>validateBooking({patient:'PAC-001',date:'2026-11-30',hour:14,therapist:'T1',room:'2'})")
        c.step("Cita de Daniel Ortega a las 14:00 (paquete de 5, COM-004); aviso y registro a las 10:00", "Recepción", "RN-20 (≥ 240 min conserva)",
               "«A tiempo · 4 h 00 min»; estado «cancelada»; sin descuento; utilizadas sin cambio; comprometidas −1; libres +1; horario libre.",
               f"Vista previa: «{prev.splitlines()[0]}» · estado: {status(pg, 'CIT-004')} · descuentos: {kinds(pg, 'CIT-004')} · antes: {fmt(s1)} → después: {fmt(s2)} · horario libre: {free_slot}",
               "4 h 00 min" in prev and status(pg, "CIT-004") == "cancelada" and not kinds(pg, "CIT-004") and s2["utilizadas"] == s1["utilizadas"] and s2["libres"] == s1["libres"] + 1 and free_slot,
               antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac03_exactamente_4h"))
        ctx.close()

        # ============ AC-04 · Menos de 4 horas descuenta una sola sesión ============
        c = Case("AC-04", "Cancelación con menos de cuatro horas descuenta una sola sesión (caso indispensable)",
                 "RN-20 · RN-21 · RF-26 · ERR-12 · CA-17 · CA-20 · CP-17 · CP-20", "Recepción · Administración",
                 "Comprobar el minuto siguiente al límite y que no se puede aplicar un segundo descuento.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "10:01")
        s1 = snap(pg, "COM-004"); a0 = ev(pg, "()=>db.audit.length")
        prev, err = cancel(pg, "CIT-004", reason="El paciente avisó a las 10:01")
        s2 = snap(pg, "COM-004")
        c.step("Misma cita de las 14:00; aviso y registro a las 10:01 (3 h 59 min)", "Recepción", "RN-20 (≤ 239 min descuenta)",
               "«Cancelación tardía · 3 h 59 min»; −1 sesión tipo «cancelación tardía»; utilizadas +1; comprometidas −1; libres sin cambio; saldo sin cambio.",
               f"Vista previa: «{prev.splitlines()[0]}» · estado: {status(pg, 'CIT-004')} · descuentos: {kinds(pg, 'CIT-004')} · antes: {fmt(s1)} → después: {fmt(s2)}",
               "3 h 59 min" in prev and kinds(pg, "CIT-004") == ["cancelación tardía"] and s2["utilizadas"] == s1["utilizadas"] + 1 and s2["libres"] == s1["libres"] and s2["saldo"] == s1["saldo"],
               antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac04_tres_59"))
        ok, msg = try_js(pg, "()=>applyPenalty(db.appointments.find(a=>a.id==='CIT-004'),'inasistencia')")
        c.step("Intentar un segundo descuento (inasistencia) sobre la misma cita", "Sistema", "RN-21 · ERR-12",
               "Rechazo «Esta cita ya generó un descuento»; sigue un solo descuento.", f"{msg} · descuentos: {kinds(pg, 'CIT-004')}",
               (not ok) and len(kinds(pg, "CIT-004")) == 1)
        ctx.close()

        # ============ AC-05 · Reprogramación tardía ============
        c = Case("AC-05", "Reprogramación tardía a petición del paciente y a petición del centro (caso indispensable)",
                 "RN-26 · RF-07 · RF-27 · PC-11 · CA-24 · CP-23 · VER-02", "Recepción", "La cita original cuenta como cancelación tardía solo si el cambio lo pide el paciente.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "10:30")
        s1 = snap(pg, "COM-004"); a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>{close();newAppointment({old:'CIT-004'})}")
        pg.fill("input[name=date]", "2026-12-01"); pg.select_option("select[name=hour]", "10"); pg.wait_for_timeout(80)
        prev = pg.inner_text("#reschedPreview"); pg.fill("textarea[name=reason]", "El paciente pide moverla por trabajo"); err = submit(pg)
        newc = ev(pg, "()=>db.appointments.filter(a=>a.patient==='PAC-004'&&a.status==='reservada'&&a.date==='2026-12-01').map(a=>a.id)")
        s2 = snap(pg, "COM-004")
        c.step("Paciente pide mover la cita de las 14:00 al 1 de diciembre 10:00; aviso a las 10:30 (3 h 30 min)", "Recepción", "RN-26 · RF-27",
               "Vista previa de reprogramación tardía; la original queda como cancelación tardía (−1) y la nueva queda reservada con otra sesión libre.",
               f"Vista previa: «{prev.splitlines()[0]}» · original: {status(pg, 'CIT-004')} con {kinds(pg, 'CIT-004')} · nueva: {newc} · antes: {fmt(s1)} → después: {fmt(s2)}{(' · ' + err) if err else ''}",
               kinds(pg, "CIT-004") == ["cancelación tardía"] and len(newc) == 1 and s2["utilizadas"] == s1["utilizadas"] + 1,
               antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac05_reprogramacion_tardia"))
        ev(pg, FIX_JS, FIXED); set_role(pg, "reception"); clock(pg, "10:30")
        s1 = snap(pg, "COM-004"); a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>{close();newAppointment({old:'CIT-004'})}")
        pg.fill("input[name=date]", "2026-12-01"); pg.select_option("select[name=hour]", "10"); pg.check("input[name=rwho][value=centro]"); pg.wait_for_timeout(80)
        prev = pg.inner_text("#reschedPreview"); pg.fill("textarea[name=reason]", "La terapeuta tiene una capacitación"); err = submit(pg)
        s2 = snap(pg, "COM-004")
        c.step("Mismo cambio, pero lo solicita el centro", "Recepción", "RN-26 · RN-22", "Sin descuento; la reserva se traslada a la nueva cita.",
               f"Vista previa: «{prev.splitlines()[0]}» · original: {status(pg, 'CIT-004')} · descuentos: {kinds(pg, 'CIT-004')} · antes: {fmt(s1)} → después: {fmt(s2)}{(' · ' + err) if err else ''}",
               not kinds(pg, "CIT-004") and s2["utilizadas"] == s1["utilizadas"] and s2["libres"] == s1["libres"],
               antes=s1, despues=s2, historial=new_audit(pg, a0))
        ctx.close()

        # ============ AC-06 · Reversión autorizada por Administración ============
        c = Case("AC-06", "Reversión de un descuento autorizada por Administración, con motivo e historial (caso indispensable)",
                 "RN-25 · RF-20 · PER-21 · PC-13 · CA-22 · CP-22 · CP-25 · VER-03", "Recepción · Administración",
                 "Solo Administración revierte; el movimiento original se conserva y se registra quién, cuándo y por qué.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "10:01")
        cancel(pg, "CIT-004", reason="Aviso tardío del paciente")
        s1 = snap(pg, "COM-004")
        ok, msg = try_js(pg, "()=>reverseConsumption('CIT-004')")
        c.step("Recepción intenta revertir el descuento por cancelación tardía", "Recepción", "PER-21 · ERR-02",
               "Rechazo por permisos; el descuento sigue vigente.", f"{msg} · descuentos: {kinds(pg, 'CIT-004')}", (not ok) and kinds(pg, "CIT-004") == ["cancelación tardía"])
        ev(pg, "()=>close()"); set_role(pg, "admin"); clock(pg, "11:15")
        a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>reverseConsumption('CIT-004')"); pg.fill("#reason", "Hospitalización comprobada con constancia"); submit(pg)
        s2 = snap(pg, "COM-004")
        rec = ev(pg, "()=>db.consumptions.filter(c=>c.appointment==='CIT-004').map(c=>({tipo:c.kind,valido:c.valid,revertidoPor:c.reversedBy,revertidoEn:c.reversedAt,motivo:c.reason}))")
        hist = new_audit(pg, a0)
        c.step("Administración (Miguel) revierte el descuento con motivo a las 11:15", "Administración", "RN-25 · RF-20",
               "Sesión restituida (utilizadas −1, libres +1); el consumo original se conserva como revertido; el historial registra quién, cuándo y por qué.",
               f"Antes: {fmt(s1)} → después: {fmt(s2)} · registro del consumo: {rec} · estado de la cita: {status(pg, 'CIT-004')}",
               s2["utilizadas"] == s1["utilizadas"] - 1 and s2["libres"] == s1["libres"] + 1 and len(rec) == 1 and rec[0]["valido"] is False and rec[0]["revertidoPor"] and rec[0]["motivo"] and hist,
               antes=s1, despues=s2, historial=hist, captura=shot(pg, "ac06_reversion"))
        ctx.close()

        # ============ AC-07 · Inasistencia y cancelación del centro ============
        c = Case("AC-07", "Inasistencia en paquete y cancelación del centro", "RN-07 · RN-22 · RF-11 · RF-12 · CA-18 · CA-19", "Recepción · Administración",
                 "Completar las reglas de la entrega: la inasistencia descuenta en paquetes; la cancelación del centro conserva la sesión.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "09:50")
        s1 = snap(pg, "COM-001"); a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>cancelAppointment('CIT-001',false,true)"); pg.fill("#reason", "No se presentó ni avisó"); submit(pg)
        s2 = snap(pg, "COM-001")
        c.step("Lucía Mendoza no llega a su cita de las 9:00 (paquete de 5); se registra a las 9:50", "Recepción", "RN-07 · RF-11",
               "Estado «inasistencia»; −1 sesión tipo «inasistencia».", f"estado: {status(pg, 'CIT-001')} · descuentos: {kinds(pg, 'CIT-001')} · antes: {fmt(s1)} → después: {fmt(s2)}",
               kinds(pg, "CIT-001") == ["inasistencia"] and s2["utilizadas"] == s1["utilizadas"] + 1, antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac07_inasistencia"))
        clock(pg, "10:00"); set_role(pg, "admin")
        s1 = snap(pg, "COM-004"); a0 = ev(pg, "()=>db.audit.length")
        prev, err = cancel(pg, "CIT-005", who="centro", reason="Terapeuta enferma")
        s2 = snap(pg, "COM-004")
        cont = ev(pg, "()=>db.appointments.find(a=>a.id==='CIT-005').contacted")
        c.step("El centro cancela la cita de las 12:00 de Daniel Ortega (terapeuta enferma)", "Administración", "RN-22 · RF-12",
               "Sin descuento; motivo guardado; contacto con el paciente pendiente.", f"Vista previa: «{prev.splitlines()[0]}» · descuentos: {kinds(pg, 'CIT-005')} · contactado: {cont} · antes: {fmt(s1)} → después: {fmt(s2)}",
               not kinds(pg, "CIT-005") and s2["utilizadas"] == s1["utilizadas"] and cont is False, antes=s1, despues=s2, historial=new_audit(pg, a0), captura=shot(pg, "ac07_cancelacion_centro"))
        ctx.close()

        # ============ AC-08 · Citas traslapadas del mismo paciente ============
        c = Case("AC-08", "El mismo paciente no puede tener citas traslapadas, aunque sean con otro terapeuta y otro espacio",
                 "RN-18 · RF-06 · ERR-03 · CA-26 · CP-27 (FUE-10)", "Recepción", "Regla confirmada por el cliente en la entrega final.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception")
        n0 = ev(pg, "()=>db.appointments.length")
        ev(pg, "()=>{close();newAppointment({patient:'PAC-004',hour:12,room:'1'})}")
        pg.fill("input[name=date]", FIXED); pg.select_option("select[name=hour]", "12"); pg.select_option("select[name=therapist]", "T3"); pg.select_option("select[name=room]", "1")
        err = submit(pg)
        n1 = ev(pg, "()=>db.appointments.length")
        c.step("Daniel Ortega ya tiene cita a las 12:00 con Diego Ruiz en Espacio 02; se intenta otra a las 12:00 con Sofía Pérez en Espacio 01", "Recepción",
               "RN-18", "Rechazo; no se crea la cita.", f"Mensaje: «{err}» · citas antes {n0}, después {n1}", bool(err) and n0 == n1, captura=shot(pg, "ac08_traslape"))
        ctx.close()

        # ============ AC-11 · Reglas complementarias ============
        c = Case("AC-11", "Reglas complementarias: duplicados, compra más antigua y corrección de un pago",
                 "RF-03 · RN-12 · RF-20 · CA-07 · CA-08 · CA-11 · CP-07 · CP-08 · CP-11", "Recepción · Administración",
                 "Completar con evidencia ejecutada los criterios de la versión 1 que no cubren los casos anteriores.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception")
        n0 = ev(pg, "()=>db.patients.length"); a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>newPatient()"); pg.fill("input[name=name]", "Lucia Mendoza"); pg.fill("input[name=dob]", "1994-04-18"); pg.fill("input[name=phone]", "9510000777")
        err1 = submit(pg)
        warn = pg.inner_text("#duplicateNote") if ev(pg, "()=>document.getElementById('modal').open") else ""
        n1 = ev(pg, "()=>db.patients.length")
        submit(pg)
        n2 = ev(pg, "()=>db.patients.length")
        c.step("Registrar «Lucia Mendoza» con la misma fecha de nacimiento que PAC-001 y otro teléfono", "Recepción", "RF-03 · RN-19 · ERR-09",
               "Primero advierte con el identificador y teléfono del paciente parecido sin guardar; al confirmar, crea un registro separado (sin fusionar).",
               f"Advertencia: «{warn.strip()[:140]}» · pacientes {n0} → {n1} tras el aviso → {n2} tras confirmar",
               bool(warn) and n1 == n0 and n2 == n0 + 1, historial=new_audit(pg, a0), captura=shot(pg, "ac11_duplicado"))
        ev(pg, "()=>{close();newPurchase('PAC-001')}"); pg.select_option("select[name=catalog]", "C5"); submit(pg)
        newer = ev(pg, "()=>db.purchases.filter(x=>x.patient==='PAC-001').sort((a,b)=>b.at.localeCompare(a.at))[0].id")
        ev(pg, f"()=>{{close();paymentForm('{newer}')}}"); pg.fill("input[name=amount]", "1800"); submit(pg)
        ev(pg, "()=>{close();newAppointment({patient:'PAC-001',hour:15,room:'1'})}")
        pg.fill("input[name=date]", "2026-12-01"); pg.select_option("select[name=hour]", "15"); pg.select_option("select[name=therapist]", "T2"); pg.select_option("select[name=room]", "1"); err = submit(pg)
        used_buy = ev(pg, "()=>db.appointments.filter(a=>a.patient==='PAC-001'&&a.date==='2026-12-01').map(a=>a.purchase)")
        c.step("Lucía Mendoza tiene COM-001 (22 nov, con sesiones libres) y un paquete nuevo pagado; se reserva otra cita", "Recepción", "RN-12 · CA-08",
               "La cita usa la compra más antigua con sesión libre (COM-001).", f"Compra usada: {used_buy} · compra nueva: {newer}{(' · ' + err) if err else ''}",
               used_buy == ["COM-001"])
        set_role(pg, "admin"); a0 = ev(pg, "()=>db.audit.length")
        ev(pg, "()=>{close();paymentForm('COM-002','AB-002')}"); pg.fill("input[name=amount]", "1500"); pg.fill("textarea[name=reason]", "Se capturó $1,700 por error; el recibo es de $1,500"); err = submit(pg)
        pays = ev(pg, "()=>db.payments.filter(p=>p.purchase==='COM-002').map(p=>({id:p.id,importe:p.amount/100,valido:p.valid,corrige:p.corrects||''}))")
        hist = new_audit(pg, a0)
        c.step("Administración corrige el abono AB-002 de $1,700 a $1,500 con motivo", "Administración", "RF-20 · RN-17 · CA-11",
               "El pago anterior se conserva como no válido; el nuevo lo corrige; el historial muestra anterior, nuevo y motivo; saldo $1,900.",
               f"Pagos: {pays} · saldo ${ev(pg, '()=>owed(\"COM-002\")')/100:,.2f} · historial: {hist[-1]['detalle'] if hist else 'sin movimiento'}",
               any(p["id"] == "AB-002" and p["valido"] is False for p in pays) and any(p["corrige"] == "AB-002" and p["valido"] for p in pays) and hist and "Anterior" in hist[-1]["detalle"] and ev(pg, "()=>owed('COM-002')") == 190000,
               historial=hist)
        ctx.close()

        # ============ AC-09 · Cuentas individuales, perfiles y permisos ============
        c = Case("AC-09", "Cuentas individuales con PIN y opciones por perfil (Recepción, Terapeuta y Administración)",
                 "RF-01 · PER-01 a PER-21 · CAL-03 · CR-19 · FUE-10", "Los tres perfiles",
                 "Cada persona entra con su propia cuenta; cada perfil ve solo sus opciones y sus operaciones se firman con su nombre.")
        ctx, pg, errs = new_page(b)
        ev(pg, "()=>logout()")
        bad = login_ui(pg, "elena", "0000"); msg_bad = pg.inner_text("#loginError").strip()
        good = login_ui(pg, "elena", "1357"); who = ev(pg, "()=>session.label")
        last = ev(pg, "()=>({operacion:db.audit[0].action,responsable:db.audit[0].by})")
        c.step("Entrar con un PIN incorrecto y luego con el correcto (elena)", "Recepción", "RF-01 · PER-01 · CAL-03 · FUE-10 (cada persona usa su propia cuenta)",
               "El PIN incorrecto se rechaza sin abrir sesión; con el correcto entra Elena y el historial registra el inicio de sesión a su nombre.",
               f"PIN incorrecto → sesión: {bad} · mensaje: «{msg_bad}» · PIN correcto → {good} ({who}) · historial: {last}",
               bad is None and bool(msg_bad) and good == "elena" and "Elena" in (last["responsable"] or "") and last["operacion"] == "Inicio de sesión",
               captura=shot(pg, "ac09_inicio_sesion"))
        views = {}
        for rr in ["reception", "therapist", "admin"]:
            set_role(pg, rr)
            views[rr] = ev(pg, "()=>[...document.querySelectorAll('#nav button, #nav a')].map(x=>(x.getAttribute('aria-label')||x.title||x.innerText).replace(/[^A-Za-zÁÉÍÓÚáéíóúñÑ ]/g,'').trim()).filter(Boolean)")
            if rr == "therapist":
                ok_th, msg_th = try_js(pg, "()=>newPurchase('PAC-001')"); ev(pg, "()=>{if(document.getElementById('modal').open)close()}")
                shot(pg, "ac09_perfiles")
        c.step("Entrar con la cuenta de cada perfil y revisar su menú", "Todos", "RF-01 · PER-04 · PER-13",
               "Recepción y Administración ven agenda, pacientes y paquetes; Terapeuta solo su agenda; Terapeuta no puede registrar compras.",
               f"Recepción: {views['reception']} · Terapeuta: {views['therapist']} · Administración: {views['admin']} · Terapeuta registra compra → {msg_th if not ok_th else 'permitido'}",
               (not ok_th) and len(views["therapist"]) < len(views["admin"]), captura="capturas/ac09_perfiles.png")
        c.d["nota"] = ("Las cuentas y sus PIN (con resumen SHA-256 y bloqueo tras intentos fallidos) viven en el navegador. "
                       "La autenticación en un servidor real sigue pendiente (PEN-10).")
        ctx.close()

        # ============ AC-10 · RF-24 con doble de prueba ============
        c = Case("AC-10", "Prueba de RF-24: respaldo y restauración (doble de prueba en el navegador)",
                 "RF-24 · CAL-05 · CA-23 · CP-26 · VER-04", "Administración (procedimiento del equipo)",
                 "Comprobar que, tras perder los datos, se recuperan la cita, el descuento y el saldo confirmados. El servidor real aún no existe.")
        ctx, pg, errs = new_page(b)
        set_role(pg, "reception"); clock(pg, "10:01")
        cancel(pg, "CIT-004", reason="Aviso tardío del paciente")
        ev(pg, "()=>{close();paymentForm('COM-002')}"); pg.fill("input[name=amount]", "700"); submit(pg)
        ref = ev(pg, "()=>({cita:db.appointments.find(a=>a.id==='CIT-004').status,descuento:db.consumptions.filter(c=>c.appointment==='CIT-004'&&c.valid).map(c=>c.kind),saldoCOM002:owed('COM-002')/100,saldoCOM004:owed('COM-004')/100,libresCOM004:free('COM-004'),movimientos:db.audit.length})")
        backup = ev(pg, f"()=>localStorage.getItem('{KEY}')")
        bk = OUT / "respaldo_prueba_rf24_v3_0.json"; bk.write_text(backup, encoding="utf-8")
        c.step("Confirmar operaciones (cancelación tardía de CIT-004 y abono de $700 a COM-002) y copiar el respaldo fuera del navegador", "Recepción · equipo",
               "RF-24 (RPO: ninguna operación confirmada se pierde)", "Copia guardada con las operaciones confirmadas.",
               f"Respaldo de {len(backup):,} bytes en Pruebas/PruebasAceptacionV3_0/{bk.name} · referencia: {ref}", bool(backup) and ref["descuento"] == ["cancelación tardía"], despues=ref)
        ctx.close()
        t0 = time.perf_counter()
        ctx = b.new_context(viewport={"width": 1440, "height": 960}); pg = ctx.new_page(); pg.on("dialog", lambda d: d.accept())
        pg.goto(URL)
        lost = ev(pg, "()=>({cita:db.appointments.find(a=>a.id==='CIT-004')?.status,descuentos:db.consumptions.length})")
        c.step("Simular la falla: equipo nuevo sin datos (almacenamiento vacío)", "—", "Escenario de falla", "La aplicación arranca sin las operaciones confirmadas.",
               f"Estado tras la falla: {lost}", lost["descuentos"] == 0)
        pg.evaluate(f"(v)=>localStorage.setItem('{KEY}',v)", bk.read_text(encoding="utf-8")); pg.reload()
        got = ev(pg, "()=>({cita:db.appointments.find(a=>a.id==='CIT-004').status,descuento:db.consumptions.filter(c=>c.appointment==='CIT-004'&&c.valid).map(c=>c.kind),saldoCOM002:owed('COM-002')/100,saldoCOM004:owed('COM-004')/100,libresCOM004:free('COM-004'),movimientos:db.audit.length})")
        secs = time.perf_counter() - t0
        c.step("Restaurar desde la copia y comparar", "Equipo", "RF-24 · CA-23",
               "Cita, descuento y saldo iguales a los previos a la falla.",
               f"Recuperado: {got} · idéntico a la referencia: {got == ref} · tiempo de la restauración en el doble de prueba: {secs:.1f} s",
               got == ref, antes=ref, despues=got, captura=shot(pg, "ac10_restauracion"))
        c.d["parcial"] = True
        c.d["nota"] = ("Doble de prueba: verifica que una copia completa de los datos confirmados permite recuperar cita, descuento y saldo. "
                       "No verifica el RTO de 4 horas hábiles ni el registro continuo en un servidor real; CP-26 sigue pendiente en el sistema integrado.")
        ctx.close()
        b.close()

    CASES.sort(key=lambda x: int(x["id"].split("-")[1]))
    summary = {"version_probada": "Prototipo Rehabilita_Agenda_v3.html (v3.0)", "archivo": str(PROTO.relative_to(ROOT)).replace("\\", "/"),
               "reloj_fijo": FIXED, "ejecutado": t_start, "navegador": f"Google Chrome {browser_version}",
               "num_casos": len(CASES), "pasos": sum(len(x["pasos"]) for x in CASES),
               "pasos_ok": sum(1 for x in CASES for s in x["pasos"] if s["ok"]), "casos": CASES}
    (OUT / "resultados_aceptacion_v3_0.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{summary['pasos_ok']} de {summary['pasos']} pasos cumplen lo esperado en {len(CASES)} casos.")

if __name__ == "__main__":
    main()
