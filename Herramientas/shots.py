import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent.joinpath(r"shots")
FIXED = "2026-11-30"  # lunes

def fix_clock(ev):
    # fija una fecha estable para todas las capturas
    ev("""(d)=>{const shift=(s)=>s;db=seed();db.clock=d+'T08:30';
      const base=db.appointments[0].date;
      const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;
      const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
      db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));
      db.payments.forEach(p=>p.at=mv(p.at));db.audit.forEach(a=>a.at=mv(a.at));
      viewDate=d;page='agenda';role='admin';save();render();}""", FIXED)

meta = {}

def shoot(pg, ver, name, title, full=False):
    path = OUT / ver / f"{name}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    pg.mouse.move(2, 900)
    pg.evaluate("""()=>{document.getElementById('toast').classList.add('off');
      if(!document.getElementById('shotcss')){const s=document.createElement('style');s.id='shotcss';
      s.textContent='.sidebar{position:relative!important;height:auto!important}';document.head.appendChild(s);}}""")
    pg.wait_for_timeout(250)
    if not full and pg.evaluate("()=>document.getElementById('modal').open"):
        pg.locator("#modal").screenshot(path=str(path))
    else:
        pg.screenshot(path=str(path), full_page=full)
    meta.setdefault(ver, []).append({"file": path.name, "title": title})

def common(pg, ver):
    ev = pg.evaluate
    shoot(pg, ver, "01_agenda_admin", "Agenda diaria · Administración", True)
    ev("()=>newAppointment({hour:10,room:'1'})"); shoot(pg, ver, "02_nueva_cita", "Nueva cita (reserva en tres pasos)")
    ev("()=>{close();appointmentDetail('CIT-001')}"); shoot(pg, ver, "03_detalle_cita", "Detalle de cita · acciones según el rol")
    ev("()=>{close();page='patients';render()}"); shoot(pg, ver, "04_pacientes", "Pacientes", True)
    ev("()=>newPatient()"); shoot(pg, ver, "05_registrar_paciente", "Registrar paciente")
    ev("()=>{close();patientDetail('PAC-004')}"); shoot(pg, ver, "06_ficha_paciente", "Ficha del paciente")
    ev("()=>{close();page='packages';render()}"); shoot(pg, ver, "07_paquetes", "Paquetes y pagos", True)
    ev("()=>purchaseDetail('COM-002')"); shoot(pg, ver, "08_detalle_compra", "Detalle de compra · pagos y consumos")
    ev("()=>{close();paymentForm('COM-002')}"); shoot(pg, ver, "09_registrar_abono", "Registrar abono")
    ev("()=>{close();page='settings';render()}"); shoot(pg, ver, "10_reglas_equipo", "Reglas y equipo", True)
    ev("()=>{close();role='therapist';page='agenda';render()}"); shoot(pg, ver, "11_agenda_terapeuta", "Agenda · vista del terapeuta", True)
    ev("()=>{role='admin';render()}")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for ver, file in [("v1", "Prototipo/Funcional/Version1/Rehabilita_Agenda_v1.html"), ("v2", "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html")]:
        pg = b.new_page(viewport={"width": 1440, "height": 960}, device_scale_factor=1.25)
        pg.on("dialog", lambda d: d.accept())
        pg.goto((ROOT / file).as_uri())
        ev = pg.evaluate
        fix_clock(ev)
        common(pg, ver)
        if ver == "v1":
            ev("()=>{close();cancelAppointment('CIT-004')}")
            shoot(pg, ver, "12_cancelar_v1", "Cancelar cita (v1: sin penalización)")
            ev("()=>close()")
            ev("()=>{page='history';render()}"); shoot(pg, ver, "13_movimientos", "Movimientos", True)
        else:
            ev("()=>{close();cancelAppointment('CIT-004')}")
            shoot(pg, ver, "12_cancelar_a_tiempo", "Cancelar · aviso con 5 h 30 min: a tiempo, conserva la sesión")
            ev("()=>{close();cancelAppointment('CIT-005')}")
            shoot(pg, ver, "13_cancelar_tardia", "Cancelar · aviso con 3 h 30 min: cancelación tardía, −1 sesión")
            ev("()=>{close();cancelAppointment('CIT-002')}")
            pg.check("input[name=who][value=centro]")
            shoot(pg, ver, "14_cancelar_centro", "Cancelar · canceló el centro: sin descuento")
            ev("()=>close()")
            # exactamente 4 h y 3 h 59
            ev("()=>{db.clock=db.clock.slice(0,10)+'T10:00';render();cancelAppointment('CIT-004')}")
            shoot(pg, ver, "15_exactamente_4h", "Cancelar · aviso exactamente 4 h antes (10:00 para 14:00): a tiempo")
            ev("()=>{close();db.clock=db.clock.slice(0,10)+'T10:01';render();cancelAppointment('CIT-004')}")
            shoot(pg, ver, "16_tres_59", "Cancelar · aviso 3 h 59 min antes (10:01): cancelación tardía")
            ev("()=>{close();db.clock=db.clock.slice(0,10)+'T08:30';render()}")
            # ejecutar escenarios reales
            for cid, reason in [("CIT-005", "Avisó por WhatsApp que no podrá asistir"), ("CIT-004", "Cambio de turno en su trabajo")]:
                ev(f"()=>cancelAppointment('{cid}')"); pg.fill("textarea[name=reason]", reason); pg.click("#form button[type=submit]")
            ev("()=>cancelAppointment('CIT-002')"); pg.check("input[name=who][value=centro]"); pg.fill("textarea[name=reason]", "Terapeuta Diego Ruiz con incapacidad"); pg.click("#form button[type=submit]")
            ev("()=>{db.clock=db.clock.slice(0,10)+'T09:50';render();cancelAppointment('CIT-001',false,true)}")
            shoot(pg, ver, "17_inasistencia", "Registrar inasistencia · paquete: −1 sesión")
            pg.fill("#reason", "No se presentó ni avisó"); pg.click("#form button[type=submit]")
            ev("()=>{page='agenda';render()}")
            shoot(pg, ver, "18_agenda_resultados", "Agenda tras los casos: horarios liberados y descuentos visibles", True)
            ev("()=>appointmentDetail('CIT-005')"); shoot(pg, ver, "19_detalle_tardia", "Detalle de una cancelación tardía")
            ev("()=>{close();purchaseDetail('COM-004')}"); shoot(pg, ver, "20_compra_tipos", "Compra: cada descuento indica su tipo")
            ev("()=>{close();page='history';render()}"); shoot(pg, ver, "21_movimientos", "Movimientos con tipo de descuento", True)
            ev("()=>{page='settings';render()}")
            pg.click("button[data-calc-preset='10:00|paciente']")
            el = pg.locator("#calc"); el.scroll_into_view_if_needed()
            pg.screenshot(path=str(OUT / ver / "22_simulador.png"), clip=None)
            el.screenshot(path=str(OUT / ver / "22_simulador.png"))
            meta[ver].append({"file": "22_simulador.png", "title": "Simulador de la regla de 4 horas (Reglas y equipo)"})
        pg.close()
    b.close()
# Pantallas de la v2.2 (las genera shots_v22.py)
for f_, t_ in [("23_reprogramacion_tardia.png", "Reprogramar cita · reprogramación tardía a petición del paciente (v2.2 · PC-11)"), ("24_reprogramacion_centro.png", "Reprogramación solicitada por el centro · sin descuento (v2.2 · PC-11)"), ("25_aviso_captura.png", "Aviso 10:00 capturado 10:07 · conserva la sesión (v2.2 · PC-12)"), ("26_movimientos_v22.png", "Movimientos · reprogramación tardía y reversión con quién, cuándo y por qué (v2.2 · PC-13)"), ("27_reglas_aprobadas.png", "Reglas y equipo · decisiones aprobadas por el cliente (v2.2)")]:
    meta["v2"].append({"file": f_, "title": t_})  # shots_v22
(OUT / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: len(v) for k, v in meta.items()}))
