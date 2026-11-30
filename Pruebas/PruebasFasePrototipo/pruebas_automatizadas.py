"""Pruebas de fiabilidad e interfaz del prototipo Rehabilita_Agenda_v2.html (v2.2, 48 casos)."""
import json, time, random, statistics as st
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = (ROOT / "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html").as_uri()
OUT = Path(__file__).resolve().parents[2] / "Herramientas" / "qa"
OUT.mkdir(exist_ok=True)
FIXED = "2026-11-30"
R = []  # resultados
import re as _re
_src = (ROOT / "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html").read_text(encoding="utf-8")
MUTED = _re.search(r"--muted:(#[0-9a-f]{6})", _src).group(1)
EMPTY = _re.search(r"\.slot \.empty\{[^}]*?color:(#[0-9a-f]{6})", _src).group(1)

FIX_JS = """(d)=>{db=seed();db.clock=d+'T08:30';const base=db.appointments[0].date;
const delta=(new Date(d+'T12:00')-new Date(base+'T12:00'))/864e5;const mv=s=>dayAdd(s.slice(0,10),delta)+s.slice(10);
db.appointments.forEach(a=>a.date=mv(a.date));db.purchases.forEach(p=>p.at=mv(p.at));db.payments.forEach(p=>p.at=mv(p.at));
db.audit.forEach(a=>a.at=mv(a.at));viewDate=d;page='agenda';role='admin';save();render();}"""

def rec(id_, kind, name, expected, obtained, ok, ms=None, ref=""):
    R.append({"id": id_, "tipo": kind, "nombre": name, "esperado": expected, "obtenido": obtained, "ok": bool(ok), "ms": ms, "ref": ref})
    print(("PASA " if ok else "FALLA") + f" {id_} {name} :: {obtained}")

def fresh(b, vp=(1440, 960), init=None):
    ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]})
    if init: ctx.add_init_script(init)
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("dialog", lambda d: d.accept())
    t0 = time.perf_counter(); pg.goto(URL); load = (time.perf_counter() - t0) * 1000
    pg.evaluate(FIX_JS, FIXED)
    return ctx, pg, errs, load

def ev(pg, js, *a):
    return pg.evaluate(js, *a)

def try_js(pg, js):
    try:
        return True, pg.evaluate(js)
    except Exception as e:
        return False, str(e).split("\n")[0].replace("Page.evaluate: Error: ", "")

def cancel(pg, cid, who="paciente", notice=None, reason="Prueba automatizada"):
    ev(pg, f"()=>{{close();cancelAppointment('{cid}')}}")
    if who == "centro": pg.check("input[name=who][value=centro]")
    if notice: pg.fill("#noticeAt", notice)
    prev = pg.inner_text("#cancelPreview")
    pg.fill("textarea[name=reason]", reason); pg.click("#form button[type=submit]")
    err = pg.inner_text("#formError") if pg.evaluate("()=>document.getElementById('modal').open") else ""
    return prev, err

def penalties(pg, cid):
    return ev(pg, f"()=>db.consumptions.filter(c=>c.appointment==='{cid}'&&c.valid).map(c=>c.kind)")

NEXT = "2026-12-01"
def resched(pg, cid, who="paciente", notice=None, date=NEXT, hour=None, reason="Reprogramación de prueba"):
    ev(pg, f"()=>{{close();newAppointment({{old:'{cid}'}})}}")
    pg.fill("input[name=date]", date)
    if hour: pg.select_option("select[name=hour]", str(hour))
    if who == "centro": pg.check("input[name=rwho][value=centro]")
    if notice: pg.fill("#rnoticeAt", notice)
    pg.wait_for_timeout(80)
    prev = pg.inner_text("#reschedPreview")
    pg.fill("textarea[name=reason]", reason); pg.click("#form button[type=submit]")
    err = pg.inner_text("#formError") if pg.evaluate("()=>document.getElementById('modal').open") else ""
    return prev, err

def status(pg, cid):
    return ev(pg, f"()=>db.appointments.find(a=>a.id==='{cid}').status")

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    # ================= FIABILIDAD =================
    ctx, pg, errs, load = fresh(b)
    ok = ev(pg, "()=>validState(db)")
    rec("PF-01", "Fiabilidad", "Carga inicial y estado válido", "Carga sin errores; validState = verdadero", f"{load:.0f} ms; validState={ok}; errores={len(errs)}", ok and not errs, round(load), "RF-22, CAL-01")
    # regla 4h
    prev, err = cancel(pg, "CIT-004")
    rec("PF-02", "Fiabilidad", "Cancelación con 5 h 30 min (≥ 4 h)", "Sin descuento; estado «cancelada»; horario libre",
        f"{prev.splitlines()[0]} · estado={ev(pg, 'x=>db.appointments.find(a=>a.id===\"CIT-004\").status')} · descuentos={penalties(pg,'CIT-004')}",
        "A tiempo" in prev and not penalties(pg, "CIT-004"), None, "RN-20, CA-15")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:00';}")
    prev, err = cancel(pg, "CIT-004")
    rec("PF-03", "Fiabilidad", "Cancelación exactamente 4 h antes (10:00 → 14:00)", "A tiempo (240 min); sin descuento",
        f"{prev.splitlines()[0]} · descuentos={penalties(pg,'CIT-004')}", "4 h 00 min" in prev and not penalties(pg, "CIT-004"), None, "RN-20, CA-16")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:01';}")
    prev, err = cancel(pg, "CIT-004")
    rec("PF-04", "Fiabilidad", "Cancelación 3 h 59 min antes (10:01 → 14:00)", "Cancelación tardía; 1 descuento «cancelación tardía»",
        f"{prev.splitlines()[0]} · descuentos={penalties(pg,'CIT-004')}", penalties(pg, "CIT-004") == ["cancelación tardía"], None, "RN-20, CA-17")
    ok2, msg = try_js(pg, "()=>applyPenalty(db.appointments.find(a=>a.id==='CIT-004'),'inasistencia')")
    rec("PF-05", "Fiabilidad", "Segundo descuento sobre la misma cita", "Rechazo ERR-12; sigue 1 descuento",
        f"{msg} · descuentos={len(penalties(pg,'CIT-004'))}", (not ok2) and len(penalties(pg, "CIT-004")) == 1, None, "RN-21, CA-20")
    ev(pg, FIX_JS, FIXED)
    prev, err = cancel(pg, "CIT-002", who="centro")
    a = ev(pg, "()=>db.appointments.find(a=>a.id==='CIT-002')")
    rec("PF-06", "Fiabilidad", "Cancelación del centro registrada por administración", "Sin descuento; contacto pendiente",
        f"{prev.splitlines()[0]} · canceladaPor={a.get('cancelBy')} · contactado={a.get('contacted')} · descuentos={penalties(pg,'CIT-002')}",
        a.get("cancelBy") == "centro" and not penalties(pg, "CIT-002"), None, "RN-22, CA-19")
    ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T09:50';role='reception';render()}")
    ev(pg, "()=>cancelAppointment('CIT-001',false,true)"); pg.fill("#reason", "No se presentó"); pg.click("#form button[type=submit]")
    rec("PF-07", "Fiabilidad", "Inasistencia en paquete (recepción, 9:50)", "1 descuento «inasistencia»", f"descuentos={penalties(pg,'CIT-001')}",
        penalties(pg, "CIT-001") == ["inasistencia"], None, "RN-07, CA-18")
    ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T11:50';render()}")
    ev(pg, "()=>cancelAppointment('CIT-003',false,true)"); pg.fill("#reason", "No se presentó"); pg.click("#form button[type=submit]")
    rec("PF-08", "Fiabilidad", "Inasistencia en sesión individual", "Sin descuento (manejo actual aprobado, PC-10)", f"descuentos={penalties(pg,'CIT-003')}",
        penalties(pg, "CIT-003") == [], None, "PC-10")
    ok2, msg = try_js(pg, "()=>reverseConsumption('CIT-001')")
    rec("PF-09", "Fiabilidad", "Recepción intenta revertir un descuento", "Rechazo por permisos", msg, not ok2, None, "PER-21")
    ev(pg, "()=>{role='admin';render();reverseConsumption('CIT-001')}"); pg.fill("#reason", "Emergencia comprobada"); pg.click("#form button[type=submit]")
    rec("PF-10", "Fiabilidad", "Administración revierte un descuento con motivo", "Consumo revertido; registro conservado",
        f"válidos={penalties(pg,'CIT-001')} · total registros={ev(pg, 'x=>db.consumptions.filter(c=>c.appointment===\"CIT-001\").length')}",
        penalties(pg, "CIT-001") == [] and ev(pg, "()=>db.consumptions.filter(c=>c.appointment==='CIT-001').length") == 1, None, "RN-25, CA-22")
    ev(pg, FIX_JS, FIXED)
    ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T08:30';}")
    prev, err = cancel(pg, "CIT-005", notice=FIXED + "T09:00")
    nv = ev(pg, "()=>document.getElementById('noticeAt')?.validity.valid")
    err = err or ("validación del campo (máx. = hora actual)" if nv is False else "")
    rec("PF-11", "Fiabilidad", "Hora del aviso posterior a la hora actual", "Rechazo (validación del campo o ERR-14); la cita no cambia",
        f"«{err}» · estado={ev(pg, 'x=>db.appointments.find(a=>a.id===\"CIT-005\").status')}", bool(err) and ev(pg, "()=>db.appointments.find(a=>a.id==='CIT-005').status") == "reservada", None, "ERR-14")
    ev(pg, "()=>{close();db.clock=db.clock.slice(0,10)+'T09:10';render()}")
    ev(pg, "()=>cancelAppointment('CIT-001')")
    dis = ev(pg, "()=>document.querySelector('input[name=who][value=paciente]').disabled")
    rec("PF-12", "Fiabilidad", "Paciente intenta cancelar una cita ya iniciada", "Opción «paciente» deshabilitada (ERR-13)", f"opción deshabilitada={dis}", dis, None, "ERR-13")
    ev(pg, "()=>close()"); ev(pg, FIX_JS, FIXED)
    ok2, msg = try_js(pg, "()=>validateBooking({patient:'PAC-003',date:db.clock.slice(0,10),hour:9,therapist:'T3',room:'1'})")
    rec("PF-13", "Fiabilidad", "Tercera reserva en un bloque con dos espacios ocupados", "Rechazo por espacio/terapeuta ocupado", msg, not ok2, None, "RN-03, CA-01")
    ok2, msg = try_js(pg, "()=>validateBooking({patient:'PAC-003',date:db.clock.slice(0,10),hour:15,therapist:'T3',room:'1'})")
    rec("PF-14", "Fiabilidad", "Reserva sin sesiones libres (sesión individual ya reservada)", "Rechazo ERR-04", msg, (not ok2) and "sesiones libres" in msg, None, "RN-14")
    ok2, msg = try_js(pg, "()=>validateBooking({patient:'PAC-001',date:dayAdd(db.clock.slice(0,10),42),hour:9,therapist:'T1',room:'1'})")
    rec("PF-15", "Fiabilidad", "Reserva a 42 días (lunes)", "Rechazo por ventana de 30 días", msg, not ok2, None, "RN-04")
    ev(pg, "()=>paymentForm('COM-002')"); pg.fill("input[name=amount]", "1800"); pg.click("#form button[type=submit]")
    e2 = pg.inner_text("#formError") or ("validación del campo: máx. " + pg.evaluate("()=>document.querySelector('input[name=amount]').max") if not pg.evaluate("()=>document.querySelector('input[name=amount]').validity.valid") else "")
    rec("PF-16", "Fiabilidad", "Abono mayor al saldo ($1,800 sobre $1,700)", "Rechazo ERR-06; saldo sin cambio", f"«{e2}» · saldo={ev(pg, 'x=>owed(\"COM-002\")')/100}",
        bool(e2) and ev(pg, "()=>owed('COM-002')") == 170000, None, "RN-16, CA-10")
    pg.fill("input[name=amount]", "700"); pg.click("#form button[type=submit]")
    rec("PF-17", "Fiabilidad", "Abono válido reduce solo su compra", "COM-002 baja a $1,000; otras compras sin cambio",
        f"COM-002={ev(pg,'x=>owed(\"COM-002\")')/100} · COM-001={ev(pg,'x=>owed(\"COM-001\")')/100}", ev(pg, "()=>owed('COM-002')") == 100000 and ev(pg, "()=>owed('COM-001')") == 0, None, "CA-09")
    ev(pg, "()=>{close();db.clock=db.clock.slice(0,10)+'T09:00';arrive('CIT-001');db.clock=db.clock.slice(0,10)+'T09:50';role='therapist';render();}")
    ev(pg, "()=>{close();finish('CIT-001')}")
    ok2, msg = try_js(pg, "()=>finish('CIT-001')")
    n = ev(pg, "()=>db.consumptions.filter(c=>c.appointment==='CIT-001'&&c.valid).length")
    rec("PF-18", "Fiabilidad", "Confirmar dos veces la misma atención", "Un solo consumo «atención»", f"consumos={n} · 2.º intento: {msg}", n == 1 and not ok2, None, "RF-10, CA-05")
    ev(pg, "()=>{role='admin';render()}")
    old = ev(pg, "()=>purchase('COM-001').price")
    ev(pg, "()=>priceForm('C5')"); pg.fill("#catalogPrice", "2000"); pg.fill("textarea[name=reason]", "Ajuste de prueba"); pg.click("#form button[type=submit]")
    rec("PF-19", "Fiabilidad", "Cambio de precio de catálogo", "Compras existentes conservan su precio", f"COM-001 antes={old/100} después={ev(pg,'x=>purchase(\"COM-001\").price')/100} · catálogo={ev(pg,'x=>db.catalog[1].price')/100}",
        ev(pg, "()=>purchase('COM-001').price") == old, None, "RN-17, CA-12")
    # doble clic en enviar
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>cancelAppointment('CIT-005')"); pg.fill("textarea[name=reason]", "Doble clic")
    pg.evaluate("()=>{const b=document.querySelector('#form button[type=submit]');b.click();b.click();}")
    n = ev(pg, "()=>db.audit.filter(a=>a.detail.includes('CIT-005')).length")
    rec("PF-20", "Fiabilidad", "Doble clic en «Confirmar cancelación»", "Una sola operación y un solo descuento", f"movimientos={n} · descuentos={len(penalties(pg,'CIT-005'))}", n == 1 and len(penalties(pg, "CIT-005")) == 1, None, "INT-07")
    # persistencia
    ev(pg, "()=>save()"); pg.reload(); st_ = ev(pg, "()=>[db.appointments.find(a=>a.id==='CIT-005').status, db.consumptions.length]")
    rec("PF-21", "Fiabilidad", "Persistencia tras recargar el navegador", "Se conserva la cancelación tardía y su descuento", f"estado={st_[0]} · consumos={st_[1]}", st_[0] == "tardia" and st_[1] >= 1, None, "P20")
    ctx.close()
    # almacenamiento corrupto
    ctx = b.new_context(); pg = ctx.new_page(); e3 = []; pg.on("pageerror", lambda e: e3.append(str(e)))
    pg.goto(URL); pg.evaluate("()=>localStorage.setItem('proto:rehabilita-agenda:v2','{dañado')"); pg.reload()
    w = pg.inner_text("#storage-warning"); raw = pg.evaluate("()=>localStorage.getItem('proto:rehabilita-agenda:v2')")
    rec("PF-22", "Fiabilidad", "Datos guardados dañados", "Aviso visible; demo temporal; no sobrescribe los datos", f"aviso={'sí' if w else 'no'} · datos originales intactos={raw=='{dañado'} · errores JS={len(e3)}", bool(w) and raw == "{dañado" and not e3, None, "RF-23")
    ctx.close()
    # almacenamiento bloqueado
    ctx = b.new_context(); ctx.add_init_script("Storage.prototype.setItem=function(){throw new Error('bloqueado')}")
    pg = ctx.new_page(); e4 = []; pg.on("pageerror", lambda e: e4.append(str(e))); pg.goto(URL)
    pg.evaluate("()=>{role='admin';cancelAppointment('CIT-004')}"); pg.fill("textarea[name=reason]", "Prueba sin almacenamiento"); pg.click("#form button[type=submit]")
    w = pg.inner_text("#storage-warning")
    rec("PF-23", "Fiabilidad", "Navegador que no permite guardar", "Opera en memoria y avisa al usuario", f"aviso=«{w[:60]}…» · errores JS={len(e4)}", "no permite guardar" in w and not e4, None, "RF-23, ERR-08")
    ctx.close()
    # estrés aleatorio
    ctx, pg, errs, _ = fresh(b)
    random.seed(7); ops = {"reservar": 0, "cancelar": 0, "abonar": 0, "adquirir": 0, "rechazos": 0}; times = []
    script = """(op)=>{const t=performance.now();let r='ok';try{
      const day=dayAdd(db.clock.slice(0,10),op.d);const wd=new Date(day+'T12:00').getDay();
      if(op.k==='adquirir'){const c=db.catalog[op.c];db.purchases.push({id:uid('COM'),patient:db.patients[op.p].id,name:c.name,sessions:c.sessions,price:c.price,at:db.clock});}
      if(op.k==='reservar'){const a={id:uid('CIT'),patient:db.patients[op.p].id,date:day,hour:HOURS[op.h],therapist:db.therapists[op.t].id,room:String(op.r),status:'reservada',reason:'',contacted:false,debtReason:'x',authorizedBy:'test'};const b=validateBooking(a);a.purchase=b.id;db.appointments.push(a);}
      if(op.k==='cancelar'){const act=db.appointments.filter(a=>active(a)&&startTime(a)>db.clock);if(act.length){const a=act[op.i%act.length];const mins=minsBetween(db.clock,startTime(a));const o=ruleOutcome('paciente',mins,isPackage(purchase(a.purchase)),'');if(o.penalty)applyPenalty(a,'cancelación tardía');a.status=mins<PEN_MIN?'tardia':'cancelada';}}
      if(op.k==='abonar'){const pr=db.purchases[op.i%db.purchases.length];const o=owed(pr.id);if(o>0)db.payments.push({id:uid('AB'),purchase:pr.id,amount:Math.min(o,op.m),method:'Efectivo',reference:'',at:db.clock,by:'test',valid:true});}
      if(op.k==='reloj'){db.clock=dayAdd(db.clock.slice(0,10),0)+'T'+String(8+op.h).padStart(2,'0')+':'+(op.i%2?'30':'05');}
    }catch(e){r='rechazo'}save();render();return [r,performance.now()-t];}"""
    for k in range(300):
        kind = random.choices(["reservar", "cancelar", "abonar", "adquirir", "reloj"], [45, 25, 15, 8, 7])[0]
        op = {"k": kind, "p": random.randrange(4), "c": random.randrange(3), "h": random.randrange(8), "t": random.randrange(3), "r": random.randint(1, 2), "d": random.randrange(0, 6), "i": random.randrange(1000), "m": random.choice([10000, 40000, 90000])}
        r, ms = pg.evaluate(script, op); times.append(ms)
        if kind in ops: ops[kind] += 1
        if r == "rechazo": ops["rechazos"] += 1
    inv = pg.evaluate("""()=>{const bad=[];for(const p of db.purchases){const u=used(p.id),c=committed(p.id);if(u+c>p.sessions||free(p.id)<0)bad.push(p.id+' sesiones');if(paid(p.id)>p.price)bad.push(p.id+' pago');}
      const seen={};for(const a of db.appointments){if(!(active(a)||a.status==='completada'))continue;for(const k of [a.date+a.hour+'R'+a.room,a.date+a.hour+'T'+a.therapist]){if(seen[k])bad.push('empalme '+k);seen[k]=1}}
      const dup=db.appointments.filter(a=>db.consumptions.filter(c=>c.appointment===a.id&&c.valid).length>1);return {bad,dup:dup.length,valid:validState(db),citas:db.appointments.length,consumos:db.consumptions.length,pagos:db.payments.length}}""")
    rec("PF-24", "Fiabilidad", "Estrés: 300 operaciones aleatorias", "Sin empalmes, sin sesiones negativas, pagos ≤ precio, ≤ 1 descuento por cita, estado válido",
        f"operaciones={ops} · citas={inv['citas']} · consumos={inv['consumos']} · pagos={inv['pagos']} · violaciones={len(inv['bad'])} · duplicados={inv['dup']} · validState={inv['valid']} · errores JS={len(errs)}",
        not inv["bad"] and inv["dup"] == 0 and inv["valid"] and not errs, round(st.mean(times), 1), "CAL-01")
    p95 = sorted(times)[int(len(times) * .95)]
    rec("PF-25", "Fiabilidad", "Tiempo por operación (guardar + redibujar) durante el estrés", "P95 ≤ 300 ms en el navegador (meta interna del prototipo)", f"promedio={st.mean(times):.1f} ms · P95={p95:.1f} ms · máximo={max(times):.1f} ms", p95 <= 300, round(p95, 1), "REN-02 (referencial)")
    rt = []
    for _ in range(50):
        rt.append(pg.evaluate("()=>{const t=performance.now();page='agenda';render();return performance.now()-t}"))
    rec("PF-26", "Fiabilidad", "Tiempo de dibujo de la agenda (50 repeticiones)", "P95 ≤ 100 ms", f"promedio={st.mean(rt):.1f} ms · P95={sorted(rt)[47]:.1f} ms", sorted(rt)[47] <= 100, round(sorted(rt)[47], 1), "REN-01 (referencial)")
    pg.evaluate("()=>{db=seed();save();render()}")
    rec("PF-27", "Fiabilidad", "Reinicio de la demostración", "Vuelve a los 5 ejemplos iniciales", f"citas={pg.evaluate('()=>db.appointments.length')} · consumos={pg.evaluate('()=>db.consumptions.length')}", pg.evaluate("()=>db.appointments.length") == 5, None, "—")
    # ---- Decisiones aprobadas por el cliente (PC-10 a PC-13) ----
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:30';}")
    prev, err = resched(pg, "CIT-004")
    newid = ev(pg, "()=>db.appointments.find(a=>a.replaces==='CIT-004')?.id||''")
    rec("PF-28", "Fiabilidad", "Reprogramación tardía a petición del paciente (paquete, 3 h 30 min)", "Vista previa «Reprogramación tardía»; la cita original cuenta como cancelación tardía (−1); nueva cita reservada",
        f"{prev.splitlines()[0] if prev else '—'} · original={status(pg,'CIT-004')} · descuentos={penalties(pg,'CIT-004')} · nueva={newid and status(pg,newid)} {err}",
        "Reprogramación tardía" in prev and status(pg, "CIT-004") == "tardia" and penalties(pg, "CIT-004") == ["cancelación tardía"] and newid and status(pg, newid) == "reservada", None, "PC-11, RN-26, CA-24")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:30';}")
    prev, err = resched(pg, "CIT-004", who="centro")
    rec("PF-29", "Fiabilidad", "Reprogramación con menos de 4 h solicitada por el centro", "Sin descuento; la cita original queda «reprogramada»",
        f"{prev.splitlines()[0] if prev else '—'} · original={status(pg,'CIT-004')} · descuentos={penalties(pg,'CIT-004')} {err}",
        "centro" in prev and status(pg, "CIT-004") == "reprogramada" and not penalties(pg, "CIT-004"), None, "PC-11, CA-24")
    ev(pg, FIX_JS, FIXED)
    prev, err = resched(pg, "CIT-004")
    rec("PF-30", "Fiabilidad", "Reprogramación a tiempo (5 h 30 min)", "Sin descuento; la reserva pasa a la nueva cita",
        f"{prev.splitlines()[0] if prev else '—'} · original={status(pg,'CIT-004')} · descuentos={penalties(pg,'CIT-004')} {err}",
        "a tiempo" in prev.lower() and status(pg, "CIT-004") == "reprogramada" and not penalties(pg, "CIT-004"), None, "PC-11")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:00';}")
    prev, err = resched(pg, "CIT-003", date=FIXED, hour=15)
    rec("PF-31", "Fiabilidad", "Reprogramación tardía de una sesión individual", "Sin descuento (manejo actual, PC-10)",
        f"{prev.splitlines()[0] if prev else '—'} · original={status(pg,'CIT-003')} · descuentos={penalties(pg,'CIT-003')} {err}",
        not penalties(pg, "CIT-003") and status(pg, "CIT-003") == "reprogramada", None, "PC-10, PC-11")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:07';}")
    prev, err = cancel(pg, "CIT-004", notice=FIXED + "T10:00")
    a4 = ev(pg, "()=>{const a=db.appointments.find(a=>a.id==='CIT-004');return [a.noticeAt,a.registeredAt,db.audit[0].detail]}")
    rec("PF-32", "Fiabilidad", "Aviso 10:00 registrado a las 10:07 (cita 14:00)", "Conserva la sesión; se guardan la hora del aviso y la de captura",
        f"{prev.splitlines()[0]} · aviso={a4[0][11:]} · captura={a4[1][11:]} · descuentos={penalties(pg,'CIT-004')}",
        "4 h 00 min" in prev and not penalties(pg, "CIT-004") and a4[0].endswith("10:00") and a4[1].endswith("10:07") and "10:00 → 10:07" in a4[2], None, "PC-12, RN-27, CA-25")
    ev(pg, FIX_JS, FIXED); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T10:01';}")
    cancel(pg, "CIT-004")
    ev(pg, "()=>{reverseConsumption('CIT-004')}"); pg.fill("#reason", "Emergencia médica comprobada"); pg.click("#form button[type=submit]")
    rv = ev(pg, "()=>{const c=db.consumptions.filter(c=>c.appointment==='CIT-004');return {n:c.length,valid:c.filter(x=>x.valid).length,by:c[0].reversedBy||'',at:c[0].reversedAt||'',why:c[0].reason||'',mov:db.audit.filter(m=>m.detail.includes('CIT-004')).map(m=>m.action)}}")
    rec("PF-33", "Fiabilidad", "Reversión de un descuento justificado (administración)", "Movimiento original conservado; registra quién, cuándo y por qué",
        f"registros={rv['n']} · válidos={rv['valid']} · quién={rv['by']} · cuándo={rv['at'][11:]} · motivo={rv['why']} · movimientos={rv['mov']}",
        rv["n"] == 1 and rv["valid"] == 0 and rv["by"] and rv["at"] and rv["why"] and len(rv["mov"]) >= 2, None, "PC-13, RN-25, CA-22")
    pg.evaluate("()=>{db=seed();save();render()}")
    ctx.close()

    # ================= INTERFAZ =================
    ctx, pg, errs, _ = fresh(b)
    navs = {}
    for r_ in ["admin", "reception", "therapist"]:
        navs[r_] = pg.evaluate(f"()=>{{role='{r_}';render();return [...document.querySelectorAll('#nav button')].map(b=>b.textContent.trim())}}")
    okn = len(navs["admin"]) == 5 and len(navs["reception"]) == 5 and navs["therapist"] == ["▦Agenda", "☷Reglas y equipo"]
    rec("PI-01", "Interfaz", "Navegación por rol", "Admin. y recepción: 5 pantallas; terapeuta: Agenda y Reglas", f"admin={len(navs['admin'])} · recepción={len(navs['reception'])} · terapeuta={[x[1:] for x in navs['therapist']]}", okn, None, "PER-04")
    bad = []
    for r_ in ["admin", "reception", "therapist"]:
        for v in ["agenda", "patients", "packages", "history", "settings"]:
            ok_, m = try_js(pg, f"()=>{{role='{r_}';page='{v}';render();return document.getElementById('app').innerText.length}}")
            if not ok_ or m < 100: bad.append(f"{r_}/{v}")
    rec("PI-02", "Interfaz", "Todas las vistas se dibujan para cada rol (15 combinaciones)", "Sin errores; contenido visible", f"fallas={bad or 'ninguna'} · errores JS={len(errs)}", not bad and not errs, None, "INT-01 a INT-05")
    pg.evaluate("()=>{role='therapist';page='agenda';render()}")
    money_ag = pg.evaluate("()=>/\\$\\d/.test(document.getElementById('app').innerText)")
    pg.evaluate("()=>appointmentDetail('CIT-001')"); money_dt = pg.evaluate("()=>/\\$\\d/.test(document.getElementById('modalBody').innerText)"); pg.evaluate("()=>close()")
    rec("PI-03", "Interfaz", "El terapeuta no ve importes", "Ningún monto en agenda ni en detalle", f"agenda con $={money_ag} · detalle con $={money_dt}", not money_ag and not money_dt, None, "PER-03, PER-15")
    pg.evaluate("()=>{role='admin';page='agenda';render()}")
    # etiquetas de formulario
    unl = {}
    for nm, js in [("Nueva cita", "newAppointment()"), ("Paciente", "newPatient()"), ("Abono", "paymentForm('COM-002')"), ("Cancelación", "cancelAppointment('CIT-004')"), ("Bloqueo", "newBlock()"), ("Adquisición", "newPurchase()")]:
        pg.evaluate(f"()=>{{close();{js}}}")
        unl[nm] = pg.evaluate("()=>[...document.querySelectorAll('#modal input:not([type=radio]):not([type=checkbox]),#modal select,#modal textarea')].filter(e=>!(e.id&&document.querySelector('label[for=\"'+e.id+'\"]'))&&!e.getAttribute('aria-label')&&!e.closest('label')).map(e=>e.name||e.id||e.tagName)")
    pg.evaluate("()=>close()")
    total_unl = sum(len(v) for v in unl.values())
    rec("PI-04", "Interfaz", "Campos de formularios con etiqueta asociada", "Todos los campos tienen <label for> o aria-label", "; ".join(f"{k}: {v or 'ok'}" for k, v in unl.items()), total_unl == 0, None, "CAL-04 (accesibilidad)")
    nob = pg.evaluate("()=>{const r=[];for(const v of ['agenda','patients','packages','history','settings']){page=v;render();r.push(...[...document.querySelectorAll('button')].filter(b=>!b.textContent.trim()&&!b.getAttribute('aria-label')).map(b=>v))}page='agenda';render();return r}")
    rec("PI-05", "Interfaz", "Botones con texto o nombre accesible", "Ningún botón vacío", f"botones sin nombre={len(nob)}", not nob, None, "Accesibilidad")
    pg.evaluate("()=>cancelAppointment('CIT-004')"); pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    esc = not pg.evaluate("()=>document.getElementById('modal').open")
    rec("PI-06", "Interfaz", "Cerrar diálogo con Escape", "El diálogo se cierra", f"cerrado={esc}", esc, None, "Usabilidad")
    pg.evaluate("()=>cancelAppointment('CIT-005')")
    c1 = pg.evaluate("()=>document.querySelector('#cancelPreview .verdict').className"); pg.check("input[name=who][value=centro]")
    c2 = pg.evaluate("()=>document.querySelector('#cancelPreview .verdict').className")
    rec("PI-07", "Interfaz", "La vista previa cambia al elegir quién cancela", "Rojo (tardía) → neutro (centro)", f"paciente=«{c1}» · centro=«{c2}»", "red" in c1 and "red" not in c2, None, "RF-27")
    pg.click("#form button[type=submit]"); e5 = pg.inner_text("#formError")
    rec("PI-08", "Interfaz", "Mensaje de error al omitir el motivo", "Error visible junto al formulario; datos conservados", f"«{e5 or '(validación nativa del navegador)'}» · diálogo abierto={pg.evaluate('()=>document.getElementById(\"modal\").open')}", pg.evaluate("()=>document.getElementById('modal').open"), None, "ERR-01")
    pg.evaluate("()=>close()")
    pg.evaluate("()=>{page='settings';render()}")
    res = {}
    for pr, exp in [("08:00|paciente", "A tiempo"), ("10:00|paciente", "4 h 00 min"), ("10:01|paciente", "tardía"), ("14:50|noshow", "Inasistencia"), ("13:30|centro", "centro")]:
        pg.click(f"button[data-calc-preset='{pr}']"); t = pg.inner_text("#calcOut").splitlines()[0]; res[pr] = (exp.lower() in t.lower(), t)
    rec("PI-09", "Interfaz", "Simulador de la regla de 4 horas (6 ejemplos)", "Cada botón muestra el resultado esperado", " · ".join(v[1] for v in res.values()), all(v[0] for v in res.values()), None, "INT-05")
    pg.evaluate("()=>{page='agenda';render();cancelAppointment('CIT-004')}"); pg.fill("textarea[name=reason]", "x" * 10); pg.click("#form button[type=submit]"); pg.wait_for_timeout(150)
    toast = pg.inner_text("#toast"); vis = pg.evaluate("()=>!document.getElementById('toast').classList.contains('off')")
    rec("PI-10", "Interfaz", "Aviso (toast) de confirmación tras cancelar", "Mensaje visible con el resultado", f"«{toast}»", vis and "horario" in toast.lower(), None, "RF-27")
    ctx.close()
    # responsive
    for w, h in [(1440, 900), (1024, 768), (768, 1024), (390, 844)]:
        ctx, pg, errs, _ = fresh(b, (w, h))
        ovf = {}
        for v in ["agenda", "patients", "packages", "history", "settings"]:
            ovf[v] = pg.evaluate(f"()=>{{page='{v}';render();return document.documentElement.scrollWidth-innerWidth}}")
        pg.evaluate("()=>{page='agenda';render()}"); pg.screenshot(path=str(OUT / f"resp_{w}.png"))
        pg.evaluate("()=>cancelAppointment('CIT-005')"); dlg = pg.evaluate("()=>{const r=document.getElementById('modal').getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),innerWidth]}")
        pg.screenshot(path=str(OUT / f"resp_{w}_dlg.png"))
        worst = max(ovf.values())
        rec(f"PI-{11 + [1440,1024,768,390].index(w):02d}", "Interfaz", f"Diseño adaptable a {w}×{h}", "Sin desplazamiento horizontal; diálogo dentro de pantalla",
            f"desborde máx.={worst}px ({', '.join(f'{k}:{v}' for k,v in ovf.items() if v>0) or 'ninguno'}) · diálogo x={dlg[0]}–{dlg[1]} de {dlg[2]}", worst <= 1 and dlg[0] >= 0 and dlg[1] <= dlg[2], None, "RES-01, CAL-08")
        ctx.close()
    # contraste
    def lum(hx):
        c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    def cr(a, b_): A, B = sorted([lum(a), lum(b_)], reverse=True); return (A + .05) / (B + .05)
    pairs = [("Texto principal", "#183e43", "#ffffff"), ("Texto secundario", MUTED, "#ffffff"), ("Texto secundario s/ fondo", MUTED, "#f6f7f3"), ("Botón primario", "#ffffff", "#176b64"), ("Etiqueta de estado", "#296052", "#e8efeb"), ("Aviso ámbar", "#805012", "#fff0d9"), ("Etiqueta −1 sesión", "#8a2f2f", "#fbeaea"), ("Celda vacía «+ Reservar»", EMPTY, "#ffffff")]
    cres = [(n, round(cr(a, b_), 2)) for n, a, b_ in pairs]
    low = [f"{n} {v}:1" for n, v in cres if v < 4.5]
    rec("PI-15", "Interfaz", "Contraste de color (WCAG 2.1 AA, texto normal ≥ 4.5:1)", "Todas las combinaciones ≥ 4.5:1", " · ".join(f"{n} {v}:1" for n, v in cres), not low, None, "Accesibilidad")
    b.close()

(OUT / "resultados.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
print("TOTAL", len(R), "PASAN", sum(r["ok"] for r in R))

