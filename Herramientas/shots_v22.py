"""Capturas de las funciones agregadas en el prototipo v2.2 (decisiones aprobadas por el cliente)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html").as_uri()
OUT = Path(__file__).resolve().parent / "shots" / "v2"
FIX = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;
const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));
db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';role='admin';save();render();}"""
D = "2026-11-30"
HIDE = "#toast{display:none!important}.sidebar{position:static!important}.modalbody,dialog{max-height:none!important}"

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1440, "height": 1500}, device_scale_factor=1.25)
    pg.goto(URL); pg.add_style_tag(content=HIDE); pg.evaluate(FIX, D)
    # 23 · reprogramación tardía (paciente)
    pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T10:30';render();newAppointment({old:'CIT-004'})}")
    pg.fill("input[name=date]", "2026-12-01"); pg.fill("textarea[name=reason]", "El paciente pidió moverla por un compromiso laboral"); pg.wait_for_timeout(200)
    pg.locator("#modal").screenshot(path=str(OUT / "23_reprogramacion_tardia.png"))
    # 24 · reprogramación solicitada por el centro
    pg.check("input[name=rwho][value=centro]"); pg.wait_for_timeout(150)
    pg.locator("#reschedPreview").screenshot(path=str(OUT / "24_reprogramacion_centro.png"))
    pg.click("#form button[type=submit]"); pg.wait_for_timeout(200)
    # 25 · aviso 10:00 capturado 10:07
    pg.evaluate(FIX, D); pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T10:07';render();cancelAppointment('CIT-004')}")
    pg.fill("#noticeAt", D + "T10:00"); pg.fill("textarea[name=reason]", "Avisó por WhatsApp a las 10:00"); pg.wait_for_timeout(150)
    pg.locator("#modal").screenshot(path=str(OUT / "25_aviso_captura.png"))
    pg.click("#form button[type=submit]"); pg.wait_for_timeout(200)
    # 26 · reversión y movimientos
    pg.evaluate(FIX, D); pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T10:30';render();newAppointment({old:'CIT-004'})}")
    pg.fill("input[name=date]", "2026-12-01"); pg.fill("textarea[name=reason]", "Cambio pedido por el paciente"); pg.click("#form button[type=submit]"); pg.wait_for_timeout(200)
    pg.evaluate("()=>{reverseConsumption('CIT-004')}"); pg.fill("#reason", "Emergencia médica comprobada"); pg.click("#form button[type=submit]"); pg.wait_for_timeout(200)
    pg.evaluate("()=>{page='history';render();scrollTo(0,0)}"); pg.wait_for_timeout(200)
    pg.screenshot(path=str(OUT / "26_movimientos_v22.png"), clip={"x": 230, "y": 0, "width": 1210, "height": 760})
    # 27 · reglas y equipo con decisiones aprobadas
    pg.evaluate("()=>{page='settings';render();scrollTo(0,0)}"); pg.wait_for_timeout(200)
    pg.screenshot(path=str(OUT / "27_reglas_aprobadas.png"), clip={"x": 230, "y": 0, "width": 1210, "height": 900})
    b.close()
print("capturas v2.2 listas")
