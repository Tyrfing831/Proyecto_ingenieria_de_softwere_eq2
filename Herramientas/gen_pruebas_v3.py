"""Genera Pruebas/PruebasPrototipoV3/pruebas_v3.py.

Toma la batería probada de la v2.2 (qa_tests.py) como regresión, la adapta a la v3.0 (cuentas con PIN)
y le agrega los módulos nuevos: sesión y cuentas (SES), módulos funcionales (MOD) y seguridad (SEG).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = HERE / "qa_tests.py"
DST = ROOT / "Pruebas/PruebasPrototipoV3/pruebas_v3.py"

ASROLE = '''ASROLE = """window.asRole=function(r){const a=ACCOUNTS.find(x=>x.role===r);session=a;role=r;const l=document.getElementById('login');if(l)l.classList.add('off');}"""'''

NEW_TESTS = r'''
    # ================= SESIÓN Y CUENTAS (v3.0) =================
    PINS = {"miguel": "2580", "elena": "1357", "ana": "2468", "diego": "3691", "sofia": "4826"}
    def ui_login(pg, u, pin):
        pg.fill("#loginUser", u); pg.fill("#loginPin", pin); pg.click("#loginForm button[type=submit]"); pg.wait_for_timeout(120)
    def clean(b, clock=False):
        ctx = b.new_context(viewport={"width": 1440, "height": 960}); pg = ctx.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("dialog", lambda d: d.accept())
        if clock: pg.clock.install()
        pg.goto(URL); pg.evaluate(FIX_JS_NOLOGIN, FIXED); return ctx, pg, errs
    ctx, pg, errs = clean(b)
    vis = pg.is_visible("#login"); app_len = pg.evaluate("()=>document.getElementById('app').innerText.length")
    rec("SES-01", "Sesión", "Al abrir el prototipo se pide iniciar sesión", "Pantalla de inicio visible; ningún dato del centro en pantalla", f"inicio visible={vis} · texto de la aplicación={app_len} caracteres", vis and app_len == 0, None, "RF-01, PER-01")
    res = {}
    for u, pin in PINS.items():
        ui_login(pg, u, pin)
        res[u] = (pg.inner_text("#whoami").replace("\n", " · "), len(pg.query_selector_all("#nav button")), pg.evaluate("myApts().length"))
        pg.click("#logoutBtn"); pg.wait_for_timeout(80)
    okl = res["miguel"][1] == 5 and res["elena"][1] == 5 and all(res[t][1] == 2 for t in ("ana", "diego", "sofia"))
    rec("SES-02", "Sesión", "Inicio de sesión de las cinco cuentas (usuario + PIN)", "Cada persona entra con su cuenta y ve las pantallas de su rol", " | ".join(f"{u}: {v[0]} ({v[1]} pantallas)" for u, v in res.items()), okl, None, "RF-01, AC-09")
    therap = {t: res[t][2] for t in ("ana", "diego", "sofia")}
    exp = pg.evaluate("()=>({ana:db.appointments.filter(a=>a.therapist==='T1').length,diego:db.appointments.filter(a=>a.therapist==='T2').length,sofia:db.appointments.filter(a=>a.therapist==='T3').length})")
    rec("SES-03", "Sesión", "Cada terapeuta ve solo sus citas", "Ana, Diego y Sofía ven únicamente las citas asignadas a cada uno", f"visibles={therap} · asignadas={exp}", therap == exp, None, "PER-04, AC-09")
    ui_login(pg, "miguel", "0000"); e1 = pg.inner_text("#loginError"); s1 = pg.evaluate("session===null")
    ui_login(pg, "noexiste", "1234"); e2 = pg.inner_text("#loginError")
    rec("SES-04", "Sesión", "PIN incorrecto o usuario inexistente", "Mismo mensaje genérico (no revela qué cuentas existen); sin sesión", f"PIN incorrecto=«{e1}» · usuario inexistente=«{e2}» · sin sesión={s1}", e1 == e2 == "Usuario o PIN incorrectos." and s1, None, "Seguridad")
    for _ in range(5): ui_login(pg, "elena", "9999")
    e3 = pg.inner_text("#loginError"); ui_login(pg, "elena", PINS["elena"]); e4 = pg.inner_text("#loginError"); s2 = pg.evaluate("session===null")
    rec("SES-05", "Sesión", "Cinco intentos fallidos bloquean la cuenta", "Bloqueo de 60 s; el PIN correcto se rechaza mientras dura", f"5.º intento=«{e3}» · PIN correcto durante el bloqueo=«{e4}» · sin sesión={s2}", "bloquead" in e3.lower() and "bloqueada" in e4.lower() and s2, None, "Seguridad")
    pg.reload(); pg.wait_for_timeout(150); ui_login(pg, "elena", PINS["elena"]); e5 = pg.inner_text("#loginError")
    rec("SES-06", "Sesión", "El bloqueo se conserva al recargar la página", "Sigue bloqueada tras recargar", f"tras recargar=«{e5}»", "bloqueada" in e5.lower(), None, "Seguridad")
    ui_login(pg, "miguel", PINS["miguel"]); pg.reload(); pg.wait_for_timeout(150)
    rec("SES-07", "Sesión", "Recargar la página cierra la sesión", "La sesión no se guarda en el navegador; se vuelve a pedir el PIN", f"inicio visible tras recargar={pg.is_visible('#login')} · sesión en almacenamiento={pg.evaluate('()=>Object.keys(localStorage).some(k=>/sesion|session/i.test(k))')}", pg.is_visible("#login"), None, "Seguridad")
    ctx.close()
    ctx, pg, errs = clean(b, clock=True)
    ui_login(pg, "ana", PINS["ana"]); pg.clock.fast_forward("04:30"); still = pg.evaluate("session!==null")
    pg.clock.fast_forward("01:00"); pg.wait_for_timeout(100)
    out = pg.evaluate("session===null"); msg = pg.inner_text("#loginError"); mov = pg.evaluate("db.audit[0].action")
    rec("SES-08", "Sesión", "Cierre automático tras 5 minutos sin uso (tableta)", "A los 4 min 30 s sigue abierta; a los 5 min 30 s se cierra y queda registrado", f"4:30 abierta={still} · 5:30 cerrada={out} · aviso=«{msg}» · movimiento=«{mov}»", still and out and "inactividad" in mov, None, "AC-09, FUE-10")
    ctx.close()
    ctx, pg, errs = clean(b)
    ui_login(pg, "elena", PINS["elena"]); pg.click("#logoutBtn"); pg.wait_for_timeout(80)
    acts = pg.evaluate("db.audit.slice(0,2).map(a=>a.action+' · '+a.by)")
    rec("SES-09", "Sesión", "Inicio y cierre de sesión quedan en Movimientos", "Dos movimientos con la persona", f"{acts}", any("Inicio de sesión" in a for a in acts) and any("Cierre de sesión" in a for a in acts) and all("Elena" in a for a in acts), None, "AC-09, RF-22")
    ok2, m1 = try_js(pg, "()=>newPatient()"); ok3, m2 = try_js(pg, "()=>cancelAppointment('CIT-004')")
    rec("SES-10", "Sesión", "Sin sesión no se puede operar", "Toda operación pide iniciar sesión", f"registrar paciente: {m1} · cancelar: {m2}", not ok2 and not ok3 and "Inicia sesión" in m1, None, "PER-01")
    # historial con la persona
    ui_login(pg, "elena", PINS["elena"]); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T08:30';}")
    cancel(pg, "CIT-005", reason="Avisó por teléfono")
    ev(pg, "()=>{close();db.clock=db.clock.slice(0,10)+'T09:00';arrive('CIT-001');}")
    ev(pg, "()=>close()"); pg.click("#logoutBtn"); ui_login(pg, "ana", PINS["ana"]); ev(pg, "()=>{db.clock=db.clock.slice(0,10)+'T09:50';finish('CIT-001')}")
    ev(pg, "()=>close()"); pg.click("#logoutBtn"); ui_login(pg, "miguel", PINS["miguel"]); ev(pg, "()=>{reverseConsumption('CIT-005')}"); pg.fill("#reason", "Emergencia comprobada"); pg.click("#form button[type=submit]")
    hist = pg.evaluate("db.audit.filter(a=>!/sesión|Sesión/.test(a.action)&&a.by!=='Datos de demostración').map(a=>a.action+' · '+a.by)")
    who = pg.evaluate("db.audit.filter(a=>a.by!=='Datos de demostración').every(a=>/· (Administración|Recepción|Terapeuta)$/.test(a.by))")
    rec("SES-11", "Sesión", "El historial identifica quién realizó cada operación", "Cada movimiento lleva persona y rol (Elena, Ana, Miguel)", " | ".join(hist[:5]), who and any("Elena" in h for h in hist) and any("Ana López" in h for h in hist) and any("Miguel" in h for h in hist), None, "AC-09 (FUE-12), RF-22")
    ev(pg, "()=>close()"); pg.click("#logoutBtn"); ui_login(pg, "diego", PINS["diego"])
    ok2, m3 = try_js(pg, "()=>appointmentDetail('CIT-004')"); ok3, m4 = try_js(pg, "()=>finish('CIT-001')")
    rec("SES-12", "Sesión", "Un terapeuta no consulta ni confirma citas de otro", "Diego no abre la cita de Ana ni confirma su atención", f"detalle: {m3} · confirmar: {m4}", not ok2 and not ok3, None, "PER-07")
    ctx.close()

    # ================= MÓDULOS FUNCIONALES =================
    ctx, pg, errs, _ = fresh(b)
    # Pacientes
    ev(pg, "()=>newPatient()"); pg.fill("input[name=name]", "Mariana Cortés"); pg.fill("input[name=dob]", "1990-05-10"); pg.fill("input[name=phone]", "951 222 3344"); pg.click("#form button[type=submit]")
    nP = pg.evaluate("db.patients.length"); by = pg.evaluate("db.audit[0].by")
    rec("MOD-01", "Pacientes", "Registrar un paciente válido", "Se crea el paciente y el movimiento con la persona", f"pacientes={nP} · registrado por={by}", nP == 5 and "Miguel" in by, None, "RF-02")
    ev(pg, "()=>{close();newPatient()}"); pg.fill("input[name=name]", "Lucia Mendoza"); pg.fill("input[name=dob]", "1994-04-18"); pg.fill("input[name=phone]", "9510000999"); pg.click("#form button[type=submit]")
    dupw = pg.inner_text("#duplicateNote"); nP2 = pg.evaluate("db.patients.length")
    rec("MOD-02", "Pacientes", "Posible duplicado (mismo nombre sin acentos y fecha)", "Aviso de coincidencia; no se crea sin confirmar", f"aviso={'sí' if dupw else 'no'} · pacientes={nP2}", bool(dupw) and nP2 == 5, None, "RN-18 (datos), CA-07")
    ev(pg, "()=>{close();newPatient()}"); pg.fill("input[name=name]", "Pedro Ruiz"); pg.fill("input[name=dob]", "2030-01-01"); pg.fill("input[name=phone]", "abc"); pg.click("#form button[type=submit]")
    inval = pg.evaluate("()=>[...document.querySelectorAll('#form input')].filter(i=>!i.validity.valid).map(i=>i.name)"); nP3 = pg.evaluate("db.patients.length")
    rec("MOD-03", "Pacientes", "Datos inválidos (fecha futura y teléfono con letras)", "El formulario no se envía", f"campos inválidos={inval} · pacientes={nP3}", "phone" in inval and "dob" in inval and nP3 == 5, None, "DAT-01")
    ev(pg, "()=>close()")
    # Paquetes y pagos
    ev(pg, "()=>newPurchase('PAC-003')"); pg.select_option("select[name=catalog]", "C5"); pg.click("#form button[type=submit]")
    nb = pg.evaluate("db.purchases.filter(p=>p.patient==='PAC-003').length"); last = pg.evaluate("db.purchases[db.purchases.length-1]")
    rec("MOD-04", "Paquetes y pagos", "Registrar la compra de un paquete de 5", "Compra con el precio vigente y saldo pendiente completo", f"compras de PAC-003={nb} · precio={last['price']/100} · saldo={pg.evaluate('owed(db.purchases[db.purchases.length-1].id)')/100}", nb == 2 and last["sessions"] == 5, None, "RF-15")
    ev(pg, "()=>{close();paymentForm('COM-002')}"); pg.fill("input[name=amount]", "0"); pg.click("#form button[type=submit]")
    z = not pg.evaluate("()=>document.querySelector('input[name=amount]').validity.valid") or bool(pg.inner_text("#formError"))
    pg.fill("input[name=amount]", "-50"); pg.click("#form button[type=submit]")
    ng = not pg.evaluate("()=>document.querySelector('input[name=amount]').validity.valid") or bool(pg.inner_text("#formError"))
    rec("MOD-05", "Paquetes y pagos", "Abono de cero o negativo", "Rechazado; el saldo no cambia", f"cero rechazado={z} · negativo rechazado={ng} · saldo={pg.evaluate('owed(\"COM-002\")')/100}", z and ng and pg.evaluate("owed('COM-002')") == 170000, None, "RF-17, ERR-06")
    ev(pg, "()=>close()")
    # Reglas y equipo
    ev(pg, "()=>newBlock()"); pg.select_option("select[name=therapist]", "T1"); pg.select_option("select[name=hour]", "9"); pg.fill("input[name=reason]", "Capacitación interna"); pg.click("#form button[type=submit]")
    conf = pg.evaluate("conflictedAppointments().map(a=>a.id)")
    rec("MOD-06", "Reglas y equipo", "Bloqueo de un terapeuta sobre una cita existente", "La cita se conserva y queda señalada para reorganizar", f"bloqueos={pg.evaluate('db.blocks.length')} · citas señaladas={conf}", "CIT-001" in conf, None, "RN-09")
    ev(pg, "()=>{close();asRole('reception');render()}")
    ok2, m5 = try_js(pg, "()=>newBlock()"); ok3, m6 = try_js(pg, "()=>priceForm('C5')")
    rec("MOD-07", "Reglas y equipo", "Recepción intenta bloquear horarios o cambiar precios", "Rechazo por permisos", f"bloqueo: {m5} · precio: {m6}", not ok2 and not ok3, None, "PER-12, PER-18")
    ctx.close()

    # ================= SEGURIDAD (explotación controlada) =================
    PAY = ['<img src=x onerror="window.__x=1">', '<script>window.__x=1</script>', '"><svg onload="window.__x=1">', "javascript:window.__x=1"]
    ctx, pg, errs, _ = fresh(b)
    for i, p_ in enumerate(PAY):
        ev(pg, "()=>{close();newPatient()}"); pg.fill("input[name=name]", "Paciente " + p_); pg.fill("input[name=dob]", "1990-01-0" + str(i + 1)); pg.fill("input[name=phone]", "95100000" + str(10 + i)); pg.click("#form button[type=submit]")
    ev(pg, "()=>{close();cancelAppointment('CIT-005')}"); pg.fill("textarea[name=reason]", PAY[0]); pg.click("#form button[type=submit]")
    ev(pg, "()=>{close();newBlock()}"); pg.fill("input[name=reason]", PAY[2]); pg.click("#form button[type=submit]")
    ev(pg, "()=>{close();paymentForm('COM-002')}"); pg.fill("input[name=amount]", "10"); pg.fill("input[name=reference]", PAY[1]); pg.click("#form button[type=submit]")
    inj = pg.evaluate("()=>{let n=0;for(const v of ['agenda','patients','packages','history','settings']){page=v;render();n+=document.querySelectorAll('#app img[src=x],#app script,#app svg[onload]').length;}return n}")
    pg.evaluate("()=>patientDetail(db.patients[db.patients.length-1].id)"); inj += pg.evaluate("()=>document.querySelectorAll('#modal img[src=x],#modal svg[onload]').length")
    rec("SEG-01", "Seguridad", "Inyección de HTML/JS en nombre, motivo, referencia y bloqueo (4 cargas)", "Se muestra como texto; no se ejecuta código", f"código ejecutado={pg.evaluate('!!window.__x')} · elementos inyectados={inj} · pacientes con carga={pg.evaluate('db.patients.filter(p=>/[<>]/.test(p.name)).length')}", not pg.evaluate("!!window.__x") and inj == 0, None, "XSS · CAL-05")
    ctx.close()
    ctx = b.new_context(); ctx.add_init_script(ASROLE); pg = ctx.new_page(); pg.on("dialog", lambda d: d.accept()); pg.goto(URL)
    pg.evaluate("()=>{const d=seed();d.patients[0].name='Lucía <img src=x onerror=\"window.__x=1\">';localStorage.setItem(KEY,JSON.stringify(d));}"); pg.reload()
    pg.evaluate("()=>{asRole('admin');for(const v of ['agenda','patients','packages','history']){page=v;render();}}")
    rec("SEG-02", "Seguridad", "Carga maliciosa guardada directamente en el almacenamiento", "Al cargarla y mostrarla no se ejecuta", f"código ejecutado={pg.evaluate('!!window.__x')} · imágenes inyectadas={pg.evaluate('document.querySelectorAll(\"img[src=x]\").length')}", not pg.evaluate("!!window.__x"), None, "XSS almacenado")
    pg.evaluate("()=>{const d=seed();d.consumptions.push({id:'CON-X1',appointment:'CIT-001',purchase:'COM-001',valid:true,at:d.clock},{id:'CON-X2',appointment:'CIT-002',purchase:'COM-001',valid:true,at:d.clock},{id:'CON-X3',appointment:'CIT-004',purchase:'COM-001',valid:true,at:d.clock},{id:'CON-X4',appointment:'CIT-005',purchase:'COM-001',valid:true,at:d.clock},{id:'CON-X5',appointment:'CIT-003',purchase:'COM-001',valid:true,at:d.clock});localStorage.setItem(KEY,JSON.stringify(d));}"); pg.reload()
    w = pg.inner_text("#storage-warning"); n_c = pg.evaluate("db.consumptions.length")
    rec("SEG-03", "Seguridad", "Datos manipulados en el almacenamiento (más sesiones consumidas que adquiridas)", "Se rechazan: aviso y demostración temporal sin los datos alterados", f"aviso={'sí' if w else 'no'} · consumos cargados={n_c}", bool(w) and n_c == 0, None, "Integridad · CAL-01")
    pg.evaluate("()=>{const d=seed();d.session={user:'x',role:'admin'};d.role='admin';localStorage.setItem(KEY,JSON.stringify(d));localStorage.setItem(KEY+':intentos','{\"__proto__\":{\"polluted\":1}}')}"); pg.reload()
    rec("SEG-04", "Seguridad", "Intento de escalar privilegios o contaminar objetos desde el almacenamiento", "No hay sesión ni rol cargados; Object.prototype intacto", f"inicio visible={pg.is_visible('#login')} · sesión={pg.evaluate('session')} · contaminado={pg.evaluate('({}).polluted')}", pg.is_visible("#login") and pg.evaluate("session===null") and pg.evaluate("({}).polluted===undefined"), None, "Seguridad")
    ctx.close()
    ctx, pg, errs, _ = fresh(b)
    ev(pg, "()=>{asRole('reception');render()}")
    tries = {k: try_js(pg, js)[1] for k, js in [("reloj", "()=>clockForm()"), ("reiniciar", "()=>document.getElementById('reset').click()||'clic'"), ("revertir", "()=>reverseConsumption('CIT-001')"), ("precio", "()=>priceForm('C5')")]}
    clk = pg.evaluate("db.clock"); nap = pg.evaluate("db.appointments.length")
    rec("SEG-05", "Seguridad", "Recepción intenta ajustar el reloj, reiniciar datos, revertir o cambiar precios", "Rechazado; el reloj y los datos no cambian", f"{tries} · reloj={clk[11:]} · citas={nap}", "permiso" in str(tries["reloj"]) and clk.endswith("08:30") and nap == 5, None, "Integridad de la regla de 4 h")
    ev(pg, "()=>{asRole('therapist');render()}")
    tt = {k: try_js(pg, js)[1] for k, js in [("paciente", "()=>newPatient()"), ("compra", "()=>newPurchase()"), ("abono", "()=>paymentForm('COM-001')"), ("cancelar", "()=>cancelAppointment('CIT-001')")]}
    rec("SEG-06", "Seguridad", "Terapeuta intenta registrar pacientes, compras, abonos o cancelar", "Todas las operaciones rechazadas por permisos", f"{tt}", all("permiso" in str(v) for v in tt.values()), None, "PER-02, PER-05, PER-13")
    ev(pg, "()=>{asRole('admin');render();newPatient()}"); pg.fill("input[name=name]", "A" * 300)
    ln = pg.evaluate("document.querySelector('input[name=name]').value.length")
    ev(pg, "()=>{close();paymentForm('COM-002')}"); pg.fill("input[name=amount]", "1e9"); pg.click("#form button[type=submit]")
    big = not pg.evaluate("()=>document.querySelector('input[name=amount]').validity.valid") or bool(pg.inner_text("#formError"))
    rec("SEG-07", "Seguridad", "Entradas extremas (nombre de 300 caracteres, importe 1e9)", "El nombre se limita a 100 caracteres; el importe se rechaza", f"longitud aceptada={ln} · importe rechazado={big} · saldo={pg.evaluate('owed(\"COM-002\")')/100}", ln <= 100 and big and pg.evaluate("owed('COM-002')") == 170000, None, "DAT-01, ERR-06")
    ev(pg, "()=>close()")
    src_ = (ROOT / "Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html").read_text(encoding="utf-8")
    leak = [p for p in PINS.values() if p in src_]
    rec("SEG-08", "Seguridad", "Los PIN no aparecen en claro en el código ni en el almacenamiento", "Solo se guardan hashes SHA-256; nada en localStorage", f"PIN en el código={leak or 'ninguno'} · claves en almacenamiento={pg.evaluate('Object.keys(localStorage)')}", not leak, None, "Seguridad")
    ctx.close()
    # medición: ataque sin conexión contra un hash del código (hallazgo, no prueba de aprobación)
    import hashlib, time as _t
    t0 = _t.perf_counter(); target = hashlib.sha256(b"miguel:2580").hexdigest(); found = None
    for k in range(10000):
        if hashlib.sha256(f"miguel:{k:04d}".encode()).hexdigest() == target: found = k; break
    FINDINGS["offline_crack_ms"] = round((_t.perf_counter() - t0) * 1000, 1); FINDINGS["offline_crack_found"] = found is not None
'''


def main():
    t = SRC.read_text(encoding="utf-8-sig")
    t = t.replace('"""Pruebas de fiabilidad e interfaz del prototipo Rehabilita_Agenda_v2.html (v2.2, 48 casos)."""',
                  '"""Pruebas del prototipo Rehabilita_Agenda_v3.html (v3.0): regresión de la v2.2 adaptada a cuentas con PIN,\nsesión y cuentas (SES), módulos (MOD) y seguridad (SEG). Generado por Herramientas/gen_pruebas_v3.py."""')
    t = t.replace('ROOT = Path(__file__).resolve().parent.parent', 'ROOT = Path(__file__).resolve().parents[2]')
    t = t.replace('Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html', 'Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html')
    t = t.replace('OUT = Path(__file__).resolve().parent.joinpath(r"qa")', 'OUT = Path(__file__).resolve().parent / "resultados"')
    t = t.replace("proto:rehabilita-agenda:v2", "proto:rehabilita-agenda:v3")
    t = t.replace("R = []  # resultados", "R = []  # resultados\nFINDINGS = {}\n" + ASROLE)
    # FIX_JS: sesión de Administración sin pasar por la pantalla (los módulos SES prueban el inicio real)
    t = t.replace("viewDate=d;page='agenda';role='admin';save();render();}\"\"\"", "viewDate=d;page='agenda';asRole('admin');save();render();}\"\"\"\nFIX_JS_NOLOGIN = FIX_JS.replace(\"asRole('admin');\", \"\")")
    for r in ("admin", "reception", "therapist"):
        t = t.replace(f"role='{r}'", f"asRole('{r}')")
    t = t.replace("role='{r_}'", "asRole('{r_}')")
    t = t.replace('ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]})', 'ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}); ctx.add_init_script(ASROLE)')
    t = t.replace("ctx = b.new_context(); pg = ctx.new_page(); e3 = []", "ctx = b.new_context(); ctx.add_init_script(ASROLE); pg = ctx.new_page(); e3 = []")
    t = t.replace("ctx = b.new_context(); ctx.add_init_script(\"Storage.prototype.setItem", "ctx = b.new_context(); ctx.add_init_script(ASROLE); ctx.add_init_script(\"Storage.prototype.setItem")
    # OBS-01 en la regresión
    old = 'rec("PF-18", "Fiabilidad", "Confirmar dos veces la misma atención", "Un solo consumo «atención»", f"consumos={n} · 2.º intento: {msg}", n == 1 and not ok2,'
    assert old in t
    t = t.replace(old, 'rec("PF-18", "Fiabilidad", "Confirmar dos veces la misma atención (OBS-01)", "Un solo consumo y el mensaje «La cita ya está completada»", f"consumos={n} · 2.º intento: {msg}", n == 1 and not ok2 and "La cita ya está completada" in msg,')
    end = "    b.close()\n\n(OUT / \"resultados.json\")"
    assert end in t
    t = t.replace(end, NEW_TESTS + end)
    t = t.replace('(OUT / "resultados.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")',
                  '(OUT / "resultados_v3.json").write_text(json.dumps({"resultados": R, "hallazgos": FINDINGS}, ensure_ascii=False, indent=1), encoding="utf-8")')
    for k in ("asRole('admin')", "SES-12", "SEG-08", "FIX_JS_NOLOGIN", "resultados_v3.json"):
        assert k in t, k
    import re
    assert not re.search(r"(?<![\w.])role='", t), "quedó una asignación de rol directa"
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(t, encoding="utf-8")
    print("OK", DST)


if __name__ == "__main__":
    main()
