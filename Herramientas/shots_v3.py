"""Capturas del prototipo v3.0 para el informe de pruebas y el 502-B v3."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html").as_uri()
OUT = ROOT / "Pruebas/PruebasPrototipoV3/capturas"; OUT.mkdir(parents=True, exist_ok=True)
FIX = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;
const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));
db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';save();render();}"""
D = "2026-11-30"; CSS = "#toast{transition:none!important}.sidebar{position:static!important}"


def login(pg, u, pin):
    pg.fill("#loginUser", u); pg.fill("#loginPin", pin); pg.click("#loginForm button[type=submit]"); pg.wait_for_timeout(150)


with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1.25); pg.on("dialog", lambda d: d.accept())
    pg.goto(URL); pg.add_style_tag(content=CSS); pg.evaluate(FIX, D)
    pg.screenshot(path=str(OUT / "01_inicio_sesion.png"))
    for _ in range(5): login(pg, "elena", "0000")
    pg.locator(".login .card").screenshot(path=str(OUT / "02_bloqueo.png"))
    login(pg, "ana", "2468"); pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / "03_agenda_terapeuta.png"))
    pg.click("#logoutBtn"); login(pg, "miguel", "2580")
    pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T09:00';arrive('CIT-001');close();}")
    pg.click("#logoutBtn"); login(pg, "ana", "2468")
    pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T09:50';finish('CIT-001');}")
    pg.evaluate("()=>{try{finish('CIT-001')}catch(e){toast(e.message)}}"); pg.wait_for_timeout(200)
    box = pg.locator("#toast").bounding_box(); pg.screenshot(path=str(OUT / "04_obs01_confirmar_dos_veces.png"), clip={"x": max(0, box["x"] - 260), "y": max(0, box["y"] - 330), "width": min(1440, box["width"] + 520), "height": box["height"] + 360})
    pg.click("#logoutBtn"); login(pg, "miguel", "2580"); pg.evaluate("()=>{page='history';render();scrollTo(0,0)}"); pg.wait_for_timeout(200)
    pg.screenshot(path=str(OUT / "05_movimientos_con_persona.png"), clip={"x": 230, "y": 0, "width": 1210, "height": 760})
    b.close()
print("capturas en", OUT)
