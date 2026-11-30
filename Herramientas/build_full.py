"""502-B v2 completo (100-120 pp.) con índice dinámico, SRS integrado y anexo de cambios."""
import re, pymupdf
from build_doc import *
from build_cambios import cambios_doc
import build_validar as BV

IM = lambda n: IMG / f"diag_{n}.png"
EXTRA = """
body{font-size:10.2pt;line-height:1.45}
table{font-size:9.2pt}
h2{font-size:15pt}
.brk{break-before:page}
h2 .up{float:right;font-size:8pt;font-weight:600;color:#0e4c9a;text-decoration:none;border:1px solid #c7d5ea;border-radius:3px;padding:1px 6px;margin-top:4px}
.mk{font-size:1px;color:#fff;letter-spacing:0}
.cv{break-before:page;height:236mm;overflow:hidden;background:#0b0f17;color:#fff;padding:16mm 14mm;border-left:8mm solid #0e4c9a;display:flex;flex-direction:column}
.cv .n{font-size:90pt;font-weight:800;color:#2a6dd0;line-height:1}
.cv h1{color:#fff;font-size:30pt;margin:2mm 0 4mm}
.cv p{color:#b9c4d6;font-size:11pt;max-width:120mm}
.cv .lst{margin-top:auto;border:1px solid #23436f;border-radius:6px;padding:8px 12px;background:#0f1724}
.cv .lst b{color:#4d8de6;font-size:8pt;letter-spacing:1px}
.cv .lst a{display:flex;justify-content:space-between;gap:8px;color:#dfe6f2;text-decoration:none;border-bottom:1px solid #1c2a40;padding:3px 0;font-size:9.3pt}
.cv .lst .g{display:grid;grid-template-columns:1fr 1fr;column-gap:10mm;margin-top:4px}
.cv .lst .g.one{grid-template-columns:1fr}
.cv .mk{color:#0b0f17}
.toc a{color:#14202b;text-decoration:none;display:flex;justify-content:space-between;gap:6px}
.toc .l1{font-weight:700;color:#0e4c9a;margin-top:5px;font-size:9.8pt;break-after:avoid}
.toc .l2{padding-left:10px;font-size:8.5pt;line-height:1.32;border-bottom:1px dotted #c7d5ea}
.toc .pg{font-weight:700;color:#0e4c9a;min-width:24px;text-align:right}
.toc{columns:2;column-gap:9mm}
.toc a{break-inside:avoid}
figure img{max-height:165mm}
.flow{margin-top:7mm}
h2{break-after:avoid;page-break-after:avoid}
h2+*,h3+*{break-before:avoid}
figure{break-inside:avoid}
.qa{break-inside:avoid}
p,li{orphans:3;widows:3}
.note{break-inside:avoid}
ul{break-inside:avoid}
table{break-inside:avoid}
table.kv{break-inside:avoid}
"""

class Doc:
    def __init__(s): s.secs = []; s.n = 0
    def sec(s, num, title, sub):
        s.secs.append({"num": num, "title": title, "sub": sub, "items": [], "id": f"sec{len(s.secs)}"}); return s
    def add(s, title, html, brk=True):
        s.n += 1; s.secs[-1]["items"].append({"id": f"s{s.n}", "title": title, "html": html, "brk": brk}); return s

def qa(t, q, a):
    return f'<div class="qa"><div class="q"><span class="h">{t}</span><br><b>Pregunta · Luis Angel Sánchez Aguilar:</b> {q}</div><div class="a"><b>Respuesta · Cliente (Mario A. Moreno Rocha, como Miguel Herrera):</b> {a}</div></div>'

def build():
    D = Doc()
    # ---------------- PRESENTACIÓN ----------------
    D.sec("", "Presentación", "Resumen del proyecto, introducción, equipo y guía de lectura.")
    pres = presentacion()
    parts = re.split(r'<h2>', pres.replace('<div class="sec"><h1>Presentación</h1>', '').rsplit('</div>', 1)[0])
    for p_ in parts[1:]:
        t, h = p_.split('</h2>', 1); D.add(t, h, not t.startswith('Introducción'))
    # ---------------- 01 ----------------
    D.sec("01", "Evidencia de entrevistas en Slack", "Preguntas del equipo, respuestas del cliente, acuerdos, pendientes, la solicitud de cambio SC-01 con su respuesta y la aceptación formal del cliente.")
    ev = evidencia()
    def grab(tag_from, tag_to=None):
        i = ev.index(tag_from); j = ev.index(tag_to, i + 1) if tag_to else len(ev)
        return ev[i:j]
    s11 = grab('<h2>1.1', '<h2>1.2')
    p_ = s11.split('</h2>', 1)[1]
    intro, tab = p_.split('<table', 1)
    D.add("1.1 Contexto, participantes y referencias", intro + kv([["Canal", "Slack, espacio 502_B_2 (fihl.slack.com)"], ["Entrevistador", "Luis Angel Sánchez Aguilar, líder del equipo 2"], ["Cliente simulado", "Mario A. Moreno Rocha, como Miguel Herrera (perfil complaciente)"], ["Planteamiento", "31 oct 2026, 21:55"], ["Preguntas", "3 nov 2026, 01:59 (P01 a P20)"], ["Respuestas", "3 nov 2026, 07:04"], ["Solicitud de cambio", "SC-01, posterior a la minuta 0.3 (FUE-07)"], ["Aceptación formal", "30 nov 2026 · respuesta al informe rápido v2 (FUE-08)"]]))
    D.add("1.1 Fuentes", '<table' + tab + note("Los enlaces son las referencias originales. Las respuestas se transcriben del texto compartido. Las preguntas complementarias (1.4) no forman parte de la entrevista realizada."), False)
    D.add("1.2 Preguntas realizadas y respuestas del cliente", "<p>Las siguientes páginas reproducen cada pregunta de FUE-02 con su respuesta de FUE-03, sin cambios. Las marcadas como sustituidas se actualizan con SC-01 (1.9).</p>" + table(["Bloque", "Temas"], [["P01–P04", "Operación actual · Datos del paciente · Registro de citas · Asignación de terapeuta"], ["P05–P08", "Duración · Horarios y ausencias · Capacidad · Condiciones de reserva"], ["P09–P12", "Cancelaciones y retrasos · Cancelación del centro · Paquetes y precios · Vigencia"], ["P13–P16", "Descuento de sesiones · Varios paquetes · Sesiones y adeudos · Pagos y abonos"], ["P17–P20", "Precios y correcciones · Consultas diarias · Dispositivos · Internet"]]))
    for k in range(0, 20, 3):
        grp = P_QA[k:k + 3]
        D.add(f"1.2 Preguntas y respuestas · P{k+1:02d}–P{k+len(grp):02d}", "".join(qa(*x) for x in grp))
    D.add("Cierre de la entrevista del cliente", qa("Cierre · FUE-03", "—", "«¡Muchas gracias! Me parecen bien estas reglas para preparar el prototipo. Inclúyanlas en la minuta y señalen cualquier dependencia o dificultad que yo esté pasando por alto; con gusto revisamos su propuesta.»") + note("<b>Alcance de esta aceptación.</b> Acepta las reglas para preparar el prototipo; no aprueba la minuta, el SRS ni el software (PEN-01). Tras revisar la minuta 0.3, el cliente pidió el cambio SC-01."), False)
    for a, b_, t in [('<h2>1.3', '<h2>1.4', "1.3 Aclaraciones y acuerdos obtenidos"), ('<h2>1.4', '<h2>1.5', "1.4 Preguntas complementarias")]:
        D.add(t, grab(a, b_).split('</h2>', 1)[1])
    D.add("1.4 Preguntas ya cubiertas y descartadas", "<h3>Preguntas ya cubiertas</h3><p>Se retiraron como repeticiones las relativas a problemas actuales, canales de solicitud, usuarios, dispositivos, internet, prioridades automáticas, precios, consultas diarias y acceso de pacientes (P01 a P03, P08, P17 a P20).</p><h3>Descartadas como independientes</h3><p>Wi-Fi abierta o cerrada, aumento del precio comercial y prórroga del cliente. La conectividad se cubre en P20; el calendario académico corresponde al docente.</p>", True)
    s15 = grab('<h2>1.5', '<h2>1.6').split('</h2>', 1)[1]
    t1 = s15.index('<table'); t2 = s15.index('<table', t1 + 5); nt = s15.index('<div class="note', t2)
    D.add("1.5 Reglas de agenda y paquetes de sesiones", "<p>Atiende el requisito particular del Equipo II: definir las reglas de agenda y paquetes de sesiones. Complementa 5.4 y 5.5 de la minuta.</p>" + fig(IM(34), "Un bloque de una hora: 50 min de atención + 10 de preparación (RA-01).") + fig(IM(35), "Capacidad simultánea: 3 terapeutas, 2 espacios → máximo 2 pacientes (RA-03)."))
    D.add("1.5 Reglas de agenda (RA-01 a RA-10)", s15[t1:t2])
    D.add("1.5 Reglas de paquetes (RP-01 a RP-08) y relaciones derivadas", s15[t2:nt] + table(["Relación", "Expresión"], [["Sesiones restantes", "adquiridas − utilizadas"], ["Sesiones libres para reservar", "adquiridas − utilizadas − comprometidas"], ["Saldo monetario por compra", "precio acordado − pagos válidos"], {"cls": "new", "cells": ["Efecto de una cancelación tardía o inasistencia (paquete)", "utilizadas +1 · comprometidas −1 · libres sin cambio"]}]) + s15[nt:])
    D.add("1.6 Consecuencias para el cliente y revisión del prototipo", "<p>El prototipo implementa los escenarios; el cliente los revisó con el informe v2 y aprobó las reglas (FUE-08, 1.11).</p>" + fig(IM(39), "CE-03 · Reservar no consume: compra de 5 sesiones, 2 utilizadas y 2 citas pendientes."))
    D.add("1.6 Escenarios CE-01 a CE-12", grab('<h2>1.6', '<h2>1.7').split('</h2>', 1)[1])
    s17 = grab('<h2>1.7', '<h2>1.8').split('</h2>', 1)[1]
    D.add("1.7 Pendientes y revisión de coherencia", s17)
    D.add("1.7 Revisión de coherencia entre secciones", "<ul><li>Consultas y reglas coinciden con 5.1, 5.4 y 5.5 de la minuta 0.4.</li><li>Roles apoyados en P18, P19 y SC-01; matriz de permisos actualizada (PER-09, PER-21).</li><li>La ausencia de modo sin conexión se mantiene (5.7).</li><li>Prioridades de 5.3 siguen siendo propuestas del equipo.</li><li><b>SC-01 sustituye</b> la parte de P09 y P13 sobre «sin penalización»: se actualizaron RA-06, RA-07, RP-05, RN-06, RN-07, RN-13, AC-04, 1.2 del SRS (alcance) y 2.6 (versiones).</li><li>Plan comercial y metas de calidad no se atribuyen al cliente.</li></ul>", False)
    D.add("1.8 Capturas · espacio y planteamiento", fig(IMG / "p44_1.png", "Figura 1. Espacio de Slack 502_B_2.", "45%") + fig(IMG / "p44_0.png", "Figura 2. Planteamiento inicial (FUE-01), 31 oct 2026, 21:55."))
    D.add("1.8 Capturas · preguntas del equipo", fig(IMG / "p45_0.png", "Figura 3. Preguntas (FUE-02), parte 1.") + fig(IMG / "p46_0.png", "Figura 4. Preguntas (FUE-02), parte 2."))
    s19 = grab('<h2>1.9', '<h2>1.10').split('</h2>', 1)[1]
    q1, rest = s19.split('<table', 1)
    D.add("1.9 Solicitud de cambio SC-01 (FUE-07)", q1)
    D.add("1.9 Cómo se atiende cada punto de la solicitud", '<table' + rest, False)
    ans = answer_block()
    a1, a2 = ans.split('<h3>2.'); a2, a3 = a2.split('<h3>3.')
    D.add("1.10 Respuesta · ¿Es viable la regla de 4 horas?", a1)
    D.add("1.10 Respuesta · Qué verá recepción en cada caso", '<h3>2.' + a2 + fig(V / "15_exactamente_4h.png", "Ejemplo pedido: aviso exactamente 4 horas antes (cita 14:00, aviso 10:00).", "48%"))
    D.add("1.10 Respuesta · Impacto en la entrega", '<h3>3.' + a3)
    D.add("1.10 Respuesta · RF-24 y su relación con el cambio", rf24_block())
    BV.items_aceptacion(D)
    # ---------------- 02 SRS ----------------
    D.sec("02", "SRS · Especificación de requisitos 0.4", "Documento SRS integrado en este documento unificado (plantilla IEEE 830 adaptada del docente). Incluye la regla de 4 horas (SC-01).")
    sr = srs()
    hs = [m.start() for m in re.finditer(r'<h2>|<h3>', sr)]
    chunks = [sr[hs[k]:hs[k + 1] if k + 1 < len(hs) else len(sr)] for k in range(len(hs))]
    brk_small = ("1.1", "1.3", "1.4", "1.5", "2.2", "2.4", "2.6", "Recuperación", "3.7.3", "3.2.2", "3.2.3", "3.5", "Reglas de paquetes")
    for c in chunks:
        m = re.match(r'<h([23])>(.*?)</h\1>', c, re.S); t = re.sub('<[^>]+>', '', m.group(2)).strip(); h = c[m.end():]
        if not h.strip() or t.startswith("1 Introducción") or t.startswith("2 Descripción"):
            continue
        if t.startswith("3.1 Interfaces"):
            D.add("3.1 Interfaces externas", h.replace("</div>", "") if False else h)
            D.add("3.1 Contratos de intercambio (propuesta técnica)", note("Propuesta del equipo; se documentará como decisión técnica al acordar el entorno (PEN-03).") + table(["Elemento", "Definición", "Estado"], [["Operación", "Solicitudes HTTPS con JSON, una por operación (registrar paciente, reservar, cancelar, confirmar, abonar).", tag(S)], ["Protocolo", "Sesión por persona; clave de idempotencia en cada escritura; tiempo de espera; códigos de error.", tag(S)], ["Compatibilidad", "Navegadores actuales de escritorio y tableta; entorno de prueba separado.", tag(S)], ["Confirmación", "Una escritura solo se muestra como realizada cuando el servidor confirma (P20).", tag(C)], {"cls": "new", "cells": ["Reloj", "La anticipación de la regla de 4 h se calcula con el reloj del servidor, no del navegador.", tag(S)]}], ["18%", "68%", "14%"]), False)
            continue
        if t.startswith("3.2 Requisitos"):
            tb = h.index('<table'); D.add("3.2 Requisitos funcionales (RF-01 a RF-27)", h.replace("<table", '<table style="break-inside:auto"', 1)); continue
        if t.startswith("3.4 Datos"):
            i2 = h.index('<table', h.index('<table') + 5); i3 = h.index('<div class="note')
            D.add("3.4 Datos y conservación · Entidades", h[:i2])
            D.add("3.4 Fichas de campos · Paciente y Compra", table(["Campo (Paciente)", "Tipo", "Oblig.", "Validación"], [["nombre", "Texto normalizado", "Sí", "Mín. 3 caracteres"], ["fecha de nacimiento", "AAAA-MM-DD", "Sí", "No futura"], ["teléfono", "7 a 20 caracteres", "Sí", "Dígitos, +, espacios, () y guion"], ["correo · alterno", "Texto", "No", "Formato válido"]]) + table(["Campo (Compra)", "Tipo", "Oblig.", "Validación"], [["paciente", "Referencia DAT-01", "Sí", "Debe existir"], ["sesiones", "Entero", "Sí", "1, 5 o 10"], ["precio acordado", "Centavos MXN", "Sí", "No cambia"], ["fecha", "Fecha y hora", "Sí", "Reloj del servidor"]]), False)
            D.add("3.4 Fichas de campos · Cita, Consumo y Pago", table(["Campo (Cita)", "Tipo", "Oblig.", "Validación"], [["fecha · bloque", "AAAA-MM-DD · 9…17", "Sí", "Hoy a 30 días; L–V"], ["terapeuta · espacio", "Referencias", "Sí", "Sin cita ni bloqueo"], {"cls": "chg", "cells": ["estado", "Enumeración", "Sí", "reservada, llegó, completada, cancelada, <b>cancelación tardía</b>, reprogramada, inasistencia, corregida"]}, ["motivo", "Texto", "En cambios", "Mín. 5 caracteres"]]) + h[i2:i3] + table(["Campo (Pago)", "Tipo", "Oblig.", "Validación"], [["importe", "Centavos", "Sí", "Positivo; no supera el saldo"], ["medio", "Enumeración", "Sí", "Efectivo, transferencia, tarjeta"], ["referencia", "Texto", "No", "Ej.: número de transferencia"], ["responsable · válido", "Referencia · lógico", "Sí", "Lo asigna el sistema"]]))
            D.add("3.4 Reglas comunes de representación", table(["Tipo", "Regla", "Estado"], [["Texto", "UTF-8; espacios normalizados; duplicados sin distinguir mayúsculas ni acentos.", tag(S)], ["Dinero", "MXN en centavos enteros.", tag(S)], ["Fechas y horas", "AAAA-MM-DD; America/Mexico_City; reloj del servidor (base de la regla de 4 h).", tag(S)], ["Identificadores", "PAC, COM, CIT, CON, AB, BL, MOV; únicos y estables.", tag(C)], ["Datos de prueba", "Ficticios.", tag(C)]], ["18%", "68%", "14%"]), False)
            continue
        if t.startswith("3.7.1"):
            i = h.index('<div class="note'); D.add("3.7.1 Permisos · matriz de roles", h[:i])
            D.add("3.7.1 Decisiones de acceso que deben quedar cerradas", table(["Decisión", "Regla propuesta", "Estado"], [["Regla por defecto", "Se deniega lo no autorizado; el servidor verifica cada solicitud.", tag(S)], ["Múltiples roles", "Una persona, un rol; combinarlos requiere definición (PC-04).", tag(P)], ["Usuarios inactivos", "Se desactivan, no se eliminan; se conservan sus registros.", tag(S)], ["Sesiones", "Cuenta individual en la tableta; cierre por inactividad.", tag(C)], ["Acceso directo", "Recurso sin permiso: mismo mensaje y ningún dato.", tag(S)], {"cls": "new", "cells": ["Cancelación del centro", "Recepción también la registra; administración la consulta en Movimientos.", tag(C)]}, {"cls": "new", "cells": ["Reversión de descuentos", "Solo administración, con motivo; se conserva el movimiento original y se registra quién, cuándo y por qué (PC-13).", tag(C)]}], ["24%", "62%", "14%"]) + h[i:], True)
            continue
        if t.startswith("3.7.2"):
            fi = h.index('<figure'); fe = h.index('</figure>') + 9; tb2 = h.index('<table', h.index('<table') + 5)
            D.add("3.7.2 Estados de la cita", h[:tb2]); D.add("3.7.2 Transiciones permitidas", h[tb2:fi] + note("Toda transición no enumerada está prohibida (ERR-10). Si dos actores cambian la misma cita, solo se aplica la primera. Repetir un evento no duplica efectos."), False)
            D.add("3.7.2 Diagrama de estados (v2)", h[fi:fe], False); continue
        if t.startswith("Reglas de negocio"):
            D.add("3.7.2 Reglas de negocio · agenda y cancelaciones", h); continue
        if t.startswith("3.8"):
            t_a = h.index('<table'); t_b = h.index('<table', t_a + 5)
            D.add("3.8 Criterios de aceptación (CA-01 a CA-25)", h[t_a:t_b])
            D.add("3.8 Casos de prueba (CP-01 a CP-14)", table(["ID", "Vínculo", "Pasos", "Resultado"], [["CP-01", "CA-01", "Dos citas a las 9:00; intentar una tercera.", "ERR-03"], ["CP-02", "CA-02", "Reservar 9:00 en espacio 1; intentar 9:50 y 10:00.", "9:50 rechazado; 10:00 aceptado"], ["CP-03", "CA-03", "Comprar 5; utilizar 2; reservar 2; reservar dos más.", "Libres 1; luego ERR-04"], ["CP-04", "CA-04", "Llegada tarde; avanzar reloj; confirmar.", "Un consumo"], ["CP-05", "CA-05", "Confirmar dos veces.", "Un solo consumo"], ["CP-06", "CA-06", "Cancelar a tiempo y por el centro.", "Sin consumo; motivo"], ["CP-07", "CA-07", "Paciente con nombre y fecha repetidos.", "Aviso; sin fusión"], ["CP-08", "CA-08", "Dos compras; reservar.", "La más antigua"], ["CP-09", "CA-09", "Abonar $1,000 y $800 a $1,800.", "Saldo $0"], ["CP-10", "CA-10", "Abonar más que el saldo.", "ERR-06"], ["CP-11", "CA-11", "Corregir pago y consumo.", "Anterior y nuevo"], ["CP-12", "CA-12", "Cambiar precio; revisar compra previa.", "Sin cambio"], ["CP-13", "CA-13", "Varias operaciones; historial.", "Fecha y responsable"], ["CP-14", "PER", "Cada rol: permitido, prohibido, acceso directo.", "Según matriz"]], ["8%", "9%", "53%", "30%"]))
            D.add("3.8 Casos de prueba nuevos (CP-15 a CP-26) y criterio de entrega", h[t_b:] + table(["Familia", "Comprobación", "Casos"], [["Normal y alternativas", "Entradas válidas y ramas", "CP-01 a CP-09, CP-15"], ["Límites y errores", "Límites, sobrepagos, cortes, 4:00 y 3:59", "CP-02, CP-10, CP-16, CP-17"], ["Acceso", "Roles y acceso directo", "CP-14, CP-19"], ["Estado y concurrencia", "Transiciones y repetición", "CP-04, CP-05, CP-20"], ["Calidad y recuperación", "Rendimiento, disponibilidad, restauración", "Periodo de pruebas"]]))
            continue
        if t.startswith("3.9"):
            i = h.index('<div class="note')
            D.add("3.9 Trazabilidad de requisitos", h[:i] + h[i:])
            D.add("3.9 Confirmado, supuesto y pendiente: resumen", table(["Estado", "Qué incluye", "Ejemplos"], [[tag(C), "Dicho por el cliente (FUE-03, FUE-07)", "Bloques de 1 h, 3 terapeutas y 2 espacios, 30 días, consumo al confirmar, <b>regla de 4 horas para paquetes, PC-10 a PC-13, RPO/RTO</b> (FUE-08), quién canceló."], [tag(S), "Propuestas del equipo", "Sin citas simultáneas del paciente, exclusión clínica, matriz ampliada, metas de rendimiento."], [tag(P), "Decisiones o verificaciones faltantes", "Vigencia, permisos finales, sobrepagos, volumen; <b>verificación de RF-24 (CA-23)</b> y pruebas integradas VER-01 a VER-04."]], ["14%", "30%", "56%"]) + table(["Pendiente", "Descripción", "Bloquea", "Responsable"], [["PEN-01", "Prioridad y aceptación", "Línea base", "Equipo y cliente"], ["PEN-02", "Permisos y excepciones", "PER, RF-14, RF-20", "Equipo y cliente"], ["PEN-03", "Cuentas, concurrencia; prueba de restauración (CA-23)", "RF-01, RF-24", "Equipo"], ["PEN-08", "Citas simultáneas; exclusión clínica", "RN-18, DAT-01", "Cliente"], {"cls": "new", "cells": ["PEN-09", "<b>Cerrado</b>: PC-10 a PC-13 aprobados (FUE-08)", "—", "Cliente · 30 nov 2026"]}]), False)
            continue
        if t.startswith("2.1"):
            fi = h.index('</figure>') + 9; D.add("2.1 Perspectiva y límites del sistema", h[:fi]); D.add("2.1 Entorno del producto", h[fi:], False); continue
        if t.startswith("Datos generales"):
            i = h.index('<table', h.index('<table') + 5)
            D.add("Datos generales del SRS", h[:i]); D.add("Historial de cambios y aprobación de la línea base", h[i:] + note("Referencia histórica: IEEE Std 830-1998 como base académica, sustituido por ISO/IEC/IEEE 29148:2011."), False); continue
        D.add(t, h, not t.startswith(brk_small))
    # ---------------- 03 ----------------
    D.sec("03", "Método y métricas de calidad", "Metodología seleccionada y justificada, y las cinco métricas de calidad que permitirán comprobar lo acordado.")
    D.add("3.1 Metodología: Scrum con prácticas de Kanban", "<p>Se propone <b>Scrum</b> complementado con prácticas de <b>Kanban</b>: el proyecto es de escala mediana y sus requisitos cambian. La solicitud SC-01 lo demuestra: el cliente revisó la minuta 0.3, pidió un cambio y este se incorporó antes de construir, con impacto medido.</p><p><b>Scrum</b> organiza sprints con objetivo, funcionalidades y revisión. <b>Kanban</b> visualiza tareas pendientes, en proceso y terminadas.</p>" + fig(IM(102), "Scrum: iteraciones cortas con objetivo, revisión y ajuste."))
    D.add("3.1 Cómo se aplica en este proyecto", fig(IM(103), "Tablero Kanban con límite de trabajo en proceso (ilustrativo).") + table(["Elemento", "Aplicación", "Estado"], [["Sprint", "Una semana", tag(S)], ["Backlog", "RF, RN, DAT y pendientes priorizados; SC-01 entra como cambio aprobado", tag(S)], ["Revisión", "Demostración con validaciones concretas", tag(S)]], ["18%", "68%", "14%"]))
    D.add("3.2 Justificación de la selección", '<div class="cols">' + "".join(f'<div class="card"><b>{a}</b>{b_}</div>' for a, b_ in [["1. Adaptabilidad", "Reorganiza prioridades ante cambios como SC-01."], ["2. Organización", "Sprints con periodos definidos; Kanban muestra el estado de cada tarea."], ["3. Control del avance", "Cada sprint evalúa resultados y detecta retrasos."], ["4. Participación del cliente", "Revisiones con retroalimentación concreta."], ["5. Proyecto mediano", "Estructura sin procesos excesivos."], ["Cascada descartada", "Exige fijar todo al inicio; no admite reglas que el cliente revisa después (P09, P12, SC-01)."]]) + '</div>')
    D.add("3.2 Consideración sobre el cliente", note("<b>El cliente es complaciente.</b> Frases como «seguramente su propuesta estará bien» indican que puede aprobar sin revisar. SC-01 muestra que sí revisa cuando ve consecuencias concretas.") + table(["Práctica", "Cómo se aplica"], [["Preguntas concretas", "Preguntas cerradas con ejemplos (CE-01 a CE-12, PC-10 a PC-13)."], ["Ejemplos de funcionamiento", "Casos A–F de la regla de 4 h y simulador en el prototipo."], ["Validaciones específicas", "Cada acuerdo en Slack con versión, fecha y decisión."], ["Separar confirmado de supuesto", "Lo no respondido no cuenta como confirmado."]], ["30%", "70%"]), False)
    D.add("3.3 Las cinco métricas de calidad", table(["Métrica", "Característica", "Qué comprueba"], [["1. Cumplimiento de pruebas funcionales", "Adecuación funcional", "Reglas de agenda, paquetes, pagos y regla de 4 h."], ["2. Densidad de defectos", "Fiabilidad", "Sesiones y pagos sin errores."], ["3. Tiempo de respuesta", "Eficiencia", "Recepción sin esperas."], ["4. Disponibilidad", "Fiabilidad", "Agenda disponible L–V 9–18."], ["5. Vulnerabilidades", "Seguridad", "Datos protegidos."]]))
    for nm, car, desc, form, ej, jus in [
        ("1 · Tasa de cumplimiento de pruebas funcionales", "Adecuación funcional", "Porcentaje de pruebas funcionales que se ejecutan correctamente.", "(Pruebas aprobadas / Total ejecutadas) × 100", "100 pruebas, 95 aprobadas → 95 %.", "Verifica que las operaciones principales, incluida la regla de 4 h en sus límites, den el resultado acordado."),
        ("2 · Densidad de defectos", "Fiabilidad", "Defectos en relación con el tamaño del software.", "Defectos / KLOC", "10 defectos en 5,000 líneas → 2 por KLOC.", "Un error en descuentos o pagos altera las cuentas del paciente."),
        ("3 · Tiempo de respuesta", "Eficiencia de desempeño", "Tiempo de respuesta a consultas y registros; promedio y P95.", "Fin de la operación − inicio de la solicitud", "Consulta promedio de 1.5 s.", "Recepción atiende llamadas y no puede esperar."),
        ("4 · Disponibilidad", "Fiabilidad", "Porcentaje de tiempo en que el sistema puede usarse.", "(Tiempo disponible / tiempo acordado) × 100", "100 h con 2 h de interrupción → 98 %.", "La agenda debe estar disponible en la jornada."),
        ("5 · Vulnerabilidades detectadas", "Seguridad", "Vulnerabilidades por gravedad (crítica, alta, media, baja).", "Total identificado en pruebas de seguridad", "1 alta y 2 medias → corregir por riesgo.", "Se manejan datos personales y de salud.")]:
        D.add("3.3 Métrica " + nm, kv([["Característica", car], ["Descripción", desc], ["Fórmula", f"<b>{form}</b>"], ["Ejemplo", ej], ["Justificación", jus]]), nm.startswith(("1", "4")))
    D.add("3.4 Métricas, requisitos y metas de medición", metodo().split('<h2>3.4')[1].split('</h2>', 1)[1].rsplit('</div>', 1)[0])
    # ---------------- 04 ----------------
    D.sec("04", "Plan de desarrollo", "Orden de implementación, entregas, impacto de SC-01, riesgos y dependencias.")
    D.add("4.1 Orden de implementación · cómo leerlo", note("Los hitos económicos son <b>propuestas del equipo</b> no confirmadas por el cliente (PEN-06).", "warn") + fig(IM(114), "Hitos del plan según el avance (propuesta)."))
    D.add("4.1 Orden de implementación (pasos 1 a 7)", table(["N.º", "Paso", "Descripción"], [["1", "Entrevista y mínimos indispensables", "Hecho el 3 nov. Tras la minuta 0.3, el cliente pidió SC-01 (regla de 4 h); el 30 nov aprobó SC-01, PC-10 a PC-13, RPO/RTO de RF-24 y el plan de 10.5 semanas (FUE-08)."], ["2", "Presentación del prototipo", "v2.2 revisado por el cliente: regla de 4 h con límite exacto, reprogramación tardía y reversión."], ["3", "SRS para aprobación", "Versión 0.4 aprobada (30 nov 2026)."], ["4", "Contrato y anticipo", "Alcance, límites, plazos y costos; anticipo ≥ 15 % (propuesta)."], ["5", "Revisiones semanales", "Avance funcional en cada sprint."], ["6", "Límite de reclamo del anticipo", "Superado el 20 % no es reembolsable (propuesta)."], ["7", "Segundo pago", "Al 50 % del tiempo, completar el 50 % del costo (propuesta)."]], ["6%", "28%", "66%"]))
    D.add("4.1 Orden de implementación (pasos 8 a 13)", table(["N.º", "Paso", "Descripción"], [["8", "Congelamiento al 80 %", "Cambios grandes solo por negociación."], ["9", "Demostración final y pago", "Flujo completo; 50 % restante (propuesta)."], ["10", "Periodo de pruebas", "3 usuarios, tableta compartida, cortes de internet, regla de 4 h en sus límites."], ["11", "Informe de pruebas y garantía", "Pruebas, errores, respaldo y recuperación."], ["12", "Licencia y guías", "Guía de usuario por rol y guía técnica."], ["13", "Cierre", "Cena de celebración con el cliente."]], ["6%", "28%", "66%"]), False)
    pl = plan(); i = pl.index('<h2>4.2'); j = pl.index('<figure', i)
    D.add("4.2 Primeras entregas", pl[i:j].split('</h2>', 1)[1])
    D.add("4.2 Dependencias y secuencia por semanas", fig(IM(118), "Dependencias entre entregas.", "90%") + fig(IM(119), "Secuencia propuesta S1–S10 (v1). En v2 la entrega 5 dura 1.5 semanas y el total es 10.5 semanas.", "90%"))
    D.add("4.2 Impacto de SC-01 en la siguiente entrega", effort_table() + note("La entrega 5 pasa de 1 a 1.5 semanas; las entregas 6 a 9 se recorren medio sprint. Si SC-01 se aprueba antes de iniciar la entrega 5, no hay retrabajo de código. El prototipo v2 ya absorbió el trabajo de diseño.", "ok"), True)
    for rid, t, intro, rows in [
        ("1", "Aumento de la complejidad", "Cuando el alcance crece o se vuelve confuso en las primeras etapas.", [["Cambios de requerimientos o interfaz en las primeras entregas", "Validar el prototipo antes de construir; registrar cada acuerdo en la minuta (como SC-01)."], ["Inconformidades; falta de entendimiento", "Preguntas cerradas y ejemplos en cada revisión."], ["Ampliaciones fuera de v1", "Registrarlas como cambios con costo y tiempo propios."], ["Reglas entrelazadas (reserva, consumo y descuento)", "Casos de prueba por regla (CP-15 a CP-26)."]]),
        ("2", "Retraso en la entrega", "Cuando surgen cambios con el desarrollo avanzado.", [["Cambios después del 50 %", "Congelamiento al 80 % y reuniones semanales."], ["Falta de entendimiento del producto final", "Mínimos definidos desde el inicio."], ["Decisiones del cliente (PC-10 a PC-13, RF-24)", "Resuelto: aprobadas el 30 nov 2026, antes de la entrega 5 (FUE-08)."], ["Cambios de horario con citas registradas", "Señalar citas afectadas sin perderlas."]]),
        ("3", "Implementación del software", "Cuando el sistema no puede usarse correctamente en el centro.", [["Hardware y conexión", "Confirmar equipos (PC-07)."], ["Cortes de internet", "Aviso de operación no confirmada; hora del aviso registrada."], ["Dos usuarios reservando a la vez", "Validación en el servidor."], ["Tableta compartida", "Cuentas individuales y cierre por inactividad."], ["Respaldo y recuperación", "RPO/RTO aprobados; ejecutar la prueba de restauración (CA-23)."], ["Dificultad del personal", "Guía por rol y capacitación."]]),
        ("4", "No completar la entrega", "Cuando el proyecto se interrumpe.", [["Incumplimiento del contrato", "Obligaciones claras."], ["Inconformidad absoluta", "Revisiones semanales."], ["Financiamiento", "Cobros por etapas."]]),
        ("5", "Disputas por la regla de 4 horas (nuevo)", "Cuando un paciente cuestiona un descuento.", [["Desacuerdo con la hora del aviso", "Guardar hora del aviso y del registro; mostrar la anticipación."], ["Citas de 9:00 y 10:00 con límite nocturno", "Resuelto: cuenta la hora del aviso del paciente y se guarda la de captura (PC-12)."], ["Emergencias", "Reversión por administración con motivo (PC-13)."], ["Paciente que no conocía la regla", "Informarla al vender el paquete."]])]:
        D.add(f"4.3 Riesgo {rid} · {t}", f"<p>{intro}</p>" + table(["Riesgo o causa", "Cómo lo atenderemos"], rows, ["50%", "50%"]), rid in ("1", "4"))
    D.add("4.4 Observaciones sobre el plan", pl.split('<h2>4.4 Observaciones</h2>')[1].rsplit('</div>', 1)[0] + note("Los dos bloques «Riesgo de implementación» del borrador original se fusionaron; se unificaron hardware y conexión."), False)
    # ---------------- 05 ----------------
    D.sec("05", "Minuta de alcance · versión 0.4", "Lo que se desarrollará, sus límites, prioridades, reglas, responsabilidades y pendientes, con SC-01 incorporada.")
    mi = minuta()
    ms = [m.start() for m in re.finditer(r'<h2>', mi)]
    D.add("Minuta de alcance · datos generales", mi[mi.index('<table'):ms[0]] + "<p>Reúne las reglas respondidas por el cliente y la solicitud SC-01. Delimita el prototipo y sirve de base para aprobar el SRS 0.4 y la primera entrega.</p>")
    for k, st in enumerate(ms):
        c = mi[st: ms[k + 1] if k + 1 < len(ms) else mi.rindex('</div>')]
        t, h = c[4:].split('</h2>', 1)
        if t.startswith("5.3"):
            h += "<h3>Prioridades por funcionalidad</h3>" + table(["Prioridad", "Funcionalidad", "Descripción"], [["Alta", "Registro de pacientes", "Base para gestionar el servicio."], ["Alta", "Gestión de citas", "Necesidad principal."], ["Alta", "Control de disponibilidad", "Evita conflictos."], ["Alta", "Asistencia y cancelaciones (regla 4 h)", "Estado de cada cita y descuentos."], ["Alta", "Paquetes de sesiones", "Adquiridas, utilizadas y disponibles."], ["Alta", "Pagos y adeudos", "Seguimiento económico."], ["Media", "Gestión de terapeutas", "Horarios y asignaciones."], ["Media", "Usuarios y permisos", "Responsabilidades separadas."], ["Media", "Historial", "Operaciones y cambios."], ["Baja", "Reportes", "Futuro."]], ["12%", "34%", "54%"])
        D.add(t, h, not t.startswith(("5.2", "5.6", "5.7", "5.9")))
    BV.item_minuta(D)
    # ---------------- 06 ----------------
    D.sec("06", "Prototipo v2.2: proceso principal, UML e interfaz", "Rehabilita_Agenda_v2.html (v2.2): las cinco tareas del proceso principal, diagramas UML y de flujo, funciones, esquemático de la interfaz y justificación del diseño.")
    BV.items_tareas(D)
    pr = prototipo()
    D.add("6.1 Visión general del prototipo", pr.split('<h2>6.1 Visión general</h2>')[1].split('<table')[0] + fig(IM(142), "Arquitectura del prototipo (v1). En v2 se agregan ruleOutcome, applyPenalty y el simulador; la clave de almacenamiento pasa a v2."))
    D.add("6.1 Qué demuestra y qué no demuestra", '<table' + pr.split('<h2>6.1 Visión general</h2>')[1].split('<table', 1)[1].split('<h2>')[0], False)
    D.add("6.2 UML: casos de uso de recepción y terapeutas", fig(IM(144), "Casos de uso (v1). En v2, «Reprogramar o cancelar» incluye «Indicar quién canceló» y «Aplicar regla de 4 h»; recepción también registra la cancelación del centro."))
    D.add("6.2 UML: casos de uso de administración", fig(IM(145), "Administración (v1). En v2 se agrega «Revertir descuento (cancelación tardía o inasistencia)»."))
    D.add("6.2 Casos de uso y la solicitud del cliente", fig(IM(146), "Relación de casos de uso con la solicitud (v1).") + table(["Caso de uso nuevo o modificado (v2)", "Actor", "Parte de la solicitud"], [{"cls": "chg", "cells": ["Cancelar cita indicando quién canceló", "Recepción, administración", "«Recepción debe poder registrar quién canceló»"]}, {"cls": "new", "cells": ["Aplicar regla de 4 horas", "Sistema", "«Con menos de cuatro horas … se descuenta una sesión»"]}, {"cls": "chg", "cells": ["Registrar inasistencia con descuento", "Recepción, administración", "«o no se presenta»"]}, {"cls": "new", "cells": ["Revertir descuento", "Administración", "Aprobado por el cliente (PC-13)"]}]), False)
    D.add("6.3 UML: diagrama de clases", fig(IM(147), "Diagrama de clases (v1)."))
    D.add("6.3 Diagrama de clases · lectura y cambios v2", fig(IM(148), "Responsabilidad de cada clase (v1).") + table(["Clase", "Cambio en v2"], [{"cls": "chg", "cells": ["Cita", "+ canceladaPor, horaAviso, anticipaciónMin, registradoEn; estado con «cancelación tardía»."]}, {"cls": "chg", "cells": ["Consumo", "+ tipo: atención | cancelación tardía | inasistencia. Máximo uno válido por cita."]}]), False)
    D.add("6.4 UML: diagrama de estados de la cita (v2)", STATE_SVG)
    D.add("6.4 UML: estados de la compra", fig(IM(150), "Estados de la compra. En v2, una cancelación tardía o inasistencia mueve una sesión de «comprometida» a «utilizada»."), False)
    D.add("6.5 UML: secuencia · reservar una cita", fig(IM(151), "Sin cambios en v2."))
    D.add("6.5 UML: secuencia · llegada y confirmación", fig(IM(152), "En v2 el consumo se registra con tipo «atención»."), False)
    D.add("6.5 UML: secuencia · registrar y corregir un abono", fig(IM(153), "Sin cambios en v2."))
    D.add("6.5 UML: secuencia · cancelar con la regla de 4 horas (nuevo)", SEQ_SVG)
    D.add("6.6 Diagrama de flujo · validación de una reserva", fig(IM(154), "Sin cambios en v2."))
    D.add("6.6 Diagrama de flujo · cancelación, centro e inasistencia (v2)", FLOW_SVG + note("Sustituye al diagrama de v1, donde ningún caso descontaba sesión."))
    D.add("6.6 Diagrama de flujo · confirmación y consumo", fig(IM(156), "Sin cambios en v2; el consumo se etiqueta como «atención»."), False)
    for n, t in [(157, "Cómo leer las tablas"), (158, "Datos y almacenamiento"), (159, "Permisos y cálculos"), (160, "Formato y fechas"), (161, "Vistas y componentes"), (162, "Pacientes, compras y pagos"), (163, "Citas"), (164, "Administración")]:
        D.add("6.7 Funciones · " + t, fig(IM(n), "Funciones de la versión 1, vigentes en v2.", "100%"), n in (158, 161, 163))
    D.add("6.7 Funciones nuevas o modificadas en v2", pr.split('<h2>6.7')[1].split('</h2>', 1)[1].split('<h2>')[0])
    ok_, no_ = '<span class="tag tn">ACCESO</span>', '<span class="tag tp">SIN ACCESO</span>'
    D.add("6.8 Esquemático · navegación por rol y estructura", "<h3>Qué pantallas ve cada rol</h3>" + table(["Rol", "Agenda", "Pacientes", "Paquetes y pagos", "Movimientos", "Reglas y equipo"], [["<b>Administración</b><br><span class='small'>Miguel (demostración)</span>", ok_, ok_, ok_, ok_, ok_], ["<b>Recepción</b><br><span class='small'>Elena (demostración)</span>", ok_, ok_, ok_, ok_, ok_], ["<b>Terapeuta</b><br><span class='small'>Ana (demostración)</span>", ok_ + " propia", no_, no_, no_, ok_]], ["24%", "15%", "15%", "16%", "15%", "15%"]) + note("La navegación lateral oculta lo que el rol no debe ver. El terapeuta solo accede a su agenda y a las reglas, y no ve importes. Es una simulación: en el sistema real el servidor verifica cada permiso.") + fig(IM(166), "Estructura general de la pantalla.", "85%"))
    D.add("6.8 Esquemático · Agenda (v2)", fig(V / "01_agenda_admin.png", "", "78%") + table(["#", "Elemento", "v2"], [["1", "Indicador «Descuentos por regla 4 h»", "Nuevo"], ["2", "Cuadrícula por hora y espacio; bloques cancelados vuelven a «+ Reservar»", "Modificado"], ["3", "Panel «Regla de 4 horas · paquetes»", "Nuevo"], ["4", "«Otros movimientos del día» con etiqueta «−1 sesión · tipo»", "Nuevo"]], ["6%", "74%", "20%"]))
    D.add("6.8 Esquemático · Agenda tras los casos", fig(V / "18_agenda_resultados.png", "Horarios liberados y descuentos visibles.", "70%"))
    D.add("6.8 Esquemático · diálogo de cancelación (v2)", '<div class="cols"><div>' + fig(V / "12_cancelar_a_tiempo.png", "A tiempo: 5 h 30 min.") + '</div><div>' + fig(V / "13_cancelar_tardia.png", "Tardía: 3 h 30 min.") + '</div></div>' + table(["Zona", "Uso"], [["¿Quién cancela?", "Paciente o centro; si la cita ya inició, solo «centro»."], ["Hora en que avisó", "Hora en que avisó el paciente (por defecto, la actual); se guarda también la hora de captura (PC-12)."], ["Vista previa", "Verde: conserva · Rojo: −1 sesión · Azul: centro · Ámbar: sesión individual, sin descuento."]]))
    D.add("6.8 Esquemático · el límite de 4 horas", '<div class="cols"><div>' + fig(V / "15_exactamente_4h.png", "Exactamente 4 h: a tiempo.") + '</div><div>' + fig(V / "16_tres_59.png", "3 h 59 min: tardía.") + '</div><div>' + fig(V / "14_cancelar_centro.png", "Canceló el centro.") + '</div><div>' + fig(V / "17_inasistencia.png", "Inasistencia en paquete.") + '</div></div>')
    D.add("6.8 Esquemático · detalle, compra y simulador", '<div class="cols"><div>' + fig(V / "19_detalle_tardia.png", "Detalle de una cancelación tardía.") + '</div><div>' + fig(V / "20_compra_tipos.png", "Consumos por tipo.") + '</div></div>' + fig(V / "22_simulador.png", "Simulador en Reglas y equipo.", "80%"))
    D.add("6.8 Esquemático · Pacientes", fig(IM(168), "Pacientes (sin cambios funcionales en v2)."))
    D.add("6.8 Esquemático · Paquetes y pagos", fig(IM(169), "Paquetes y pagos (en v2 el detalle muestra el tipo de cada consumo)."), False)
    D.add("6.8 Esquemático · Movimientos", fig(V / "21_movimientos.png", "Movimientos v2: cancelaciones con anticipación y tipo de descuento.", "80%"))
    D.add("6.8 Esquemático · Reglas y equipo", fig(V / "27_reglas_aprobadas.png", "Reglas y equipo v2.2: reglas con las decisiones aprobadas por el cliente (PC-10 a PC-13) y simulador.", "80%"))
    D.add("6.8 Esquemático · ventanas de diálogo", fig(IM(172), "Nueva cita y detalle de cita (v1). En v2 el detalle ofrece «Cancelar cita…» y «Revertir descuento…»."))
    D.add("6.8 Sistema visual del prototipo", fig(IM(173), "Paleta y componentes; v2 agrega recuadros de consecuencia (verde, rojo, azul, ámbar) y la etiqueta «−1 sesión»."))
    j9 = pr.split('<h2>6.9')[1].split('</h2>', 1)[1].split('<h2>')[0]
    D.add("6.9 Justificación del diseño de interfaz", table(["Decisión", "Justificación"], [["Navegación lateral por rol", "Cada rol ve solo sus pantallas."], ["Agenda en cuadrícula", "Ocupación de terapeuta y espacio a simple vista."], ["«Reservar ≠ consumir»", "Distingue sesión comprometida y utilizada."], ["Utilizadas, reservadas y libres", "Tres cifras junto al pago y adeudo."], ["Etiquetas con color y texto", "No dependen solo del color."], ["Motivo obligatorio", "Conserva quién y por qué."], ["Paleta verde azulado", "Calma y orden; buen contraste."], ["Reloj de demostración", "Reproduce los casos CE-01 a CE-12."]], ["32%", "68%"]) + "<h3>Decisiones nuevas en v2</h3>" + j9)
    D.add("6.10 Alcance y límites del prototipo", pr.split('<h2>6.10 Alcance y límites</h2>')[1].rsplit('</div>', 1)[0] + note("El cliente revisó el prototipo mediante el informe v2 y aprobó sus reglas el 30 nov 2026 (FUE-08). Pidió repetir en el flujo integrado los casos de 4 h exactas, reprogramación tardía y reversión (VER-01 a VER-03).", "ok"), False)
    BV.seccion07(D)
    # ---------------- CIERRE ----------------
    D.sec("", "Cierre", "Referencias de imágenes y declaración del uso de IA.")
    ci = cierre(); a, b_ = ci.split('<h2>Declaración del uso de IA</h2>')
    D.add("Referencias de imágenes y figuras", a.split('</h2>', 1)[1])
    D.add("Declaración del uso de IA", b_.rsplit('</div>', 1)[0].replace("p178_0.png", "firma.png"))
    # ---------------- ANEXO ----------------
    D.sec("A", "Anexo · Cambios realizados y aprobación", "Lista de cambios CR-01 a CR-18 de la versión 2, respuestas del cliente y registro de su aprobación (FUE-08).")
    cd = cambios_doc()
    body = cd.split('<body>')[1].split('</body>')[0]
    sec3 = body.split('<h1>3. Lista de cambios realizados</h1>')[1]
    lst, rest = sec3.split('<h2>Reglas nuevas', 1)
    D.add("A.1 Lista de cambios realizados (CR-01 a CR-18)", lst.replace("<table class=\"\">", "<table style=\"font-size:8.3pt\">"))
    apr = body.split('<h1>4. Preguntas al cliente y sus respuestas</h1>')[1]
    p4, p5 = apr.split('<h1 style="margin-top:12px">5. Aprobación por cambio</h1>')
    D.add("A.2 Preguntas al cliente y sus respuestas (FUE-08)", p4)
    D.add("A.3 Aprobación por cambio y registro de la decisión", p5.rsplit('</div>', 1)[0])
    BV.seccion_b(D, pymupdf.open(BV.TESTS_PDF).page_count)
    return D

SEQ_SVG = '''<figure><svg viewBox="0 0 760 330" style="width:100%;font-family:Segoe UI,Arial;font-size:10.5px">
<defs><marker id="a3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#1b4f4a"/></marker></defs>
''' + "".join(f'<rect x="{x-60}" y="5" width="120" height="28" rx="5" fill="{c}"/><text x="{x}" y="23" text-anchor="middle" fill="#fff" font-weight="700">{t}</text><line x1="{x}" y1="33" x2="{x}" y2="320" stroke="#999" stroke-dasharray="4 3"/>' for x, t, c in [(70, "Recepción", "#176b64"), (230, "Interfaz", "#176b64"), (390, "Reglas", "#176b64"), (550, "Estado (db)", "#176b64"), (700, "Movimientos", "#183e43")]) + "".join(
    f'<line x1="{a}" y1="{y}" x2="{b}" y2="{y}" stroke="{"#a33636" if r else "#1b4f4a"}" {"stroke-dasharray=\'5 3\'" if d else ""} marker-end="url(#a3)"/><text x="{(a+b)/2}" y="{y-4}" text-anchor="middle" fill="{"#8a2f2f" if r else "#14202b"}">{t}</text>'
    for a, b, y, t, d, r in [(70, 230, 55, "Cancelar cita…", 0, 0), (230, 70, 80, "Pide quién cancela, hora del aviso y motivo", 1, 0), (70, 230, 105, "Elige paciente/centro; captura aviso", 0, 0), (230, 390, 130, "ruleOutcome(quién, anticipación, paquete)", 0, 0), (390, 230, 155, "A tiempo · tardía · centro · individual", 1, 0), (230, 70, 180, "Vista previa con color (RF-27)", 1, 0), (70, 230, 205, "Confirmar cancelación", 0, 0), (230, 550, 230, "applyPenalty() si tardía y paquete (rechaza 2.º: ERR-12)", 0, 1), (230, 550, 255, "Estado de la cita; bloque liberado", 0, 0), (230, 700, 280, "Quién canceló · anticipación · aviso y registro · tipo", 0, 0), (230, 70, 305, "Aviso: «−1 sesión» o «sin descuento»", 1, 0)]) + '</svg><figcaption>Secuencia de cancelación con la regla de 4 horas (v2).</figcaption></figure>'

FORCE_FLOW = {"1.5 Precedencia", "3.4 Métricas, requisitos y metas de medición", "4.4 Observaciones sobre el plan"}

def render(D, pages=None):
    pages = pages or {}
    pg = lambda i: f'<span class="pg">{pages.get(i, "000")}</span>'
    out = cover("Documento guía · Versión 2 · aprobada", "Evidencia de entrevistas · SRS 0.4 aprobado · Método y métricas · Plan de desarrollo · Minuta 0.4 · Prototipo v2.2 · Construir y validar · Anexos de cambios y pruebas. Incorpora SC-01 (regla de 4 horas) y la aceptación formal del cliente del 30 de noviembre de 2026.", "Documento unificado. Índice con vínculos: seleccione cualquier título o número de página; el botón «Índice» de cada página regresa aquí.")
    toc = '<div class="sec" id="toc"><h1>Índice general <span class="mk">⟦toc⟧</span></h1><p class="small">Seleccione cualquier título o número de página para ir a esa sección. El PDF también incluye marcadores en el panel lateral del lector.</p><div class="toc">'
    for s in D.secs:
        toc += f'<div><a class="l1" href="#{s["id"]}"><span>{(s["num"]+" · ") if s["num"] else ""}{s["title"]}</span>{pg(s["id"])}</a>'
        toc += "".join(f'<a class="l2" href="#{it["id"]}"><span>{it["title"]}</span>{pg(it["id"])}</a>' for it in s["items"]) + "</div>"
    out += toc + "</div>"
    for s in D.secs:
        out += f'<div class="cv" id="{s["id"]}"><div class="n">{s["num"] or "·"}</div><h1>{s["title"]} <span class="mk">⟦{s["id"]}⟧</span></h1><p>{s["sub"]}</p><div class="lst"><b>EN ESTA SECCIÓN</b>'
        groups, seen = [], set()
        for it in s["items"]:
            m = re.match(r"^([A-Z]\.\d+|\d+\.\d+)", it["title"])
            key = m.group(1) if m else it["title"]
            if key in seen: continue
            seen.add(key)
            lab = re.sub(r"<[^>]+>", "", it["title"])
            lab = re.sub(r"\s*\((?:continuación|1 de 2)\)", "", lab)
            multi = sum(1 for x in s["items"] if re.match(r"^" + re.escape(key) + r"\b", x["title"])) > 1
            if m and multi: lab = {"1.2": "1.2 Preguntas y respuestas", "1.10": "1.10 Respuesta del equipo a SC-01", "1.8": "1.8 Capturas de la entrevista", "4.3": "4.3 Riesgos y dependencias", "6.8": "6.8 Esquemático de la interfaz", "6.7": "6.7 Funciones del prototipo", "6.5": "6.5 UML: diagramas de secuencia", "6.6": "6.6 Diagramas de flujo", "3.3": "3.3 Las cinco métricas", "6.2": "6.2 UML: casos de uso"}.get(key, re.split(r" · ", lab)[0])
            groups.append((it["id"], lab))
        out += f'<div class="g {"one" if len(groups) <= 8 else ""}">' + "".join(f'<a href="#{i_}"><span>{l_}</span><span>{pages.get(i_, "000")}</span></a>' for i_, l_ in groups) + '</div><a href="#toc" style="color:#4d8de6;border:0"><span>Índice general ↑</span><span></span></a></div></div>'
        prev_key = None
        for k, it in enumerate(s["items"]):
            km = re.match(r"^([A-Z]|\d+)\.(\d+)", it["title"]); key_ = km.group(0) if km else None
            big = lambda kk: kk and sum(1 for x in s["items"] if re.match(r"^" + re.escape(kk) + r"\b", x["title"])) >= 2
            cls = "brk" if (k == 0 or (key_ and key_ != prev_key and (big(key_) or big(prev_key)))) else "flow"
            if k and it["title"] in FORCE_FLOW: cls = "flow"
            prev_key = key_ or prev_key
            out += f'<div class="{cls}" id="{it["id"]}"><h2>{it["title"]} <span class="mk">⟦{it["id"]}⟧</span><a class="up" href="#toc">Índice ↑</a></h2>{it["html"]}</div>'
    return page_html("502-B v2", out, EXTRA)

def find_pages(pdf):
    d = pymupdf.open(pdf); res = {}
    for i, p in enumerate(d):
        for m in re.findall(r"⟦(\w+)⟧", p.get_text()):
            res.setdefault(m, i + 1)
    return res, len(d)

if __name__ == "__main__":
    D = build()
    out = ROOT / "Documentacion" / "Informes" / "Version2" / "502_B_2_v2.pdf"
    hl, hr, fl = "REHABILITA AGENDA · 502-B · Equipo 2", "Versión 2 · aprobada " + FAPR, "Documento guía unificado (incluye SRS 0.4 aprobado) · dirigido al cliente y al docente"
    render_pdf([(render(D), out, hl, hr, fl, False)])
    pages, n = find_pages(out); print("pass1 pages", n)
    render_pdf([(render(D, pages), out, hl, hr, fl, False)])
    pages2, n2 = find_pages(out); print("pass2 pages", n2, "stable", pages == pages2)
    d = pymupdf.open(out); tocl = [[1, "Índice general", pages2["toc"]]]
    for s in D.secs:
        tocl.append([1, ((s["num"] + " · ") if s["num"] else "") + s["title"], pages2.get(s["id"], 1)])
        tocl += [[2, re.sub("<[^>]+>", "", it["title"]), pages2.get(it["id"], 1)] for it in s["items"]]
    base = len(d); tp = pymupdf.open(BV.TESTS_PDF); d.insert_pdf(tp)
    tocl += [[min(l + 2, 3), "Pruebas · " + tt if l == 1 else tt, p + base] for l, tt, p in tp.get_toc()]
    print("anexo B: +", tp.page_count, "páginas")
    d.set_toc(tocl); d.save(str(out) + ".tmp", garbage=3, deflate=True); d.close()
    import os; os.replace(str(out) + ".tmp", out); print("bookmarks", len(tocl))












