"""Contenido del documento 502-B versión 2 (SRS 0.4 / minuta 0.4)."""
from common import *

FECHA = "29 de noviembre de 2026"
FISO = "2026-11-29"
V = SHOTS / "v2"

# ---------------- Aceptación formal del cliente (FUE-08) ----------------
FAPR = "30 de noviembre de 2026"
FAPR_ISO = "2026-11-30"
ACCEPT_MSG = [
    "¡Hola, equipo! Gracias por el informe. Los ejemplos de lo que vería recepción me ayudaron a entender la regla, sobre todo cuando el paciente avisa a tiempo y recepción captura el aviso unos minutos después.",
    "<b>Lo que apruebo</b>",
    "<b>SC-01 y PC-10 · Regla de cuatro horas.</b> Aplíquenla a los paquetes de 5 y 10 sesiones. Con cuatro horas exactas o más, el paciente conserva la sesión. Con menos de cuatro horas o por inasistencia, se descuenta una sesión del paquete, una sola vez por cita. Si cancela el centro, la sesión se conserva. Si se cancela antes de la cita, el horario se libera. Para las sesiones individuales, mantengan el manejo actual, sin este descuento.",
    "<b>PC-11 · Reprogramación tardía.</b> Si el paciente pide mover una cita de paquete con menos de cuatro horas de aviso, traten la cita original como una cancelación tardía. Si el cambio lo solicita el centro, se conserva la sesión. Antes de confirmar, recepción debe poder ver si habrá descuento.",
    "<b>PC-12 · Hora del aviso.</b> Usen la hora en que avisó el paciente y guarden también la hora de captura. Para una cita a las 14:00, si avisó a las 10:00 y recepción lo registró a las 10:07, conserva la sesión.",
    "<b>PC-13 · Excepciones.</b> Administración puede revertir un descuento justificado. Conserven el movimiento original y registren quién hizo la reversión, cuándo y por qué.",
    "<b>RF-24 · Recuperación.</b> Estoy de acuerdo con el objetivo de recuperar el servicio en hasta cuatro horas hábiles, conservando todas las operaciones confirmadas. También acepto el ajuste del plan de 10 a 10.5 semanas que estimaron para SC-01.",
    "<b>Lo que queda por comprobar</b>",
    "El informe reporta 42 de 42 pruebas aprobadas en el prototipo. Cuando el flujo esté integrado, compártanme por este hilo los resultados de los casos de exactamente cuatro horas, reprogramación tardía y reversión del descuento. Para RF-24, incluyan el resultado de la restauración, cuánto tardó y si la cita, el descuento y el saldo se recuperaron correctamente.",
    "Con esto pueden registrar mi aprobación de SC-01 y de las decisiones anteriores en la minuta y el SRS 0.4. Incorporen el criterio de aceptación de RF-24 y dejen su verificación como pendiente hasta que ejecuten la prueba de restauración.",
    "¡Gracias por aterrizarlo con ejemplos de recepción!<br>Miguel Herrera",
]
DECISIONS = [
    ["SC-01 · PC-10", "Regla de 4 horas solo para paquetes de 5 y 10. ≥ 4 h (incluye exactamente 4 h) conserva; < 4 h o inasistencia descuenta 1 sesión, una sola vez por cita. Si cancela el centro, se conserva. Cancelar antes de la cita libera el horario. Sesión individual: manejo actual, sin descuento.", "RN-20 a RN-24 · RF-08, RF-11, RF-12, RF-25 a RF-27 · CA-15 a CA-21", "Aprobado"],
    ["PC-11", "Reprogramar a petición del paciente con menos de 4 h: la cita original cuenta como cancelación tardía. Si lo solicita el centro, se conserva la sesión. Recepción ve antes de confirmar si habrá descuento.", "RN-26 · RF-07 · CA-24 · CP-23", "Aprobado"],
    ["PC-12", "Cuenta la hora en que avisó el paciente; se guarda también la hora de captura. Ej.: cita 14:00, avisó 10:00, registrado 10:07 → conserva.", "RN-27 · RF-25 · CA-25 · CP-24", "Aprobado"],
    ["PC-13", "Administración puede revertir un descuento justificado; se conserva el movimiento original y se registra quién, cuándo y por qué.", "RN-25 · RF-20 · PER-21 · CA-22 · CP-25", "Aprobado"],
    ["RF-24", "Recuperar el servicio en ≤ 4 horas hábiles (RTO) conservando todas las operaciones confirmadas (RPO).", "RF-24 · CAL-05 · CA-23 · CP-26", "Aprobado · verificación pendiente"],
    ["Plan", "Ajuste del plan de 10 a 10.5 semanas por SC-01 (entrega 5 de 1 a 1.5 semanas).", "4.2 · 5.6", "Aprobado"],
]
VERIFY = [
    ["VER-01", "Casos de exactamente 4 horas en el flujo integrado", "CP-16 (CA-16)", "Prototipo: PF-03 y PF-32 pasan", "Pendiente: sistema integrado"],
    ["VER-02", "Reprogramación tardía en el flujo integrado", "CP-23 (CA-24)", "Prototipo v2.2: PF-28 a PF-31 pasan", "Pendiente: sistema integrado"],
    ["VER-03", "Reversión del descuento en el flujo integrado", "CP-25 (CA-22)", "Prototipo: PF-10 y PF-33 pasan", "Pendiente: sistema integrado"],
    ["VER-04", "Prueba de restauración de RF-24: tiempo y recuperación de cita, descuento y saldo", "CP-26 (CA-23)", "No aplica al prototipo (sin servidor)", "Pendiente: entorno de servidor"],
]

def acceptance_quote():
    return '<div class="qa"><div class="q"><span class="h">FUE-08 · Respuesta del cliente al informe rápido v2 · Slack · ' + FAPR + '</span></div><div class="a">' + "".join(f"<p>{x}</p>" for x in ACCEPT_MSG) + '</div></div>'

def decisions_table():
    return table(["Decisión", "Lo que aprueba el cliente", "Dónde se registra", "Estado"], [[f"<b>{a}</b>", b, c, f'<span class="tag tn">{d.upper()}</span>'] for a, b, c, d in DECISIONS], ["12%", "50%", "24%", "14%"])

def verify_table():
    return table(["ID", "Qué pide comprobar el cliente", "Caso", "Evidencia actual", "Estado"], VERIFY, ["9%", "35%", "14%", "24%", "18%"])

def secband(num, title, sub):
    return f'<div class="sec"><div class="secband"><b>{num}</b><span>{title}</span><p>{sub}</p></div>'

CLIENT_MSG = [
    "Hola, equipo. Gracias por preparar la minuta 0.3. Antes de confirmarla, quisiera revisar un cambio. Esta semana varios pacientes cancelaron casi a la hora de su cita y no alcanzamos a ofrecer esos espacios a otras personas. Habíamos planteado trabajar sin penalizaciones, pero me gustaría que revisáramos esa regla para quienes tienen un paquete de sesiones.",
    "Si el paciente cancela con al menos cuatro horas de anticipación, conserva su sesión y el horario queda disponible. Si cancela con menos de cuatro horas o no se presenta, se descuenta una sesión del paquete. Si cancela antes de la cita, el horario queda disponible de inmediato. En el historial debe quedar claro si el descuento fue por cancelación tardía o por inasistencia, y cada cita puede generar un solo descuento.",
    "Si el centro cancela, el paciente conserva su sesión. Recepción debe poder registrar quién canceló para que el sistema aplique la regla correcta.",
    "Las cuatro horas son mi propuesta inicial. ¿Les parece viable? Me ayudaría que me mostraran qué vería recepción en cada caso, incluido un ejemplo de cancelación justo cuatro horas antes. Si esto afecta la siguiente entrega, díganme qué tendrían que ajustar y cuánto trabajo les llevaría.",
    "También quedó abierto el RF-24. ¿Me pueden recordar qué decisión falta y decirme si se relaciona con este cambio? Con eso podemos revisar la actualización y confirmar el alcance en la minuta.",
]

# ---------------- reglas nuevas / modificadas ----------------
RULES_NEW = [
    ["RN-20", "Regla de 4 horas (paquetes)", "Anticipación = inicio de la cita − hora del aviso, en minutos. Si el paciente cancela con <b>240 min o más</b> (incluye exactamente 4 h) conserva la sesión; con <b>239 min o menos</b> se descuenta 1 sesión del paquete como «cancelación tardía». Aplica solo a paquetes de 5 y 10; la sesión individual conserva el manejo actual, sin descuento (PC-10).", "SC-01, FUE-08", N],
    ["RN-07", "Retraso e inasistencia", "El retraso no desplaza la siguiente cita; si recibe atención se consume. Si el paciente <b>con paquete</b> no se presenta, al terminar el tiempo de atención se registra inasistencia y se descuenta 1 sesión como «inasistencia».", "P09, SC-01", M],
    ["RN-21", "Un solo descuento por cita", "Cada cita genera como máximo un consumo válido (atención, cancelación tardía o inasistencia). Un segundo intento se rechaza (ERR-12).", "SC-01", N],
    ["RN-22", "Quién canceló", "Recepción o administración registran si canceló el paciente o el centro. Si cancela el centro, el paciente conserva su sesión y queda pendiente el contacto.", "P10, SC-01", N],
    ["RN-23", "Liberación inmediata", "Toda cancelación (a tiempo, tardía o del centro) libera el bloque de terapeuta y espacio en ese momento para ofrecerlo a otro paciente.", "SC-01", N],
    ["RN-24", "Tipo de descuento visible", "El historial, la ficha de la compra y la agenda indican si cada sesión utilizada fue por atención, cancelación tardía o inasistencia.", "SC-01", N],
    ["RN-25", "Excepción administrativa", "Administración puede revertir un descuento justificado; se conserva el movimiento original y se registra quién hizo la reversión, cuándo y por qué (amplía RN-17).", "P17, FUE-08 (PC-13)", N],
    ["RN-26", "Reprogramación tardía", "Si el paciente pide mover una cita de paquete con menos de 4 h de aviso, la cita original se trata como cancelación tardía (−1 sesión) y la nueva cita usa otra sesión libre. Si el cambio lo solicita el centro, se conserva la sesión. Antes de confirmar se muestra si habrá descuento.", "FUE-08 (PC-11)", N],
    ["RN-27", "Hora del aviso y hora de captura", "La anticipación se calcula con la hora en que avisó el paciente; el sistema guarda también la hora de captura y el responsable. Ej.: cita 14:00, aviso 10:00, captura 10:07 → conserva la sesión.", "FUE-08 (PC-12)", N],
]

RF_CHANGED = [
    ["RF-08 · Cancelar cita", "Cuando recepción o administración registre la cancelación de una cita pendiente, el sistema deberá pedir quién canceló y la hora del aviso, clasificarla (a tiempo, tardía o del centro), liberar el horario de inmediato y aplicar RN-20 a RN-23.", "P09, SC-01", "Alta", M],
    ["RF-11 · Registrar inasistencia", "Cuando el paciente no reciba atención y haya terminado el tiempo de atención, el sistema deberá registrar la inasistencia con motivo y, si la compra es un paquete, descontar 1 sesión de tipo «inasistencia».", "P09, SC-01", "Alta", M],
    ["RF-12 · Cancelación del centro", "Cuando recepción o administración registre que canceló el centro, el sistema no descontará sesión, registrará el motivo y permitirá marcar si el paciente fue contactado.", "P10, SC-01", "Alta", M],
    ["RF-25 · Calcular anticipación", "Cuando se registre una cancelación del paciente, el sistema deberá calcular la anticipación en minutos con el reloj del servidor y mostrarla en formato «h min».", "SC-01", "Alta", N],
    ["RF-26 · Registrar descuento con tipo", "Cuando corresponda un descuento, el sistema deberá crear un único consumo de la compra vinculada con tipo «cancelación tardía» o «inasistencia», responsable y fecha.", "SC-01", "Alta", N],
    ["RF-27 · Vista previa para recepción", "Antes de confirmar una cancelación o inasistencia, el sistema deberá mostrar a recepción la consecuencia (conserva la sesión o −1 sesión), la anticipación y las sesiones libres resultantes.", "SC-01", "Alta", N],
    ["RF-20 · Corregir pagos y consumos", "Se amplía: administración también puede revertir un descuento por cancelación tardía o inasistencia, con motivo, conservando el movimiento original y registrando quién, cuándo y por qué.", "P17, FUE-08", "Media", M],
    ["RF-07 · Reprogramar cita", "Cuando el paciente pida reprogramar una cita de paquete con menos de 4 h de aviso, el sistema deberá mostrar la consecuencia antes de confirmar, tratar la cita original como cancelación tardía y conservar ambas citas vinculadas. Si lo solicita el centro, no descontará.", "P09, FUE-08", "Alta", M],
    ["RF-24 · Respaldar y recuperar", "El sistema deberá conservar todas las operaciones confirmadas (RPO) y recuperar el servicio en un máximo de 4 horas hábiles (RTO). La verificación queda pendiente de la prueba de restauración (CA-23).", "P20, FUE-08", "Alta", M],
]

CA_NEW = [
    ["CA-15", "RN-20", "Paquete; cita a las 14:00", "Avisa a las 08:30 (5 h 30 min)", "Cancelada sin descuento; horario libre; sesiones sin cambio."],
    ["CA-16", "RN-20", "Paquete; cita a las 14:00", "Avisa a las 10:00 (exactamente 4 h · 240 min)", "A tiempo: conserva la sesión; horario libre."],
    ["CA-17", "RN-20, RN-24", "Paquete; cita a las 14:00", "Avisa a las 10:01 (3 h 59 min)", "Cancelación tardía: −1 sesión tipo «cancelación tardía»; horario libre."],
    ["CA-18", "RN-07", "Paquete; cita a las 9:00 sin llegada", "A las 9:50 se registra inasistencia", "−1 sesión tipo «inasistencia»; queda en historial."],
    ["CA-19", "RN-22", "Cita pendiente", "Recepción registra «canceló el centro»", "Sin descuento; motivo guardado; contacto pendiente."],
    ["CA-20", "RN-21", "Cita con descuento aplicado", "Se intenta otro descuento sobre la misma cita", "Rechazo ERR-12; la compra conserva un solo descuento."],
    ["CA-21", "RN-14, RN-20", "Paquete de 5: 2 utilizadas, 1 reservada", "Cancelación tardía de la reservada", "Utilizadas 3, reservadas 0, libres 2."],
    ["CA-22", "RN-25", "Descuento por cancelación tardía", "Administración lo revierte con motivo", "Sesión restituida; movimiento original conservado; se registra quién, cuándo y por qué."],
    ["CA-23", "RF-24, CAL-05", "Operaciones confirmadas (cita, descuento y saldo) y copia de respaldo", "Se simula una falla y se restaura el servicio", "Servicio disponible en ≤ 4 h hábiles; cita, descuento y saldo iguales a los previos a la falla. <b>Verificación pendiente</b> hasta ejecutar la prueba de restauración."],
    ["CA-24", "RN-26", "Paquete; cita a las 14:00; son las 10:30", "El paciente pide reprogramarla", "Vista previa «reprogramación tardía»; la original queda como cancelación tardía (−1); la nueva cita queda reservada. Si lo pide el centro: sin descuento."],
    ["CA-25", "RN-27", "Paquete; cita a las 14:00", "Avisó a las 10:00 y recepción lo registra a las 10:07", "A tiempo: conserva la sesión; se guardan la hora del aviso (10:00) y la de captura (10:07)."],
]

PC_NEW = [
    ["PC-10", "¿La regla de 4 horas aplica también a la <b>sesión individual</b> o solo a paquetes de 5 y 10?", "<b>Decisión del cliente (FUE-08):</b> solo paquetes de 5 y 10; la sesión individual mantiene el manejo actual, sin descuento."],
    ["PC-11", "Si el paciente <b>reprograma</b> con menos de 4 h, ¿cuenta como cancelación tardía?", "<b>Decisión del cliente (FUE-08):</b> sí; la cita original se trata como cancelación tardía. Si lo pide el centro, se conserva la sesión (RN-26)."],
    ["PC-12", "¿Qué hora cuenta: la del <b>aviso del paciente</b> (mensaje de WhatsApp o llamada) o la del registro en el sistema? ¿Quién puede capturar un aviso anterior (por ejemplo, tras un corte de internet o un aviso nocturno)?", "<b>Decisión del cliente (FUE-08):</b> cuenta la hora en que avisó el paciente y se guarda también la de captura (ej.: aviso 10:00, captura 10:07 → conserva) (RN-27)."],
    ["PC-13", "¿Qué excepciones justifican revertir un descuento (emergencia, enfermedad comprobable) y quién las autoriza?", "<b>Decisión del cliente (FUE-08):</b> administración revierte descuentos justificados, conservando el movimiento original y registrando quién, cuándo y por qué (RN-25)."],
]

def cr_rows():
    return [
        ["CR-01", "Nueva regla de 4 horas para paquetes (RN-20)", "1.5, 3.7.2, 5.4", "Sin penalización: cancelar antes del inicio nunca descontaba (RA-06).", "≥ 4 h conserva la sesión; < 4 h descuenta 1 sesión como «cancelación tardía»."],
        ["CR-02", "Inasistencia descuenta en paquetes (RN-07)", "1.5, 3.7.2, 5.4", "Inasistencia sin consumo (P09, RA-07).", "Inasistencia en paquete descuenta 1 sesión como «inasistencia»."],
        ["CR-03", "Un solo descuento por cita (RN-21)", "3.7.2, 3.7.3", "No aplicaba.", "Máximo un consumo válido por cita; ERR-12 ante un segundo intento."],
        ["CR-04", "Recepción registra quién canceló (RN-22, PER-09)", "3.7.1, 5.6", "Solo administración registraba la cancelación del centro.", "Recepción y administración eligen «paciente» o «centro»; centro sin descuento."],
        ["CR-05", "Liberación inmediata del horario (RN-23)", "3.7.2, 5.4", "Implícita.", "Explícita y verificable para toda cancelación."],
        ["CR-06", "Tipo de descuento visible (RN-24)", "3.4, 6.8", "El consumo no tenía tipo.", "Consumo con tipo: atención, cancelación tardía o inasistencia."],
        ["CR-07", "Requisitos funcionales", "3.2", "RF-08, RF-11, RF-12 sin regla de anticipación.", "RF-08, RF-11, RF-12 y RF-20 modificados; nuevos RF-25, RF-26 y RF-27."],
        ["CR-08", "Modelo de datos", "3.4", "Cita y Consumo sin datos de cancelación.", "Cita: canceladaPor, horaAviso, anticipaciónMin, registradoEn. Consumo: tipo."],
        ["CR-09", "Estados y transiciones", "3.7.2, 6.4", "7 estados.", "Nuevo EST-08 «cancelación tardía»; inasistencia con consumo en paquetes."],
        ["CR-10", "Errores", "3.7.3", "ERR-01 a ERR-11.", "Nuevos ERR-12 (segundo descuento), ERR-13 (paciente cancela tras el inicio), ERR-14 (aviso futuro)."],
        ["CR-11", "Criterios y pruebas", "3.8, 3.9", "CA-01 a CA-14; CP-01 a CP-14.", "Nuevos CA-15 a CA-22 y CP-15 a CP-22 (incluye el límite exacto de 4 h)."],
        ["CR-12", "Alcance y versiones", "1.2, 2.6, 5.2", "Penalización por inasistencia «pospuesta».", "Penalización para paquetes pasa al primer incremento."],
        ["CR-13", "Consecuencias para el cliente", "1.6", "CE-05 «Sin penalización».", "CE-05 reescrito y nuevos CE-10 a CE-12."],
        ["CR-14", "Pendientes y RF-24", "1.4, 1.7, 3.9, 5.8", "PC-01 a PC-09.", "Nuevos PC-10 a PC-13; RF-24 explicado y propuesta de RPO/RTO."],
        ["CR-15", "Prototipo v2", "6", "Cancelación sin vista previa.", "Diálogo «¿quién cancela?», vista previa, simulador, etiquetas e indicador de descuentos."],
        ["CR-16", "Plan de desarrollo", "4.2, 4.3", "10 semanas.", "Entrega 5 +0.5 semana; esfuerzo ≈ 26 h-persona; riesgo nuevo de disputas por hora de aviso."],
        ["CR-17", "Excepción administrativa (propuesta)", "3.7.2", "Solo corrección de consumos por atención.", "Administración puede revertir descuentos con motivo (RN-25). Requiere aprobación."],
        ["CR-18", "Metadatos", "Portada, historial", "SRS 0.3 y minuta 0.3 · 3 nov 2026.", f"SRS 0.4 y minuta 0.4 · {FECHA}; fuente FUE-07."],
    ]

def cases_table():
    return table(["Caso", "Situación (cita a las 14:00 de un paquete)", "Qué ve recepción antes de confirmar", "Resultado"], [
        ["A", "Avisa a las 08:30 (5 h 30 min)", '<div class="verdict v-ok"><b>A tiempo · 5 h 30 min de anticipación</b><br>Conserva su sesión; el horario queda disponible de inmediato.</div>', "Sin descuento"],
        ["B", "Avisa a las <b>10:00</b> (exactamente 4 h)", '<div class="verdict v-ok"><b>A tiempo · 4 h 00 min de anticipación</b><br>Cumple la regla de al menos 4 horas (240 min o más).</div>', "Sin descuento"],
        ["C", "Avisa a las 10:01 (3 h 59 min)", '<div class="verdict v-red"><b>Cancelación tardía · 3 h 59 min</b><br>Se descuenta 1 sesión de Paquete de 5 (COM-004). Horario disponible de inmediato.</div>', "−1 sesión «cancelación tardía»"],
        ["D", "No se presenta (registro a las 14:50)", '<div class="verdict v-red"><b>Inasistencia · se descuenta 1 sesión</b><br>El historial lo registra como «inasistencia».</div>', "−1 sesión «inasistencia»"],
        ["E", "Cancela el centro (terapeuta enfermo)", '<div class="verdict v-blue"><b>Canceló el centro · sin descuento</b><br>Conserva su sesión. Pendiente: contactar al paciente.</div>', "Sin descuento"],
        ["F", "Sesión individual, avisa 1 h antes", '<div class="verdict v-warn"><b>Tardía · sesión individual</b><br>Manejo actual aprobado (PC-10): no se descuenta.</div>', "Aprobado"],
    ], ["6%", "24%", "50%", "20%"])

def timeline():
    return '''<div class="timeline"><div style="flex:4;background:#1d7a45">Aviso hasta las 10:00 → conserva la sesión</div><div style="flex:3.9;background:#a33636">10:01 a 13:59 → cancelación tardía (−1)</div><div style="flex:.9;background:#0b0f17">14:00 inicio</div><div style="flex:1.1;background:#5b6270">después: inasistencia (−1)</div></div>
<p class="small" style="text-align:center">Ejemplo para una cita a las 14:00. El límite incluye el minuto exacto de las 4 horas.</p>'''

def effort_table():
    return table(["Actividad", "Detalle", "Horas-persona"], [
        ["Modelo de datos", "Campos de cita (quién canceló, hora del aviso, anticipación) y tipo de consumo", "3"],
        ["Reglas", "Cálculo de anticipación, descuento único, inasistencia en paquetes, reversión", "6"],
        ["Interfaz de recepción", "Diálogo «¿quién cancela?» con vista previa; etiquetas en agenda, ficha y compra", "6"],
        ["Historial y consultas", "Tipo de descuento en Movimientos e indicador del día", "3"],
        ["Pruebas", "CP-15 a CP-22, incluidos los límites 4:00 y 3:59", "5"],
        ["Documentación", "SRS 0.4, minuta 0.4, guía de interfaz", "3"],
        ["<b>Total</b>", "", "<b>≈ 26 h-persona</b>"],
    ], ["24%", "60%", "16%"])

def rf24_block():
    return f"""<h3>RF-24 · Respaldar y recuperar la información: qué decisión falta</h3>
<p>RF-24 está <b>pendiente</b> porque en P20 el cliente pidió que el equipo propusiera el respaldo, pero no se han fijado dos valores que solo el cliente puede aceptar:</p>
{table(["Decisión", "Pregunta para el cliente", "Propuesta del equipo"], [
    ["RPO · pérdida máxima", "¿Cuánta información confirmada estaría dispuesto a volver a capturar después de una falla?", "Ninguna operación confirmada se pierde: registro continuo de operaciones + copia completa cada noche, guardada fuera del servidor."],
    ["RTO · tiempo de recuperación", "¿Cuánto tiempo puede operar el centro con notas en papel antes de que el sistema deba volver?", "Restablecer en un máximo de 4 horas hábiles; prueba de restauración durante el periodo de pruebas."],
    ["Responsable", "¿Quién autoriza una restauración?", "Administración, con registro en Movimientos."],
], ["20%", "42%", "38%"])}
<p><b>¿Se relaciona con el cambio?</b> Sí, de forma indirecta. No bloquea la regla de 4 horas, pero la vuelve más importante:</p>
<ul><li>Un descuento ahora afecta el saldo de sesiones del paciente. Perder un registro de cancelación tardía (o duplicarlo al reintentar tras un corte) significaría cobrar de más o de menos; por eso RN-21 y la clave única por operación (INT-07) son obligatorias.</li>
<li>La regla depende de la <b>hora del aviso</b>. Si hay un corte de internet (P20), recepción toma nota y captura después; el sistema debe guardar la hora del aviso y la del registro (PC-12).</li></ul>
{note("Recomendación: aprobar la regla de 4 horas ahora y cerrar RF-24 en la misma revisión de la minuta 0.4, aceptando o ajustando la propuesta de RPO/RTO.", "ok")}"""

def answer_block():
    """Respuestas directas al mensaje del cliente."""
    return f"""<h3>1. ¿Es viable la regla de 4 horas?</h3>
<p><b>Sí.</b> Se implementa con los datos que el sistema ya maneja (inicio de la cita, compra vinculada y reloj del servidor) y ya funciona en el prototipo v2. Recomendamos aprobarla con tres precisiones:</p>
<ul><li><b>Límite exacto:</b> 4 horas = 240 minutos. Un aviso con exactamente 4 h 00 min conserva la sesión; con 3 h 59 min se descuenta.</li>
<li><b>Citas tempranas:</b> para las citas de 9:00 y 10:00 el límite cae a las 5:00 y 6:00, con el centro cerrado. Proponemos que cuente la hora del mensaje de WhatsApp o del aviso telefónico, que recepción captura al abrir (PC-12).</li>
<li><b>Alcance:</b> aplica a paquetes de 5 y 10 sesiones. Falta confirmar la sesión individual (PC-10) y la reprogramación tardía (PC-11).</li></ul>
{timeline()}
<h3>2. Qué verá recepción en cada caso</h3>{cases_table()}
<h3>3. Impacto en la siguiente entrega y trabajo necesario</h3>
<p>Afecta las entregas <b>5 · Asistencia y cambios de cita</b> y <b>6 · Paquetes y control de sesiones</b>. Como aún no se construyen, no hay retrabajo de código: se ajusta su diseño antes de iniciarlas.</p>
{effort_table()}
<p><b>Efecto en el calendario:</b> unas 26 horas-persona (≈ 1.5 días del equipo de cuatro). La entrega 5 pasa de 1 a 1.5 semanas y la entrega 6 se recorre medio sprint: el plan va de 10 a 10.5 semanas. Si el cambio se aprueba antes de iniciar la entrega 5, el retraso puede absorberse.</p>"""
