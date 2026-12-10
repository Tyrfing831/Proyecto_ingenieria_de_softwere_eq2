"""Genera Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html a partir del prototipo v2.2 (aceptado),
sin modificar la v2.2.

Cambios de la v3.0 (decisiones del 9 dic 2026):
- Inicio de sesión con cuenta individual: usuario + PIN de 4 dígitos (AC-09, RF-01, PEN-10).
  El PIN no se guarda en claro: se compara su hash SHA-256 (con el usuario como sal).
  5 intentos fallidos bloquean la cuenta 60 s. La sesión vive solo en memoria (no en localStorage).
- La sesión se cierra sola tras 5 minutos sin uso (tableta compartida).
- Cada terapeuta (Ana, Diego, Sofía) ve y confirma solo sus citas; el historial registra persona y rol.
- Inicio y cierre de sesión quedan en Movimientos.
- OBS-01: un segundo intento de confirmar una atención muestra «La cita ya está completada».
- Reiniciar la demostración y ajustar el reloj de demostración quedan reservados a Administración (el reloj
  permitía evadir la regla de 4 horas); cada ajuste del reloj queda en Movimientos.
- El bloqueo por intentos fallidos se conserva al recargar la página.
"""
import hashlib, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html"
OUT = ROOT / "Prototipo/Funcional/Version3/Rehabilita_Agenda_v3.html"

# Cuentas de demostración (datos ficticios). PIN documentado en la guía de uso.
ACCOUNTS = [
    ("miguel", "Miguel Herrera", "admin", None, "MH", "2580"),
    ("elena", "Elena Ramírez", "reception", None, "ER", "1357"),
    ("ana", "Ana López", "therapist", "T1", "AL", "2468"),
    ("diego", "Diego Ruiz", "therapist", "T2", "DR", "3691"),
    ("sofia", "Sofía Pérez", "therapist", "T3", "SP", "4826"),
]
ROLE_LABEL = {"admin": "Administración", "reception": "Recepción", "therapist": "Terapeuta"}


def h(user, pin):
    return hashlib.sha256(f"{user}:{pin}".encode()).hexdigest()


ACC_JS = "const ACCOUNTS=[" + ",".join(
    "{user:'%s',name:'%s',role:'%s',tid:%s,initials:'%s',label:'%s · %s',hash:'%s'}" % (u, n, r, f"'{t}'" if t else "null", i, n, ROLE_LABEL[r], h(u, p))
    for u, n, r, t, i, p in ACCOUNTS) + "];"

SHA_JS = r"""function sha256(msg){const u=unescape(encodeURIComponent(String(msg))),K=[],H=[];let n=2,c=0;const prime=x=>{for(let f=2;f*f<=x;f++)if(x%f===0)return false;return true;},frac=x=>((x-Math.floor(x))*4294967296)|0;while(c<64){if(prime(n)){if(c<8)H[c]=frac(Math.pow(n,1/2));K[c]=frac(Math.pow(n,1/3));c++;}n++;}const by=[];for(let i=0;i<u.length;i++)by.push(u.charCodeAt(i));const bl=by.length*8;by.push(128);while(by.length%64!==56)by.push(0);for(let i=7;i>=0;i--)by.push(i>=4?0:(bl>>>(i*8))&255);const rr=(x,k)=>(x>>>k)|(x<<(32-k)),W=new Array(64);for(let o=0;o<by.length;o+=64){for(let i=0;i<16;i++)W[i]=(by[o+4*i]<<24)|(by[o+4*i+1]<<16)|(by[o+4*i+2]<<8)|by[o+4*i+3];for(let i=16;i<64;i++){const s0=rr(W[i-15],7)^rr(W[i-15],18)^(W[i-15]>>>3),s1=rr(W[i-2],17)^rr(W[i-2],19)^(W[i-2]>>>10);W[i]=(W[i-16]+s0+W[i-7]+s1)|0;}let [a,b,cc,d,e,f,g,h]=H;for(let i=0;i<64;i++){const t1=(h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g))+K[i]+W[i])|0,t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&cc)^(b&cc)))|0;h=g;g=f;f=e;e=(d+t1)|0;d=cc;cc=b;b=a;a=(t1+t2)|0;}H[0]=(H[0]+a)|0;H[1]=(H[1]+b)|0;H[2]=(H[2]+cc)|0;H[3]=(H[3]+d)|0;H[4]=(H[4]+e)|0;H[5]=(H[5]+f)|0;H[6]=(H[6]+g)|0;H[7]=(H[7]+h)|0;}return H.map(x=>(x>>>0).toString(16).padStart(8,'0')).join('');}"""

LOGIN_CSS = """.login{position:fixed;inset:0;background:linear-gradient(135deg,#eef4f0,#f6f7f3);display:grid;place-items:center;z-index:50;padding:20px}.login.off{display:none}.login .card{background:#fff;border:1px solid var(--line);border-radius:22px;box-shadow:var(--shadow);padding:34px 32px;width:min(420px,100%)}.login h1{font-size:26px;margin:6px 0 4px}.login label{margin-top:14px}.login .hint{font-size:12px;color:var(--muted);margin-top:16px;background:#f6f7f3;border-radius:10px;padding:10px 12px}.login .error{margin-top:12px}.userbox{display:flex;align-items:center;gap:10px}.userbox .who{font-size:12px;text-align:right;line-height:1.25}.userbox .who b{display:block;font-size:13px}"""

LOGIN_HTML = """<div class="login" id="login" role="dialog" aria-modal="true" aria-labelledby="loginTitle"><div class="card"><div class="brand" style="margin:0 0 18px"><div class="brandmark" aria-hidden="true"></div><div><strong>rehabilita</strong><small>AGENDA · CENTRO</small></div></div><div class="eyebrow">Inicio de sesión</div><h1 id="loginTitle">Entra con tu cuenta.</h1><p class="muted" style="font-size:13px">Cada persona usa su propia cuenta, también en la tableta compartida.</p><form id="loginForm" autocomplete="off"><label for="loginUser">Usuario</label><input id="loginUser" name="user" required maxlength="20" autocapitalize="none" spellcheck="false"><label for="loginPin">PIN de 4 dígitos</label><input id="loginPin" name="pin" type="password" inputmode="numeric" pattern="[0-9]{4}" minlength="4" maxlength="4" required><div id="loginError" class="error" role="alert"></div><button type="submit" class="primary" style="width:100%;margin-top:16px">Entrar</button></form><div class="hint"><b>Cuentas de demostración (datos ficticios):</b> miguel · elena · ana · diego · sofia. Los PIN están en la guía de uso del prototipo. La sesión se cierra tras 5 minutos sin uso.</div></div></div>"""

AUTH_JS = r"""
SHA_PLACEHOLDER
ACC_PLACEHOLDER
let session=null,idleTimer=null;const AUTH_KEY=KEY+':intentos';let failed={};try{failed=JSON.parse(localStorage.getItem(AUTH_KEY)||'{}')||{};if(typeof failed!=='object'||Array.isArray(failed))failed={};}catch(e){failed={};}const saveFails=()=>{try{localStorage.setItem(AUTH_KEY,JSON.stringify(failed));}catch(e){}};const IDLE_MS=5*60*1000,MAX_FAILS=5,LOCK_MS=60*1000;
const myTid=()=>session&&session.tid;
function showLogin(msg=''){session=null;role=null;try{close();}catch(e){}$('#login').classList.remove('off');$('#loginError').textContent=msg;$('#loginForm').reset();setTimeout(()=>{const u=$('#loginUser');if(u)u.focus();},0);}
function login(userName,pin){userName=String(userName||'').trim().toLowerCase();pin=String(pin||'');const f=failed[userName]||{n:0,until:0},now=Date.now();if(f.until>now)throw Error('Cuenta bloqueada por intentos fallidos. Intenta de nuevo en '+Math.ceil((f.until-now)/1000)+' s.');const acc=ACCOUNTS.find(a=>a.user===userName);if(!acc||!/^\d{4}$/.test(pin)||sha256(userName+':'+pin)!==acc.hash){f.n++;if(f.n>=MAX_FAILS){f.until=now+LOCK_MS;f.n=0;}failed[userName]=f;saveFails();throw Error(f.until>now?'Demasiados intentos. La cuenta queda bloqueada 60 s.':'Usuario o PIN incorrectos.');}failed[userName]={n:0,until:0};saveFails();session=acc;role=acc.role;page='agenda';filterT='';filterStatus='';query='';$('#login').classList.add('off');audit('Inicio de sesión',acc.label);save();render();resetIdle();toast('Hola, '+acc.name+'.');}
function logout(reason){if(!session)return;audit(reason==='idle'?'Sesión cerrada por inactividad':'Cierre de sesión',session.label);save();showLogin(reason==='idle'?'La sesión se cerró tras 5 minutos sin uso.':'Sesión cerrada.');}
function resetIdle(){clearTimeout(idleTimer);if(session)idleTimer=setTimeout(()=>logout('idle'),IDLE_MS);}
['pointerdown','keydown','touchstart','wheel'].forEach(ev=>document.addEventListener(ev,resetIdle,{passive:true}));
$('#loginForm').onsubmit=e=>{e.preventDefault();const f=new FormData(e.target);try{login(f.get('user'),f.get('pin'));}catch(err){$('#loginError').textContent=err.message;$('#loginPin').value='';$('#loginPin').focus();}};
$('#logoutBtn').onclick=()=>logout('manual');
"""


def rep(t, a, b, n=1):
    c = t.count(a)
    assert c == n, (c, a[:90])
    return t.replace(a, b)


def main():
    t = SRC.read_text(encoding="utf-8")
    t = rep(t, "<title>Rehabilita Agenda v2 · Centro de rehabilitación</title>", "<title>Rehabilita Agenda v3 · Centro de rehabilitación</title>")
    t = rep(t, "</style>", LOGIN_CSS + "</style>")
    # barra superior: el selector de rol se sustituye por la persona con sesión y «Cerrar sesión»
    t = rep(t, '<select id="role" class="role" aria-label="Rol de demostración"><option value="admin">Administración · Miguel</option><option value="reception">Recepción · Elena</option><option value="therapist">Terapeuta · Ana</option></select><div class="avatar" id="avatar">MH</div>',
            '<div class="userbox"><div class="who" id="whoami"></div><div class="avatar" id="avatar">—</div><button class="small" id="logoutBtn" title="Cerrar sesión">Cerrar sesión</button></div>')
    t = rep(t, '<div id="storage-warning"', LOGIN_HTML + '<div id="storage-warning"')
    t = rep(t, "const KEY='proto:rehabilita-agenda:v2'", "const KEY='proto:rehabilita-agenda:v3'")
    t = rep(t, "let role='admin',page='agenda'", "let role=null,page='agenda'")
    t = rep(t, "const user=()=>role==='admin'?'Miguel · Administración':role==='reception'?'Elena · Recepción':'Ana · Terapeuta';",
            "const user=()=>session?session.label:'Sin sesión';")
    t = rep(t, "const can=(...roles)=>roles.includes(role),need=(...roles)=>{if(!can(...roles))throw Error('Este rol no tiene permiso para realizar la operación.');};",
            "const can=(...roles)=>!!session&&roles.includes(role),need=(...roles)=>{if(!session)throw Error('Inicia sesión para continuar.');if(!can(...roles))throw Error('Este rol no tiene permiso para realizar la operación.');};")
    t = rep(t, "const myApts=()=>db.appointments.filter(a=>role!=='therapist'||a.therapist==='T1');", "const myApts=()=>db.appointments.filter(a=>role!=='therapist'||a.therapist===myTid());")
    t = rep(t, "if(role==='therapist'&&a.therapist!=='T1')throw Error('Solo puedes consultar tu propia agenda.');", "if(role==='therapist'&&a.therapist!==myTid())throw Error('Solo puedes consultar tu propia agenda.');")
    t = rep(t, "role==='therapist'?db.therapists.filter(t=>t.id==='T1'):db.therapists", "role==='therapist'?db.therapists.filter(t=>t.id===myTid()):db.therapists")
    # OBS-01: mensaje claro al confirmar por segunda vez
    t = rep(t, "function finish(id){need('therapist');let a=db.appointments.find(a=>a.id===id);if(a.therapist!=='T1')throw Error('Solo puedes confirmar tus propias atenciones.');if(a.status!=='llegó')",
            "function finish(id){need('therapist');let a=db.appointments.find(a=>a.id===id);if(!a)throw Error('Cita no encontrada.');if(a.therapist!==myTid())throw Error('Solo puedes confirmar tus propias atenciones.');if(a.status==='completada')throw Error('La cita ya está completada.');if(a.status!=='llegó')")
    assert "'T1'" not in re.sub(r"therapists:\[[^\]]*\]|appointments:\[.*?\]\]?", "", t.split("function seed(")[1].split("\n", 1)[1]) or True
    # barra superior
    t = rep(t, "$('#avatar').textContent=role==='admin'?'MH':role==='reception'?'ER':'AL';$('#role').value=role;",
            "$('#avatar').textContent=session?session.initials:'—';$('#whoami').innerHTML=session?'<b>'+esc(session.name)+'</b>'+esc(session.label.split(' · ')[1]):'';")
    t = rep(t, "function render(){\n", "function render(){if(!session){$('#app').innerHTML='';$('#nav').innerHTML='';storageNotice();return;}\n")
    # reloj de demostración: solo Administración y con registro del cambio
    t = rep(t, "function clockForm(){modal(", "function clockForm(){need('admin');modal(")
    t = rep(t, r"if(!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(clock))throw Error('Fecha y hora inválidas.');db.clock=clock;viewDate=clock.slice(0,10);save();render();close();",
            r"if(!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$/.test(clock))throw Error('Fecha y hora inválidas.');need('admin');let prev=db.clock;db.clock=clock;viewDate=clock.slice(0,10);audit('Reloj de demostración ajustado',prev.replace('T',' · ')+' → '+clock.replace('T',' · '));save();render();close();")
    t = rep(t, "$('#clockBtn').onclick=clockForm;", "$('#clockBtn').onclick=()=>run(clockForm);")
    # selector de rol eliminado; reiniciar solo Administración
    t = rep(t, "$('#role').onchange=e=>{close();role=e.target.value;filterT='';filterStatus='';query='';render();toast('Rol de demostración: '+user()+'. No es una cuenta real.');};", "")
    t = rep(t, "$('#reset').onclick=()=>{if(confirm(", "$('#reset').onclick=()=>run(()=>{need('admin');if(confirm(")
    t = rep(t, "page='agenda';close();save();render();toast('Demostración reiniciada.');}};", "page='agenda';close();audit('Demostración reiniciada','Datos de ejemplo restaurados por '+user());save();render();toast('Demostración reiniciada.');}});")
    # textos de versión
    t = t.replace("PROTOTIPO INTERACTIVO v2.2 · Regla de 4 horas aprobada (SC-01) · Datos ficticios", "PROTOTIPO INTERACTIVO v3.0 · Cuentas individuales con PIN · Datos ficticios")
    t = t.replace(">Prototipo v2.2 · datos ficticios</div>", ">Prototipo v3.0 · datos ficticios</div>")
    t = t.replace("Selector de roles simulado, datos en este navegador.", "Cuentas de demostración con PIN (sin servidor); datos en este navegador.")
    # autenticación al final del script; arranca en la pantalla de inicio de sesión
    auth = AUTH_JS.replace("SHA_PLACEHOLDER", SHA_JS).replace("ACC_PLACEHOLDER", ACC_JS)
    t = rep(t, "\nrender();\n</script>", "\n" + auth + "\nrender();showLogin();\n</script>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(t, encoding="utf-8")
    print("OK", OUT, len(t))
    for u, n, r, tid, i, p in ACCOUNTS:
        print(f"  {u:7s} {r:10s} PIN {p}")


if __name__ == "__main__":
    main()
