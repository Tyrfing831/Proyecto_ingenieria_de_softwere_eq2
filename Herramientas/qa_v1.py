"""Batería de pruebas adaptada al prototipo v1 (sin regla de 4 horas)."""
import json, time, random, statistics as st
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / "Prototipo/Funcional/Version1/Rehabilita_Agenda_v1.html").as_uri()
OUT = Path(__file__).resolve().parent.joinpath(r"qa_v1"); OUT.mkdir(exist_ok=True)
KEY = "proto:rehabilita-agenda:v1"; FIXED = "2026-11-30"; R = []
FIX_JS = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';role='admin';save();render();}"""
def rec(i, k, n, e, o, ok, ref=""):
    R.append({"id": i, "tipo": k, "nombre": n, "esperado": e, "obtenido": o, "ok": bool(ok), "ref": ref}); print(("PASA " if ok else "FALLA") + f" {i} {n} :: {o}")
def fresh(b, vp=(1440, 960)):
    ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}); pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("dialog", lambda d: d.accept())
    t0 = time.perf_counter(); pg.goto(URL); load = (time.perf_counter() - t0) * 1000; pg.evaluate(FIX_JS, FIXED); return ctx, pg, errs, load
def tj(pg, js):
    try: return True, pg.evaluate(js)
    except Exception as e: return False, str(e).split("\n")[0].replace("Page.evaluate: Error: ", "")
cons = lambda pg, c: pg.evaluate(f"()=>db.consumptions.filter(x=>x.appointment==='{c}'&&x.valid).length")
st_ = lambda pg, c: pg.evaluate(f"()=>db.appointments.find(a=>a.id==='{c}').status")
def reason_submit(pg, txt="Prueba automatizada"):
    pg.fill("#reason", txt); pg.click("#form button[type=submit]")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx, pg, errs, load = fresh(b)
    rec("PF-01", "Fiabilidad", "Carga inicial y estado válido", "Sin errores; validState verdadero", f"{load:.0f} ms; validState={pg.evaluate('()=>validState(db)')}; errores={len(errs)}", pg.evaluate("()=>validState(db)") and not errs, "RF-22")
    pg.evaluate("()=>cancelAppointment('CIT-004')"); reason_submit(pg)
    rec("PF-02", "Fiabilidad", "Cancelación del paciente antes del inicio (5 h 30 min)", "«cancelada»; reserva liberada; sin consumo (RA-06 v1)", f"estado={st_(pg,'CIT-004')} · consumos={cons(pg,'CIT-004')}", st_(pg, "CIT-004") == "cancelada" and cons(pg, "CIT-004") == 0, "RA-06")
    ok, m = tj(pg, "()=>{db.clock=db.clock.slice(0,10)+'T13:30';render();cancelAppointment('CIT-003')}")
    rec("PF-03", "Fiabilidad", "Cancelación tras el inicio (11:00, reloj 13:30)", "Rechazo: solo antes del inicio", f"«{m}» · estado={st_(pg,'CIT-003')}", (not ok) and st_(pg, "CIT-003") == "reservada", "RA-06")
    pg.evaluate(FIX_JS, FIXED); pg.evaluate("()=>{db.clock=db.clock.slice(0,10)+'T09:50';render();cancelAppointment('CIT-001',false,true)}"); reason_submit(pg, "No se presentó")
    rec("PF-04", "Fiabilidad", "Inasistencia en paquete", "«inasistencia» sin consumo (P09 v1)", f"estado={st_(pg,'CIT-001')} · consumos={cons(pg,'CIT-001')}", st_(pg, "CIT-001") == "inasistencia" and cons(pg, "CIT-001") == 0, "RA-07")
    pg.evaluate(FIX_JS, FIXED); pg.evaluate("()=>{role='reception';render()}")
    ok, m = tj(pg, "()=>cancelAppointment('CIT-002',true)")
    rec("PF-05", "Fiabilidad", "Recepción registra cancelación del centro", "Rechazo: en v1 solo administración", m if not ok else "permitido", not ok, "PER-09 v1")
    pg.evaluate("()=>{role='admin';render();cancelAppointment('CIT-002',true)}"); reason_submit(pg, "Terapeuta enfermo")
    a = pg.evaluate("()=>db.appointments.find(a=>a.id==='CIT-002')")
    rec("PF-06", "Fiabilidad", "Administración cancela por el centro", "Sin consumo; contacto pendiente", f"estado={a['status']} · centro={a.get('centerCanceled')} · consumos={cons(pg,'CIT-002')}", a.get("centerCanceled") and cons(pg, "CIT-002") == 0, "RA-08")
    pg.evaluate(FIX_JS, FIXED)
    ok, m = tj(pg, "()=>validateBooking({patient:'PAC-003',date:db.clock.slice(0,10),hour:9,therapist:'T3',room:'1'})")
    rec("PF-07", "Fiabilidad", "Tercera reserva en bloque lleno", "Rechazo", m, not ok, "RN-03")
    ok, m = tj(pg, "()=>validateBooking({patient:'PAC-003',date:db.clock.slice(0,10),hour:15,therapist:'T3',room:'1'})")
    rec("PF-08", "Fiabilidad", "Reserva sin sesiones libres", "Rechazo ERR-04", m, not ok and "sesiones libres" in m, "RN-14")
    ok, m = tj(pg, "()=>validateBooking({patient:'PAC-001',date:dayAdd(db.clock.slice(0,10),42),hour:9,therapist:'T1',room:'1'})")
    rec("PF-09", "Fiabilidad", "Reserva a 42 días", "Rechazo por ventana de 30 días", m, not ok and "30" in m, "RN-04")
    pg.evaluate("()=>paymentForm('COM-002')"); pg.fill("input[name=amount]", "1800"); pg.click("#form button[type=submit]")
    v = pg.evaluate("()=>document.querySelector('input[name=amount]').validity.valid")
    rec("PF-10", "Fiabilidad", "Abono mayor al saldo", "Rechazo; saldo sin cambio", f"campo válido={v} · saldo={pg.evaluate('()=>owed(\"COM-002\")')/100}", (not v) and pg.evaluate("()=>owed('COM-002')") == 170000, "RN-16")
    pg.fill("input[name=amount]", "700"); pg.click("#form button[type=submit]")
    rec("PF-11", "Fiabilidad", "Abono válido solo en su compra", "COM-002 $1,000; COM-001 $0", f"COM-002={pg.evaluate('()=>owed(\"COM-002\")')/100} · COM-001={pg.evaluate('()=>owed(\"COM-001\")')/100}", pg.evaluate("()=>owed('COM-002')") == 100000, "CA-09")
    pg.evaluate("()=>{close();db.clock=db.clock.slice(0,10)+'T09:00';arrive('CIT-001');db.clock=db.clock.slice(0,10)+'T09:50';role='therapist';render();close();finish('CIT-001')}")
    ok, m = tj(pg, "()=>finish('CIT-001')")
    rec("PF-12", "Fiabilidad", "Confirmar dos veces la misma atención", "Un solo consumo", f"consumos={cons(pg,'CIT-001')}", cons(pg, "CIT-001") == 1 and not ok, "RF-10")
    pg.evaluate("()=>{role='admin';render();priceForm('C5')}"); pg.fill("#catalogPrice", "2000"); pg.fill("textarea[name=reason]", "Ajuste de prueba"); pg.click("#form button[type=submit]")
    rec("PF-13", "Fiabilidad", "Cambio de precio de catálogo", "Compras existentes sin cambio", f"COM-001={pg.evaluate('()=>purchase(\"COM-001\").price')/100}", pg.evaluate("()=>purchase('COM-001').price") == 180000, "RN-17")
    pg.evaluate(FIX_JS, FIXED); pg.evaluate("()=>cancelAppointment('CIT-004')"); pg.fill("#reason", "Doble clic")
    pg.evaluate("()=>{const b=document.querySelector('#form button[type=submit]');b.click();b.click();}")
    n = pg.evaluate("()=>db.audit.filter(a=>a.detail.includes('CIT-004')).length")
    rec("PF-14", "Fiabilidad", "Doble clic al confirmar cancelación", "Una sola operación", f"movimientos={n}", n == 1, "INT-07")
    pg.reload()
    rec("PF-15", "Fiabilidad", "Persistencia tras recargar", "Cancelación conservada", f"estado={st_(pg,'CIT-004')}", st_(pg, "CIT-004") == "cancelada", "P20")
    ctx.close()
    ctx = b.new_context(); pg = ctx.new_page(); e3 = []; pg.on("pageerror", lambda e: e3.append(str(e))); pg.goto(URL)
    pg.evaluate(f"()=>localStorage.setItem('{KEY}','{{dañado')"); pg.reload()
    w = pg.inner_text("#storage-warning"); raw = pg.evaluate(f"()=>localStorage.getItem('{KEY}')")
    rec("PF-16", "Fiabilidad", "Datos guardados dañados", "Aviso; datos intactos", f"aviso={'sí' if w else 'no'} · intactos={raw=='{dañado'}", bool(w) and raw == "{dañado" and not e3, "RF-23"); ctx.close()
    ctx = b.new_context(); ctx.add_init_script("Storage.prototype.setItem=function(){throw new Error('x')}"); pg = ctx.new_page(); pg.on("dialog", lambda d: d.accept()); e4 = []; pg.on("pageerror", lambda e: e4.append(str(e))); pg.goto(URL)
    pg.evaluate("()=>cancelAppointment('CIT-004')"); pg.fill("#reason", "Sin almacenamiento"); pg.click("#form button[type=submit]")
    w = pg.inner_text("#storage-warning")
    rec("PF-17", "Fiabilidad", "Navegador que no permite guardar", "Opera en memoria y avisa", f"aviso=«{w[:50]}…» · errores={len(e4)}", "no permite guardar" in w and not e4, "RF-23"); ctx.close()
    ctx, pg, errs, _ = fresh(b); random.seed(7); times = []; rej = 0
    script = """(op)=>{const t=performance.now();let r='ok';try{const day=dayAdd(db.clock.slice(0,10),op.d);
      if(op.k==='adquirir'){const c=db.catalog[op.c];db.purchases.push({id:uid('COM'),patient:db.patients[op.p].id,name:c.name,sessions:c.sessions,price:c.price,at:db.clock});}
      if(op.k==='reservar'){const a={id:uid('CIT'),patient:db.patients[op.p].id,date:day,hour:HOURS[op.h],therapist:db.therapists[op.t].id,room:String(op.r),status:'reservada',reason:'',contacted:false,debtReason:'x',authorizedBy:'t'};const b=validateBooking(a);a.purchase=b.id;db.appointments.push(a);}
      if(op.k==='cancelar'){const act=db.appointments.filter(a=>active(a)&&startTime(a)>db.clock);if(act.length){act[op.i%act.length].status='cancelada';}}
      if(op.k==='abonar'){const pr=db.purchases[op.i%db.purchases.length];const o=owed(pr.id);if(o>0)db.payments.push({id:uid('AB'),purchase:pr.id,amount:Math.min(o,op.m),method:'Efectivo',reference:'',at:db.clock,by:'t',valid:true});}
    }catch(e){r='rechazo'}save();render();return [r,performance.now()-t];}"""
    for k in range(300):
        kind = random.choices(["reservar", "cancelar", "abonar", "adquirir"], [45, 25, 20, 10])[0]
        op = {"k": kind, "p": random.randrange(4), "c": random.randrange(3), "h": random.randrange(8), "t": random.randrange(3), "r": random.randint(1, 2), "d": random.randrange(0, 6), "i": random.randrange(1000), "m": random.choice([10000, 40000, 90000])}
        r, ms = pg.evaluate(script, op); times.append(ms); rej += r == "rechazo"
    inv = pg.evaluate("""()=>{const bad=[];for(const p of db.purchases){if(used(p.id)+committed(p.id)>p.sessions)bad.push(1);if(paid(p.id)>p.price)bad.push(2);}const seen={};for(const a of db.appointments){if(!(active(a)||a.status==='completada'))continue;for(const k of [a.date+a.hour+'R'+a.room,a.date+a.hour+'T'+a.therapist]){if(seen[k])bad.push(3);seen[k]=1}}return {bad:bad.length,valid:validState(db),citas:db.appointments.length}}""")
    rec("PF-18", "Fiabilidad", "Estrés: 300 operaciones aleatorias", "Sin empalmes, sesiones ni pagos excedidos; estado válido", f"citas={inv['citas']} · rechazos correctos={rej} · violaciones={inv['bad']} · validState={inv['valid']} · errores={len(errs)}", inv["bad"] == 0 and inv["valid"] and not errs, "CAL-01")
    p95 = sorted(times)[int(len(times) * .95)]
    rec("PF-19", "Fiabilidad", "Tiempo por operación", "P95 ≤ 300 ms en navegador", f"promedio={st.mean(times):.1f} ms · P95={p95:.1f} ms", p95 <= 300, "REN-02 (ref.)")
    ctx.close()
    # interfaz
    ctx, pg, errs, _ = fresh(b)
    navs = {r_: pg.evaluate(f"()=>{{role='{r_}';render();return document.querySelectorAll('#nav button').length}}") for r_ in ["admin", "reception", "therapist"]}
    rec("PI-01", "Interfaz", "Navegación por rol", "5 / 5 / 2 pantallas", f"{navs}", navs == {"admin": 5, "reception": 5, "therapist": 2}, "PER-04")
    bad = [f"{r_}/{v}" for r_ in ["admin", "reception", "therapist"] for v in ["agenda", "patients", "packages", "history", "settings"] if not tj(pg, f"()=>{{role='{r_}';page='{v}';render();return 1}}")[0]]
    rec("PI-02", "Interfaz", "Vistas por rol (15 combinaciones)", "Sin errores", f"fallas={bad or 'ninguna'} · errores JS={len(errs)}", not bad and not errs, "INT-01–05")
    pg.evaluate("()=>{role='therapist';page='agenda';render()}"); m1 = pg.evaluate("()=>/\\$\\d/.test(document.getElementById('app').innerText)")
    rec("PI-03", "Interfaz", "El terapeuta no ve importes", "Ningún monto", f"montos visibles={m1}", not m1, "PER-15")
    pg.evaluate("()=>{role='admin';page='agenda';render()}"); unl = {}
    for nm, js in [("Nueva cita", "newAppointment()"), ("Paciente", "newPatient()"), ("Abono", "paymentForm('COM-002')"), ("Cancelación", "cancelAppointment('CIT-004')"), ("Bloqueo", "newBlock()")]:
        pg.evaluate(f"()=>{{close();{js}}}")
        unl[nm] = pg.evaluate("()=>[...document.querySelectorAll('#modal input,#modal select,#modal textarea')].filter(e=>e.type!=='checkbox'&&!(e.id&&document.querySelector('label[for=\"'+e.id+'\"]'))&&!e.getAttribute('aria-label')).length")
    pg.evaluate("()=>close()")
    rec("PI-04", "Interfaz", "Campos con etiqueta asociada", "Todos etiquetados", f"{unl}", sum(unl.values()) == 0, "Accesibilidad")
    pg.evaluate("()=>cancelAppointment('CIT-004')"); pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    rec("PI-05", "Interfaz", "Cerrar diálogo con Escape", "Se cierra", f"cerrado={not pg.evaluate('()=>document.getElementById(\"modal\").open')}", not pg.evaluate("()=>document.getElementById('modal').open"), "Usabilidad")
    pg.evaluate("()=>cancelAppointment('CIT-004')"); reason_submit(pg); pg.wait_for_timeout(150)
    rec("PI-06", "Interfaz", "Aviso (toast) tras cancelar", "Mensaje visible", f"«{pg.inner_text('#toast')}»", "sin descontar" in pg.inner_text("#toast"), "UX")
    ctx.close()
    for w, h in [(1440, 900), (1024, 768), (768, 1024), (390, 844)]:
        ctx, pg, errs, _ = fresh(b, (w, h))
        ov = max(pg.evaluate(f"()=>{{page='{v}';render();return document.documentElement.scrollWidth-innerWidth}}") for v in ["agenda", "patients", "packages", "history", "settings"])
        pg.evaluate("()=>{page='agenda';render()}"); pg.screenshot(path=str(OUT / f"resp_{w}.png"))
        rec(f"PI-{7 + [1440,1024,768,390].index(w):02d}", "Interfaz", f"Diseño adaptable {w}×{h}", "Sin desplazamiento horizontal", f"desborde máx.={ov}px", ov <= 1, "RES-01"); ctx.close()
    def lum(hx):
        c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]; return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    cr = lambda a, b_: round((max(lum(a), lum(b_)) + .05) / (min(lum(a), lum(b_)) + .05), 2)
    pairs = [("Texto secundario s/ fondo", "#61777b", "#f6f7f3"), ("Celda «+ Reservar»", "#83948c", "#ffffff"), ("Texto principal", "#183e43", "#ffffff"), ("Botón primario", "#ffffff", "#176b64")]
    vals = [(n, cr(a, b_)) for n, a, b_ in pairs]
    rec("PI-11", "Interfaz", "Contraste WCAG AA (≥ 4.5:1)", "Todas ≥ 4.5:1", " · ".join(f"{n} {v}:1" for n, v in vals), all(v >= 4.5 for _, v in vals), "Accesibilidad")
    b.close()
(OUT / "resultados.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
print("TOTAL", len(R), "PASAN", sum(r["ok"] for r in R))
