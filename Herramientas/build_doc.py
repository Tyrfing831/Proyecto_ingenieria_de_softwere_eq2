from content import *

TEAM = [["Sánchez Aguilar Luis Angel", "Líder y desarrollador", "Coordina el trabajo, formuló las preguntas de la entrevista y firma el entregable."],
        ["López Osorio Haniel", "Administrador y desarrollador", "Administra la información del proyecto y participa en el desarrollo."],
        ["Martínez Cesar Zaid", "Desarrollador", "Participa en el desarrollo y la documentación."],
        ["Álvarez Olivera Irving Damian", "Desarrollador", "Participa en el desarrollo y la documentación."]]

def cover(title, sub, items):
    return f"""<div class="cover"><div><div style="display:flex;gap:14px;align-items:center"><img src="{uri(IMG/'p1_0.png')}" style="width:24mm;background:#fff;border-radius:4px;padding:2px">
<div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca<br>Ingeniería en Computación · Ingeniería de software<br><b style="color:#4d8de6">GRUPO 502-B · EQUIPO 2</b></div></div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">{title}</div><div class="vpill">VERSIÓN 2 · SRS 0.4 · {FECHA}</div><p style="color:#b9c4d6;margin-top:5mm">{sub}</p></div>
<div class="box"><b>INTEGRANTES</b><p style="margin:3px 0 6px;color:#dfe6f2">{' · '.join(t[0] for t in TEAM)}</p>
<b>DOCENTE</b><p style="margin:3px 0 6px;color:#dfe6f2">Mario Alberto Moreno Rocha</p><b>CLIENTE (SIMULADO)</b><p style="margin:3px 0 6px;color:#dfe6f2">Miguel Herrera, administrador del centro</p>
<b>INCLUYE</b><p style="margin:3px 0 0;color:#dfe6f2">{items}</p></div></div>"""

LEGEND = note(f'Las filas en <span style="background:#e9f6ee;padding:0 3px">verde</span> son nuevas y las de <span style="background:#fff4e0;padding:0 3px">ámbar</span> fueron modificadas en la versión 2 por la solicitud de cambio SC-01 (FUE-07). Etiquetas: {tag(C)} lo dijo el cliente · {tag(S)} propuesta del equipo · {tag(P)} falta decidir · {tag(N)} {tag(M)} cambio de v2.')

def presentacion():
    b = '<div class="sec"><h1>Presentación</h1><h2>Resumen del proyecto</h2>'
    b += '<p><b>Rehabilita Agenda</b> es una aplicación web de uso interno para un centro de rehabilitación. Reúne pacientes, citas con terapeutas, paquetes de sesiones y pagos, para que recepción, terapeutas y administración trabajen con la misma información.</p>'
    b += '<div class="cols"><div><h4>El problema que describió el cliente</h4><ul><li>Horarios encimados y citas que no pueden atenderse al mismo tiempo.</li><li>Cancelaciones que no se actualizan en la agenda.</li><li>Diferencias entre sesiones que se creen disponibles y las realmente utilizadas.</li><li>Abonos cuya referencia se pierde.</li><li><b>Nuevo (v2):</b> cancelaciones de último momento que dejan espacios sin ofrecer a otros pacientes.</li></ul></div>'
    b += '<div><h4>Qué entrega la primera versión</h4><div class="cols"><div class="card"><b>Pacientes</b>Datos y aviso de duplicados.</div><div class="card"><b>Agenda sin empalmes</b>Terapeuta y espacio; bloques de 1 h.</div><div class="card"><b>Asistencia y cambios</b>Llegada, cancelación, reprogramación, inasistencia.</div><div class="card"><b>Regla de 4 horas</b>Descuento por cancelación tardía o inasistencia en paquetes.</div><div class="card"><b>Paquetes y pagos</b>Sesiones por compra, abonos y saldos.</div><div class="card"><b>Roles e historial</b>Permisos y correcciones con motivo.</div></div></div></div>'
    b += '<h2>Introducción</h2><p>El cliente identificó empalmes de horarios, cancelaciones sin actualizar, diferencias en sesiones disponibles y pérdida de referencias de abonos. La agenda comprobará la disponibilidad del profesional y del espacio; el control de paquetes distinguirá sesiones adquiridas, utilizadas y comprometidas; y cada pago quedará asociado a una compra. En la versión 2 se incorpora la <b>regla de 4 horas</b> solicitada por el cliente tras revisar la minuta 0.3: los pacientes con paquete conservan su sesión si cancelan con al menos 4 horas; con menos tiempo o si no se presentan, se descuenta una sesión. El <b>30 de noviembre de 2026</b> el cliente aprobó formalmente la regla y las decisiones PC-10 a PC-13 (FUE-08); el prototipo se actualizó a la versión 2.2 y la sección 07 reúne las evidencias de «Construir y validar».</p>'
    b += note("<b>Límites desde el inicio.</b> La aplicación no determina tratamientos ni procesa cargos bancarios reales; únicamente registra pagos. El expediente clínico queda fuera de la primera versión (pendiente de confirmación, PC-08).")
    b += '<h2>Equipo y roles</h2>' + table(["Integrante", "Rol", "Participación"], TEAM, ["30%", "24%", "46%"])
    b += table(["Parte interesada", "Papel", "Relación con el documento"], [["Mario Alberto Moreno Rocha", "Docente y cliente simulado", "Evalúa el trabajo y responde en el papel de Miguel Herrera."], ["Miguel Herrera (personaje)", "Administrador del centro", "Representa las necesidades del centro; perfil complaciente."], ["Recepción, terapeutas y administración", "Usuarios previstos", "Usarán la aplicación con cuentas individuales."]], ["30%", "24%", "46%"])
    b += '<h2>Cómo leer este documento</h2>' + LEGEND
    b += table(["Código", "Significado", "Código", "Significado"], [["FUE", "Fuente o evidencia", "RF · INT · DAT", "Requisito funcional · interfaz · datos"], ["P01–P20", "Preguntas y respuestas", "RN · PER · EST · ERR", "Regla · permiso · estado · error"], ["AC", "Aclaración o acuerdo", "REN · CAL · RES", "Rendimiento · calidad · restricción"], ["PC · PEN", "Pregunta complementaria · pendiente", "CA · CP", "Criterio de aceptación · caso de prueba"], ["RA · RP · CE", "Regla de agenda · de paquetes · consecuencia", "SC · CR", "Solicitud de cambio · cambio realizado (v2)"], ["COR · AJ", "Corrección del prototipo · ajuste de prueba", "VER", "Verificación pendiente pedida por el cliente"]]) + '<h3>Estructura del documento</h3>' + table(["Sección", "Contenido"], [["01", "Entrevista, acuerdos, solicitud SC-01, respuesta del equipo y aceptación formal del cliente (1.11)."], ["02", "SRS 0.4 aprobado: requisitos, reglas, permisos, estados, criterios y casos de prueba."], ["03 · 04", "Método y métricas de calidad · plan de desarrollo, impacto de SC-01 y riesgos."], ["05", "Minuta de alcance 0.4 aprobada, con las decisiones del cliente (5.10)."], ["06", "Prototipo v2.2: las cinco tareas del proceso principal (6.0), UML, funciones e interfaz."], ["07", "Construir y validar: evidencias de la evaluación y condición para avanzar."], ["Cierre · A · B", "Referencias y declaración de IA · cambios CR-01 a CR-18 aprobados · informe completo de pruebas."]], ["16%", "84%"])
    return b + '</div>'

P_QA = [
 ("P01 · Operación actual", "¿Puede describir cómo atienden actualmente a un paciente, desde que solicita una cita hasta que registran la sesión y su pago? ¿En qué pasos ocurren más errores o confusiones?", "Los pacientes nos llaman, escriben por WhatsApp o vienen a recepción. Revisamos la agenda, buscamos un horario y anotamos la cita. Cuando llegan, recepción registra su asistencia; el terapeuta confirma que recibieron la sesión y después revisamos pagos y sesiones disponibles. Las confusiones más frecuentes son horarios encimados, cancelaciones que no se actualizan y diferencias entre las sesiones que creemos que quedan y las que realmente se utilizaron. También se nos pierden las referencias de algunos abonos."),
 ("P02 · Datos del paciente", "¿Qué datos y medios de contacto deben registrar de cada paciente? ¿Cuáles son obligatorios y cómo distinguen pacientes con el mismo nombre o evitan registros duplicados?", "Dejemos obligatorios nombre completo, fecha de nacimiento y un teléfono. Correo electrónico y teléfono alternativo pueden ser opcionales. Que cada paciente tenga un identificador generado por el sistema. Si coinciden nombre y fecha de nacimiento, muéstrennos una advertencia para revisar también el teléfono. No unan registros automáticamente: podemos tener personas distintas con datos parecidos."),
 ("P03 · Registro de citas y acceso", "¿Quién solicita y quién registra las citas? ¿El sistema será utilizado únicamente por el personal o esperan que los pacientes también tengan acceso?", "El paciente solicita la cita y recepción la registra. Para esta primera versión solamente nuestro personal utilizará el sistema; los pacientes no necesitan cuenta ni acceso directo."),
 ("P04 · Asignación de terapeuta", "¿Cómo se determina qué terapeuta corresponde a cada paciente? ¿Puede atenderlo otro terapeuta y quién autoriza ese cambio?", "Administración confirma con el personal del centro quién atenderá al paciente y recepción registra esa asignación. La aplicación no necesita decidir qué tratamiento corresponde. Sí puede atenderlo otro terapeuta, pero administración debe confirmar el cambio con ambos profesionales y con el paciente. Conservemos quién autorizó y el motivo."),
 ("P05 · Duración de sesiones", "¿Cuánto dura cada tipo de sesión? ¿La duración puede variar y necesitan dejar tiempo entre citas?", "Para simplificar esta primera versión, manejemos un solo servicio: sesión individual de rehabilitación de 50 minutos, más 10 minutos antes de la siguiente cita para preparar el espacio. Así reservamos bloques de una hora. Otros servicios o duraciones los dejaríamos para un acuerdo posterior."),
 ("P06 · Horarios y ausencias", "¿Cómo se establecen los horarios disponibles de cada terapeuta, incluyendo descansos, ausencias y días no laborables? ¿Quién puede modificarlos?", "Para el prototipo, trabajemos de lunes a viernes, de 9:00 a 18:00, con descanso de 13:00 a 14:00. Cada terapeuta podrá tener ausencias o bloques no disponibles. Administración modifica esos horarios. Si un cambio afecta citas existentes, que el sistema nos lo señale y nos permita reorganizarlas; no quisiera que desaparecieran sin avisarnos."),
 ("P07 · Capacidad simultánea", "Además del terapeuta, ¿qué limita la atención simultánea: espacios, equipos u otros recursos? ¿Cuántos pacientes pueden atenderse al mismo tiempo en cada caso?", "Representemos tres terapeutas y dos espacios de atención. Podemos atender como máximo a dos pacientes al mismo tiempo, con un terapeuta y un espacio disponibles para cada uno. Para comenzar no necesitamos administrar equipos adicionales. Me parece suficiente evitar conflictos de terapeuta y de espacio, incluyendo los diez minutos de preparación."),
 ("P08 · Condiciones de reserva", "¿Qué reglas adicionales existen para reservar? Por ejemplo, anticipación mínima o máxima, citas del mismo día o atención con prioridad.", "Aceptemos citas del mismo día si hay disponibilidad y reservas hasta treinta días después. No necesitamos prioridades automáticas en esta versión. Recepción elige entre los horarios disponibles; no debe poder encimar una cita aunque el paciente insista."),
 ("P09 · Cancelaciones, cambios y retrasos", "¿Qué reglas aplican al cancelar o reprogramar? ¿Hay un plazo y qué ocurre cuando el paciente llega tarde o no asiste?", "Para comenzar, permitamos cancelar o reprogramar antes de la hora de inicio sin descontar sesiones. Conservemos la cita original y el motivo del cambio. Si el paciente llega tarde, puede recibir atención durante el tiempo que quede de su horario, si el terapeuta confirma que puede atenderlo. No se recorre la siguiente cita. Si no recibe atención, registramos inasistencia y, en esta versión inicial, no descontamos sesión. Quiero revisar cómo funciona esto antes de establecer penalizaciones. <b>[Sustituida parcialmente por SC-01, sección 1.9]</b>"),
 ("P10 · Cancelación por parte del centro", "Si falta un terapeuta o el centro cancela la atención, ¿qué sucede con las citas afectadas, quién las reorganiza y quién informa al paciente?", "Administración identifica las citas afectadas y recepción contacta a los pacientes por teléfono o WhatsApp para acordar otro horario. No descontamos sesiones cuando cancela el centro. Registren el motivo y si el paciente ya fue contactado. No necesitamos que la aplicación envíe mensajes automáticamente."),
 ("P11 · Paquetes y precios", "¿Qué paquetes ofrecen y qué incluye cada uno? Cantidad de sesiones, servicios permitidos, precio y posibles diferencias entre paquetes.", "Para las pruebas podemos utilizar estos precios de ejemplo: sesión individual, $400; paquete de cinco sesiones, $1,800; paquete de diez sesiones, $3,400. Todos corresponden al mismo servicio de 50 minutos. Son importes para el proyecto, no necesitan investigar precios reales ni conectar una pasarela de cobro."),
 ("P12 · Vigencia", "¿Los paquetes tienen vigencia? Si la tienen, ¿desde cuándo se calcula y qué ocurre con las sesiones no utilizadas al vencer?", "En la primera versión manejemos los paquetes sin vencimiento. Me gustaría revisar más adelante si necesitamos agregar vigencia y desde cuándo contarla. Por ahora no inventen una fecha de caducidad ni eliminen sesiones por el paso del tiempo."),
 ("P13 · Descuento de sesiones", "¿En qué momento debe descontarse una sesión del paquete? ¿Qué ocurre con ese descuento cuando hay cancelación, reprogramación, llegada tarde o inasistencia, tanto del paciente como del centro?", "Descontamos una sesión cuando el terapeuta confirma que la atención terminó. Una cita reservada todavía no cuenta como sesión utilizada. Eso sí, evitemos comprometer más sesiones de las que tiene el paciente: al reservar, consideren también sus citas futuras pendientes. Una cancelación libera esa reserva, sin registrar consumo. La llegada tarde cuenta como sesión utilizada si efectivamente recibió la atención en las condiciones acordadas. Cancelaciones e inasistencias no consumen sesiones en esta primera versión. <b>[Sustituida parcialmente por SC-01]</b>"),
 ("P14 · Varios paquetes y transferencias", "¿Un paciente puede tener varios paquetes activos o compartirlos o transferirlos? Si tiene varios, ¿cómo deciden cuál utilizar primero?", "Podemos permitir varios paquetes con sesiones disponibles para un mismo paciente. Utilicemos primero el adquirido más antiguo que todavía tenga saldo de sesiones. Inicialmente los paquetes son personales, sin compartirlos ni transferirlos. Si después necesitamos otra modalidad, se las solicitaré como cambio."),
 ("P15 · Sesiones disponibles y adeudos", "¿Se permite reservar o recibir atención sin sesiones disponibles, con un paquete vencido o con adeudos? ¿Quién puede autorizar una excepción?", "Para confirmar una cita, el paciente debe tener una sesión disponible en un paquete o una sesión individual registrada. Si no tiene, recepción puede registrar la adquisición antes de reservar. Sí podemos atender pacientes con saldo monetario pendiente si administración lo autoriza y registra el motivo. No permitamos consumir más sesiones de las adquiridas."),
 ("P16 · Pagos y abonos", "¿Qué datos necesitan registrar de cada pago y cómo se relaciona con un paquete o sesión? ¿Aceptan abonos y cómo determinan el saldo pendiente?", "Sí aceptamos abonos. Registremos paciente, paquete o sesión individual a la que se aplica, importe, fecha, medio de pago, referencia cuando exista y quién lo registró. Podemos usar efectivo, transferencia y tarjeta como medios registrados, sin procesar cobros reales. El saldo será el precio acordado al adquirir el paquete menos los pagos válidos aplicados. Un paciente puede tener varias compras, así que necesitamos identificar cuánto debe en cada una."),
 ("P17 · Precios, descuentos y correcciones", "¿Quién puede modificar precios, aplicar descuentos o corregir pagos y sesiones? ¿Qué motivo e historial debe conservarse y cómo afectan los cambios a paquetes ya adquiridos?", "Administración podrá cambiar los precios para compras futuras. Los paquetes ya adquiridos conservan su precio y condiciones originales. Dejemos los descuentos comerciales fuera de esta primera versión. Recepción registra pagos; administración autoriza sus correcciones y las de sesiones consumidas. En una corrección deben conservarse el dato anterior, el nuevo, responsable, fecha y motivo. Los pagos y consumos no se borran para hacerlos desaparecer."),
 ("P18 · Consultas diarias", "¿Qué consultas o resúmenes son indispensables para trabajar diariamente? ¿Necesitan exportarlos o imprimirlos, y quién podrá hacerlo?", "Necesitamos la agenda del día por terapeuta y espacio, pacientes que llegaron o faltaron, sesiones adquiridas, utilizadas y disponibles, citas futuras y saldos pendientes. El terapeuta consulta su agenda y confirma sus atenciones. Recepción necesita agenda y datos administrativos de los pacientes. Administración consulta toda la operación del centro. Por ahora podemos trabajar en pantalla. Impresión y exportación pueden quedar fuera."),
 ("P19 · Dispositivos y usuarios", "¿En qué dispositivos y lugares utilizarán el sistema? ¿Cuántos usuarios lo usarán simultáneamente y qué limitaciones de equipo o instalación existen?", "Pensemos en una aplicación web para la computadora de recepción, la computadora de administración y una tableta compartida por los terapeutas. Estimemos tres usuarios simultáneos. Cada persona debe identificarse con su propia cuenta aunque compartan un dispositivo. No necesitamos instalaciones especiales ni aplicaciones separadas."),
 ("P20 · Internet e interrupciones", "¿Qué tan estable es internet y qué tareas necesitan continuar si falla? ¿Cuánto tiempo de interrupción y cuánta pérdida de registros podrían tolerar?", "Internet suele funcionar, aunque tenemos cortes ocasionales. Durante uno podemos tomar notas provisionales y capturarlas después; no necesitamos funcionamiento sin conexión en esta primera versión. La aplicación debe avisar claramente si una operación no quedó confirmada. Al volver la conexión, necesitamos comprobar qué se guardó antes de repetir un pago o una sesión. No quisiera perder registros que el sistema ya confirmó. No tengo medidos nuestros cortes ni puedo fijarles un tiempo máximo de recuperación con fundamento. Propongan cómo respaldarán y recuperarán la información y qué límites tendrá el entorno de prueba."),
]

def evidencia():
    b = secband("01", "Evidencia de entrevistas en Slack", "Preguntas del equipo, respuestas del cliente, acuerdos, pendientes y la nueva solicitud de cambio SC-01.")
    b += '<h2>1.1 Contexto, participantes y referencias</h2><p>La entrevista se realizó por escrito en el espacio de Slack <b>502_B_2</b> (fihl.slack.com). Luis Angel Sánchez Aguilar publicó veinte preguntas el 3 de noviembre de 2026 a las 01:59; Mario A. Moreno Rocha respondió ese día a las 07:04 en el papel de Miguel Herrera. Después de recibir la minuta 0.3, el cliente envió la solicitud de cambio SC-01 (FUE-07).</p>'
    b += table(["ID", "Fuente", "Autor y fecha", "Mensaje original"], [
        ["FUE-01", "Planteamiento inicial: problema, capacidades, roles y exclusión de cobros reales.", "Mario A. Moreno Rocha · 31 oct 2026, 21:55", "fihl.slack.com/archives/D0C0WT1RB19/p1793505356113439"],
        ["FUE-02", "Preguntas del equipo (P01 a P20).", "Luis Angel Sánchez Aguilar · 3 nov 2026, 01:59", "fihl.slack.com/archives/D0C0WT1RB19/p1793692749365859"],
        ["FUE-03", "Respuestas y aceptación para preparar el prototipo.", "Cliente · 3 nov 2026, 07:04", "fihl.slack.com/archives/D0C0WT1RB19/p1793711060058829"],
        {"cls": "new", "cells": ["FUE-07", "Solicitud de cambio SC-01 sobre la minuta 0.3: regla de 4 horas para paquetes y pregunta sobre RF-24.", "Cliente (Miguel Herrera) · posterior a la minuta 0.3", "Mensaje de Slack · enlace por registrar al aprobar"]},
    ], ["9%", "41%", "24%", "26%"])
    b += '<h2>1.2 Preguntas realizadas y respuestas del cliente</h2><p class="small">Respuestas transcritas sin cambios (FUE-03). Las marcadas como sustituidas se actualizan con SC-01.</p>'
    for t, q, a in P_QA:
        b += f'<div class="qa"><div class="q"><span class="h">{t}</span> · {q}</div><div class="a">{a}</div></div>'
    b += note("<b>Cierre de FUE-03:</b> «¡Muchas gracias! Me parecen bien estas reglas para preparar el prototipo. Inclúyanlas en la minuta y señalen cualquier dependencia o dificultad que yo esté pasando por alto». La aceptación es para prototipar; no aprueba la minuta ni el software (PEN-01).")
    b += '<h2>1.3 Aclaraciones y acuerdos obtenidos</h2>' + table(["ID", "Tema", "Acuerdo", "Sustento"], [
        ["AC-01", "Datos", "Nombre, nacimiento y teléfono obligatorios; identificador del sistema; advertencia de duplicados sin fusión; solo personal.", "P02, P03"],
        ["AC-02", "Agenda", "Bloque de 1 h (50 + 10); L–V 9–18 con descanso 13–14; 3 terapeutas, 2 espacios, máximo 2 simultáneos.", "P05–P08"],
        {"cls": "chg", "cells": ["AC-03", "Cambios de atención", "Administración confirma cambios de terapeuta. Las cancelaciones conservan motivo y cita original; <b>recepción registra quién canceló</b>. Cancelación del centro con contacto manual.", "P04, P09, P10, SC-01"]},
        {"cls": "chg", "cells": ["AC-04", "Sesiones", "Reservar compromete; confirmar consume. <b>En paquetes, cancelación con menos de 4 h o inasistencia descuentan 1 sesión</b> (un solo descuento por cita); a tiempo o del centro no descuentan.", "P09, P13, SC-01"]},
        ["AC-05", "Paquetes", "Personales, sin vencimiento ni transferencias; se usa primero la compra más antigua con disponibilidad.", "P11–P14"],
        ["AC-06", "Adeudos y pagos", "Adeudo autorizado por administración con motivo; abonos por compra, medio y referencia, sin cobros.", "P15, P16"],
        ["AC-07", "Precios e historial", "Precios nuevos solo para compras futuras; correcciones con anterior, nuevo, responsable, fecha y motivo.", "P17"],
        ["AC-08", "Uso y consultas", "Cuenta propia; 3 usuarios; consultas en pantalla según rol; sin impresión ni exportación.", "P18, P19"],
        ["AC-09", "Interrupciones", "Sin uso sin conexión; notas provisionales; distinguir lo confirmado; respaldo propuesto por el equipo.", "P20"],
        {"cls": "new", "cells": ["AC-10", "Regla de 4 horas", "Propuesta inicial del cliente: 4 h. Horario liberado de inmediato al cancelar. El historial distingue cancelación tardía e inasistencia.", "SC-01"]},
    ], ["8%", "16%", "62%", "14%"])
    b += '<h2>1.4 Preguntas complementarias</h2>' + table(["ID", "Pregunta propuesta", "Origen y motivo"], [
        ["PC-01", "¿Qué funciones deben estar en la primera entrega y en qué orden prefiere revisarlas?", "Prioridades y etapas."],
        ["PC-02", "¿Con qué frecuencia y quiénes revisan avances; quién confirma acuerdos?", "Revisiones."],
        ["PC-03", "Si solicita un cambio tras acordar una entrega, ¿quién lo aprueba y cómo revisamos su efecto?", "Control de cambios (aplicado por primera vez con SC-01)."],
        ["PC-04", "¿Quién puede cancelar, reprogramar, modificar pacientes, consultar pagos y autorizar excepciones? ¿Qué pasa con cuentas de quien deja el centro?", "Matriz de permisos."],
        ["PC-05", "¿Cuánto tiempo se conservan datos de pacientes, pagos y movimientos; qué se recupera primero?", "Conservación y respaldo (ligado a RF-24)."],
        ["PC-06", "¿Qué debe demostrar la primera entrega para aceptarla y quién participa?", "Aceptación."],
        ["PC-07", "¿Trabajamos solo con los dispositivos actuales o pueden ajustarse?", "Hardware."],
        ["PC-08", "¿Confirma que el expediente clínico queda fuera?", "Exclusión clínica."],
        ["PC-09", "¿Cómo se resuelven sobrepagos o devoluciones y quién autoriza?", "Excepciones de pagos."],
    ] + [{"cls": "new", "cells": r} for r in PC_NEW], ["8%", "60%", "32%"])
    b += '<h2>1.5 Reglas de agenda y paquetes de sesiones</h2>'
    b += fig(IMG / "diag_102.png" if False else IMG / "diag_55.png", "") if False else ""
    b += table(["ID", "Regla", "Sustento"], [
        ["RA-01", "Sesión de 50 min + 10 de preparación; el siguiente paciente no se agenda en ese bloque.", "P05, P07"],
        ["RA-02", "L–V 9:00–18:00; sin atención 13:00–14:00. Administración registra ausencias.", "P06"],
        ["RA-03", "Cada cita requiere terapeuta y espacio libres; máximo 2 simultáneos; no se fuerza un empalme.", "P07, P08"],
        ["RA-04", "Citas desde hoy hasta 30 días; sin prioridades automáticas.", "P08"],
        ["RA-05", "Administración confirma la asignación o cambio de terapeuta; recepción la registra.", "P04"],
        {"cls": "chg", "cells": ["RA-06", "Cancelación o reprogramación antes del inicio: conserva cita original y motivo y <b>libera el horario de inmediato</b>. En paquetes, si la cancelación del paciente ocurre con <b>menos de 4 h</b>, se descuenta 1 sesión («cancelación tardía»); con 4 h o más, sin descuento.", "P09, SC-01"]},
        {"cls": "chg", "cells": ["RA-07", "El retraso no desplaza la siguiente cita. Si no hay atención se registra inasistencia; <b>en paquetes descuenta 1 sesión</b> («inasistencia»).", "P09, SC-01"]},
        {"cls": "chg", "cells": ["RA-08", "Si cancela el centro (registrado por recepción o administración), no se descuenta; se guarda motivo y estado de contacto; sin mensajes automáticos.", "P10, SC-01"]},
        ["RA-09", "Un cambio de horario que afecte citas las señala para reorganizarlas; no las elimina.", "P06"],
        {"cls": "new", "cells": ["RA-10", "Cada cita genera como máximo un descuento; el historial indica su tipo.", "SC-01"]},
    ], ["8%", "78%", "14%"])
    b += table(["ID", "Regla de paquetes", "Sustento"], [
        ["RP-01", "Sesión $400; paquete de 5 $1,800; paquete de 10 $3,400 (ejemplo).", "P11"],
        ["RP-02", "Personales; sin transferencia ni vencimiento.", "P12, P14"],
        ["RP-03", "Se usa primero la compra más antigua con disponibilidad.", "P13, P14"],
        ["RP-04", "Para confirmar una cita debe existir una sesión libre; reservar compromete, confirmar consume.", "P13, P15"],
        {"cls": "chg", "cells": ["RP-05", "No se comprometen ni consumen más sesiones de las adquiridas. Cancelar a tiempo libera la reserva sin consumo; <b>la cancelación tardía y la inasistencia convierten la reserva en una sesión utilizada</b> del tipo correspondiente.", "P13, SC-01"]},
        ["RP-06", "El adeudo monetario es por compra; administración autoriza atención con adeudo; no crea sesiones.", "P15, P16"],
        ["RP-07", "Saldo = precio acordado − pagos válidos de la compra.", "P16"],
        ["RP-08", "Precios nuevos solo para compras futuras; correcciones con historial; nada se borra.", "P17"],
    ], ["8%", "78%", "14%"])
    b += note("Relaciones de consistencia: <b>restantes</b> = adquiridas − utilizadas; <b>libres</b> = adquiridas − utilizadas − comprometidas. Una cancelación tardía o inasistencia en paquete suma 1 a utilizadas y resta 1 a comprometidas: las libres no cambian.")
    b += '<h2>1.6 Consecuencias para el cliente y revisión del prototipo</h2>' + table(["ID", "Tema", "Consecuencia que se explicará al cliente", "Sustento"], [
        ["CE-01", "Capacidad", "Con dos espacios, una tercera reserva en el mismo bloque se rechaza.", "RA-03"],
        ["CE-02", "Preparación", "Una atención de 9:00 ocupa el espacio hasta 10:00.", "RA-01"],
        ["CE-03", "Reservar no consume", "Compra de 5 con 2 utilizadas y 2 pendientes: 3 restantes, 1 libre.", "RP-04, RP-05"],
        ["CE-04", "Llegada tarde", "La atención puede ser más corta y aun así consumir; no desplaza a la siguiente.", "RA-07"],
        {"cls": "chg", "cells": ["CE-05", "Penalización en paquetes", "Cancelar con menos de 4 h o no presentarse descuenta 1 sesión. Cancelar con 4 h o más no descuenta. Se debe avisar al paciente al vender el paquete.", "RA-06, RA-07"]},
        ["CE-06", "Sin vencimiento", "Las sesiones no se pierden por antigüedad.", "RP-02"],
        ["CE-07", "Adeudos separados", "Con sesiones libres y deuda se atiende con autorización; sin sesiones hay que adquirir.", "RP-04, RP-06"],
        ["CE-08", "Precios históricos", "Cambiar el precio no altera compras previas.", "RP-07, RP-08"],
        ["CE-09", "Corte de internet", "Notas provisionales no son modo sin conexión; verificar antes de repetir.", "P19, P20"],
        {"cls": "new", "cells": ["CE-10", "Citas tempranas", "Para las citas de 9:00 el límite de 4 h cae a las 5:00: cuenta la hora del mensaje del paciente aunque recepción lo capture al abrir; se guarda también la hora de captura (PC-12, aprobado).", "RN-20, PC-12"]},
        {"cls": "new", "cells": ["CE-11", "Espacios recuperados", "Toda cancelación libera el bloque de inmediato; recepción puede ofrecerlo a otro paciente desde la agenda.", "RN-23"]},
        {"cls": "new", "cells": ["CE-12", "Cancelación del centro", "Si recepción no marca «centro», se aplicaría la regla al paciente; por eso el diálogo pide quién canceló y muestra la consecuencia antes de confirmar.", "RN-22, RF-27"]},
    ], ["8%", "17%", "61%", "14%"])
    b += '<h2>1.7 Pendientes y revisión de coherencia</h2>' + table(["ID", "Pendiente", "Descripción y acción"], [
        ["PEN-01", "Prioridad y aceptación", "Realizar PC-01, PC-02 y PC-06; registrar la versión aceptada."],
        ["PEN-02", "Permisos y excepciones", "Completar PC-04, PC-05, PC-08 y PC-09 (PC-13 aprobado en FUE-08)."],
        ["PEN-03", "Propuesta técnica", "Almacenamiento compartido, cuentas, concurrencia y reintentos. RF-24: RPO/RTO aprobados; falta ejecutar la prueba de restauración (CA-23)."],
        ["PEN-04", "SRS", "Atendido en la sección 02 (versión 0.4)."],
        ["PEN-05", "Método y métricas", "Atendido en la sección 03."],
        ["PEN-06", "Plan de desarrollo", "Condiciones comerciales no confirmadas por el cliente."],
        {"cls": "chg", "cells": ["PEN-07", "Prototipo", "Revisado por el cliente con el informe v2; aceptación formal registrada (FUE-08, 1.11). Prototipo actualizado a v2.2."]},
        ["PEN-08", "Reglas propuestas", "Citas simultáneas del mismo paciente y exclusión clínica."],
        {"cls": "new", "cells": ["PEN-09", "Precisiones de SC-01", "<b>Cerrado:</b> PC-10 a PC-13 aprobados por el cliente (FUE-08, 30 nov 2026)."]},
    ], ["10%", "22%", "68%"])
    b += note("Coherencia: la regla de 4 horas sustituye la parte de P09 y P13 que decía «cancelaciones e inasistencias no consumen». Se actualizaron RA-06, RA-07, RP-05, RN-07, AC-04, 2.6 (penalización deja de estar pospuesta) y la minuta 5.4/5.5 para que no queden contradicciones.", "warn")
    b += '<h2>1.8 Capturas que sustentan la entrevista</h2>'
    b += fig(IMG / "p44_1.png", "Figura 1. Espacio de Slack 502_B_2.", "45%") + fig(IMG / "p44_0.png", "Figura 2. Planteamiento inicial (FUE-01).")
    b += fig(IMG / "p45_0.png", "Figura 3. Preguntas del equipo (FUE-02, parte 1).") + fig(IMG / "p46_0.png", "Figura 4. Preguntas del equipo (FUE-02, parte 2).")
    b += '<h2>1.9 Solicitud de cambio SC-01 (FUE-07) · nuevo en v2</h2>'
    b += '<div class="qa"><div class="q"><span class="h">Mensaje del cliente</span> · Miguel Herrera, sobre la minuta 0.3</div><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in CLIENT_MSG) + '<p><i>Migue.</i></p></div></div>'
    b += table(["Punto de la solicitud", "Cómo se atiende", "Dónde"], [
        ["Regla de 4 horas para paquetes", "RN-20; RF-08, RF-25, RF-26", "3.2, 3.7.2"],
        ["Horario disponible de inmediato", "RN-23", "3.7.2"],
        ["Historial distingue cancelación tardía e inasistencia", "RN-24; DAT-07 con tipo", "3.4, 6.8"],
        ["Un solo descuento por cita", "RN-21; ERR-12; CA-20", "3.7, 3.8"],
        ["Si cancela el centro, conserva la sesión; recepción registra quién canceló", "RN-22; RF-12; PER-09", "3.2, 3.7.1"],
        ["¿Es viable? / qué ve recepción / ejemplo de 4 h exactas", "Respuesta en 1.10; casos A–F", "1.10, 6.8"],
        ["Impacto en la entrega y trabajo", "≈ 26 h-persona; +0.5 semana", "1.10, 4.2"],
        ["RF-24: decisión faltante y relación", "RPO/RTO aprobados (FUE-08); verificación pendiente (CA-23)", "1.10, 1.11, 3.6"],
    ], ["40%", "38%", "22%"])
    b += '<h2>1.10 Respuesta del equipo a SC-01</h2>' + answer_block() + rf24_block()
    return b + '</div>'

def srs():
    b = secband("02", "SRS · versión 0.4", "Especificación de requisitos (plantilla IEEE 830 adaptada del docente). Incluye la regla de 4 horas (SC-01).")
    b += '<h2>Datos generales, historial y aprobación</h2>' + kv([
        ["Proyecto", "Rehabilita Agenda: agenda, paquetes de sesiones y pagos para un centro de rehabilitación (ficticio)."],
        ["Equipo", "Grupo 502-B, equipo 2: " + "; ".join(f"{t[0]} ({t[1].lower()})" for t in TEAM) + "."],
        ["Cliente", "Miguel Herrera, administrador del centro (personaje simulado por el docente Mario A. Moreno Rocha)."],
        ["Versión del SRS y fecha", f"<b>0.4 · {FISO}</b>"],
        ["Estado", "<b>Aprobado por el cliente</b> el 30 de noviembre de 2026 (FUE-08): SC-01, PC-10 a PC-13, RPO/RTO de RF-24 y plan de 10.5 semanas. Verificación de RF-24 pendiente de la prueba de restauración."],
        ["Producto cubierto", "Prototipo v2 y primer incremento definido en la minuta 0.4."]])
    b += table(["Versión", "Fecha", "Cambios"], [["0.1", "2026-10-31", "Primera versión (FUE-01)."], ["0.2", "2026-11-03", "Reglas de la entrevista en la minuta."], ["0.3", "2026-11-03", "SRS completo con la plantilla del docente."],
        {"cls": "new", "cells": ["0.4", FISO, "SC-01: regla de 4 horas, quién canceló, descuento único con tipo, RF-25 a RF-27, CA/CP-15 a 22, PC-10 a PC-13, RF-24 aclarado. Detalle en «Cambios realizados v2» (CR-01 a CR-18)."]}, {"cls": "new", "cells": ["0.4 · aprobada", FAPR_ISO, "Aceptación formal del cliente (FUE-08): SC-01 y PC-10 a PC-13 decididos; RPO/RTO de RF-24 y plan de 10.5 semanas aceptados. Se agregan RN-26 (reprogramación tardía), RN-27 (hora del aviso y de captura), CA-23 a CA-25 y CP-23 a CP-26."]}], ["9%", "13%", "78%"])
    b += table(["Responsable", "Papel", "Versión", "Resultado"], [["Miguel Herrera", "Cliente", "0.4", tag(C) + " Aprobado el 30 nov 2026 en Slack (FUE-08)."], ["Equipo 2", "Equipo", f"0.4 · {FISO}", "Implementar solo lo aprobado."]])
    b += '<h2>1 Introducción</h2><h3>1.1 Propósito</h3><p>Documenta qué hará Rehabilita Agenda, qué datos usa y cómo se verifica. Separa lo confirmado por el cliente de lo supuesto. Audiencias: cliente (validar reglas), docente (evaluar), equipo (implementar y probar) y usuarios (conocer su rol).</p>'
    b += '<h3>1.2 Alcance del producto</h3>' + table(["Aspecto", "Descripción"], [
        ["Problema", "Horarios encimados, cancelaciones sin actualizar, control de sesiones y referencias de abonos (P01); espacios perdidos por cancelaciones tardías (SC-01)."],
        ["Objetivo", "Información consistente de pacientes, agenda, sesiones y pagos; espacios cancelados disponibles de inmediato."],
        {"cls": "chg", "cells": ["Incluido", "Pacientes; agenda con terapeuta y espacio; asistencia, cancelación (con regla de 4 horas para paquetes) y reprogramación; paquetes; abonos y adeudos; horarios; permisos; historial; consultas diarias."]},
        ["Excluido", "Cobros reales, cuentas de pacientes, mensajes automáticos, impresión y exportación, equipos, descuentos comerciales, transferencias, caducidad, modo sin conexión."],
        {"cls": "chg", "cells": ["Pospuesto", "Vigencia de paquetes, otros servicios o duraciones, reportes y exportación. <s>Penalizaciones por inasistencia</s> → incluidas para paquetes (SC-01)."]},
        ["Relación con otros sistemas", "Independiente; sin pagos ni mensajería integrados; sin atención clínica."],
    ], ["20%", "80%"])
    b += '<h3>1.3 Definiciones</h3>' + table(["Término", "Significado"], [
        ["Bloque", "Una hora: 50 min de atención + 10 de preparación."], ["Cita", "Reserva de un bloque con terapeuta y espacio; compromete una sesión."],
        ["Compra", "Sesión individual o paquete adquirido con precio original."], ["Sesión comprometida / utilizada / libre", "Reservada en cita pendiente / consumida / disponible."],
        {"cls": "new", "cells": ["Anticipación", "Minutos entre la hora del aviso de cancelación y el inicio de la cita."]},
        {"cls": "new", "cells": ["Cancelación a tiempo / tardía", "Del paciente con 240 min o más / con 239 min o menos de anticipación."]},
        {"cls": "new", "cells": ["Descuento (penalización)", "Sesión utilizada sin atención, por cancelación tardía o inasistencia en un paquete."]},
        {"cls": "chg", "cells": ["Inasistencia", "El paciente no recibió atención; en paquetes descuenta 1 sesión."]},
        ["Abono · Saldo", "Pago aplicado a una compra · precio − pagos válidos."], ["Línea base", "Versión del SRS acordada para implementar y evaluar."],
    ], ["26%", "74%"])
    b += '<h3>1.4 Referencias</h3>' + table(["ID", "Documento", "Ubicación"], [["FUE-01 a FUE-03", "Planteamiento, preguntas y respuestas", "Slack 502_B_2 (sección 01)"], ["FUE-04", "Lineamientos del segundo parcial", "Mensajes del docente"], ["FUE-05", "Prototipo Rehabilita_Agenda_v1.html (v1) y Rehabilita_Agenda_v2.html", "Carpeta Prototipo/Funcional"], ["FUE-06", "Plantilla SRS IEEE 830 adaptada", "Docente"], {"cls": "new", "cells": ["FUE-07", "Solicitud de cambio SC-01", "Slack (sección 1.9)"]}, {"cls": "new", "cells": ["FUE-08", "Aceptación formal del cliente (respuesta al informe v2)", "Slack (sección 1.11)"]}])
    b += '<h3>1.5 Precedencia</h3><ul><li>Prevalece el SRS 0.4 aprobado (FUE-08). Entre fuentes, FUE-08 prevalece sobre FUE-07 y FUE-03 en lo que decide; FUE-07 sobre FUE-03 en lo que modifica; y FUE-03 en lo demás.</li><li>Las contradicciones se registran como pendientes; no se eligen en silencio.</li><li>El prototipo ilustra; no define por sí solo datos, permisos ni recuperación.</li></ul>'
    b += '<h2>2 Descripción general</h2><h3>2.1 Perspectiva y entorno</h3>' + fig(IMG / "diag_55.png", "Contexto del sistema (sin cambios en v2).", "92%")
    b += table(["Aspecto", "Descripción", "Estado"], [["Interfaces humanas", "Pantallas por rol (INT-01 a INT-06).", tag(C)], ["Hardware", "PC de recepción, PC de administración, tableta compartida.", tag(C)], ["Software externo", "Ninguno integrado.", tag(C)], ["Comunicación", "Internet con cortes ocasionales; sin modo sin conexión.", tag(C)], ["Almacenamiento", "Volumen no estimado (PC-05).", tag(P)], ["Operación", "Ventana de respaldo por definir (RF-24).", tag(S)]], ["22%", "64%", "14%"])
    b += '<h3>2.2 Funciones principales</h3>' + table(["Capacidad", "Rol", "RF"], [["Gestionar pacientes", "Recepción, admin.", "RF-02 a RF-04"], ["Gestionar disponibilidad", "Administración", "RF-05, RF-13"], {"cls": "chg", "cells": ["Gestionar citas y cancelaciones (regla de 4 h)", "Recepción, admin.", "RF-06 a RF-09, RF-11, RF-12, RF-14, RF-25 a RF-27"]}, ["Confirmar atenciones", "Terapeutas", "RF-10"], ["Paquetes y sesiones", "Recepción, admin.", "RF-15, RF-16"], ["Pagos", "Recepción, admin.", "RF-17, RF-18"], ["Precios y correcciones", "Administración", "RF-19 a RF-21"], ["Consultas y avisos", "Todos", "RF-01, RF-22, RF-23"], ["Proteger la información", "Equipo / admin.", "RF-24"]], ["44%", "22%", "34%"])
    b += '<h3>2.3 Usuarios</h3>' + table(["Rol", "Tareas", "Necesidades"], [{"cls": "chg", "cells": ["Recepción", "Pacientes, citas, llegadas, cancelaciones (indicando quién canceló), adquisiciones y abonos.", "Rapidez; ver la consecuencia de una cancelación antes de confirmarla."]}, ["Terapeutas", "Consultar su agenda y confirmar atenciones.", "Cuentas individuales en tableta compartida."], ["Administración", "Horarios, precios, autorizaciones, correcciones y reversión de descuentos.", "Historial completo con motivo."]], ["16%", "46%", "38%"])
    b += '<h3>2.4 Restricciones</h3>' + table(["ID", "Condición", "Efecto"], [["RES-01", "Aplicación web sin instalaciones (P19)", "Navegador en 3 equipos"], ["RES-02", "Sin cargos bancarios (FUE-01)", "Pagos solo registrados"], ["RES-03", "Solo personal (P03)", "Sin cuentas de pacientes"], ["RES-04", "3 usuarios simultáneos (P19)", "Concurrencia y cuentas"], ["RES-05", "Un servicio 50 + 10 (P05)", "Bloques de 1 h"], ["RES-06", "Sin mensajes automáticos (P10)", "Contacto manual"], ["RES-07", "Sin impresión ni exportación (P18)", "Consultas en pantalla"], ["RES-08", "Sin modo sin conexión (P20)", "Aviso de operación no confirmada"], ["RES-09", "Sin descuentos comerciales, transferencias ni caducidad", "No se implementan (el descuento de sesión por SC-01 no es un descuento comercial)"]], ["10%", "45%", "45%"])
    b += '<h3>2.5 Suposiciones y dependencias</h3>' + table(["ID", "Condición", "Impacto"], [["SUP-01", "Sin citas simultáneas del mismo paciente (PEN-08)", "RF-06, RN-18"], ["SUP-02", "Expediente clínico fuera (PC-08)", "DAT-01"], ["SUP-03", "Matriz de permisos propuesta (PC-04)", "PER"], ["SUP-04", "Metas de rendimiento propuestas", "Aceptación"], {"cls": "new", "cells": ["SUP-05", "<b>Confirmado (FUE-08):</b> la regla de 4 h aplica solo a paquetes de 5 y 10 (PC-10)", "RN-20, RF-11"]}, {"cls": "new", "cells": ["SUP-06", "<b>Resuelto (FUE-08):</b> reprogramar a petición del paciente con menos de 4 h cuenta como cancelación tardía (PC-11, RN-26)", "RF-07"]}, {"cls": "new", "cells": ["SUP-07", "<b>Confirmado (FUE-08):</b> cuenta la hora del aviso del paciente; se guarda también la hora de captura (PC-12, RN-27)", "RF-25"]}, ["DEP-01", "Servidor y almacenamiento compartido", "Cuentas, concurrencia, RF-24"], ["DEP-02", "Internet en el centro", "Avisos y verificación"], ["DEP-03", "Decisiones del cliente PC-01 a PC-09 (PC-10 a PC-13 resueltos)", "Bloquea lo afectado"]], ["10%", "58%", "32%"])
    b += '<h3>2.6 Distribución por versiones</h3>' + table(["Requisito", "Versión", "Motivo"], [{"cls": "chg", "cells": ["RF-01 a RF-23 y RF-25 a RF-27", "Actual (primer incremento)", "Núcleo solicitado (FUE-01, FUE-03, FUE-07)."]}, ["RF-24", "Actual", "RPO/RTO aprobados (FUE-08); verificación pendiente (CA-23)."], {"cls": "chg", "cells": ["Penalización por cancelación tardía e inasistencia", "<b>Actual</b> (antes: futura)", "SC-01."]}, ["Vigencia de paquetes", "Futura", "P12."], ["Otros servicios", "Futura", "P05."], ["Descuentos comerciales, transferencias", "Futura", "P14, P17."], ["Impresión, exportación, reportes", "Futura", "P18."], ["Modo sin conexión, mensajes", "Futura", "P10, P20."]], ["36%", "26%", "38%"])
    b += '<h2>3.1 Interfaces externas</h2>' + table(["ID", "Interfaz", "Entradas y salidas principales", "Reglas · errores · verificación"], [
        ["INT-01", "Agenda diaria", "Fecha y filtros; cuadrícula 9–13 y 14–18 por espacio; indicadores (citas, en recepción, confirmadas, <b>descuentos por regla de 4 h</b>); otros movimientos del día con etiqueta de descuento.", "RN-01–RN-07, RN-20–RN-24 · ERR-02–05, 08, 11–13 · CA-01–06, 15–19"],
        ["INT-02", "Pacientes y ficha", "Nombre*, nacimiento*, teléfono*; búsqueda; ficha con sesiones, compras, citas.", "RN-19 · ERR-01, 09 · CA-07"],
        ["INT-03", "Paquetes y pagos", "Adquisición, abono; tabla de compras; consumos con <b>tipo</b>.", "RN-12–RN-17, RN-24 · ERR-04, 06, 07 · CA-08–12, 21"],
        ["INT-04", "Movimientos", "Lista cronológica: fecha, responsable, operación, detalle (incluye anticipación y tipo de descuento).", "RN-17 · CA-13"],
        ["INT-05", "Reglas y equipo", "Reglas, bloqueos, precios; <b>simulador de la regla de 4 h</b>.", "RN-02, RN-09, RN-17, RN-20"],
        {"cls": "chg", "cells": ["INT-06", "Formularios y diálogos", "Diálogo de cancelación: ¿quién cancela?, hora del aviso, motivo y <b>vista previa de la consecuencia</b> (RF-27).", "ERR-01 a ERR-14"]},
        ["INT-07", "Contrato navegador–servidor " + tag(S), "HTTPS + JSON; clave única por operación; el servidor valida permisos y reglas; reloj del servidor para la anticipación.", "RF-23, RF-25, ERR-08"],
    ], ["8%", "16%", "48%", "28%"])
    b += '<h2>3.2 Requisitos funcionales</h2>' + LEGEND
    rows = [
        ["RF-01 · Identificar al usuario", "Al iniciar sesión con cuenta individual, mostrar solo las opciones de su rol.", "P19, P18", "Alta", tag(C)],
        ["RF-02 · Registrar paciente", "Crear paciente con nombre, nacimiento y teléfono; identificador del sistema.", "P02", "Alta", tag(C)],
        ["RF-03 · Advertir duplicado", "Si coinciden nombre y nacimiento, advertir con el teléfono y permitir registro separado.", "P02", "Alta", tag(C)],
        ["RF-04 · Consultar pacientes", "Buscar por nombre, identificador o teléfono; ficha con sesiones, compras, citas y adeudo.", "P02, P18", "Media", tag(C)],
        ["RF-05 · Horarios y bloqueos", "Administración marca bloques no disponibles con motivo.", "P06", "Media", tag(C)],
        ["RF-06 · Reservar cita", "Crear cita con terapeuta y espacio libres y comprometer una sesión libre.", "P05–P08, P13, P15", "Alta", tag(C)],
        ["RF-07 · Reprogramar", "Antes del inicio; conservar la original con motivo; revalidar. Con menos de 4 h a petición del paciente, la original cuenta como cancelación tardía (RN-26).", "P09", "Alta", tag(C)],
    ]
    rf_changed = {r[0].split(" ·")[0]: r for r in RF_CHANGED}
    def rfrow(r):
        cls = "new" if r[4] == N else "chg"
        return {"cls": cls, "cells": [r[0], r[1], r[2], r[3], tag(r[4])]}
    rows.append(rfrow(rf_changed["RF-08"]))
    rows += [["RF-09 · Registrar llegada", "El día de la cita, antes de terminar los 50 min.", "P01, P09", "Alta", tag(C)],
             ["RF-10 · Confirmar atención", "El terapeuta confirma; un consumo de tipo «atención».", "P13, P18", "Alta", tag(C)]]
    rows += [rfrow(rf_changed["RF-11"]), rfrow(rf_changed["RF-12"])]
    rows += [["RF-13 · Señalar citas afectadas", "Un bloqueo señala citas sin eliminarlas.", "P06", "Alta", tag(C)],
             ["RF-14 · Asignación de terapeuta", "Administración confirma; recepción registra; cambio con autorizador y motivo.", "P04", "Media", tag(C)],
             ["RF-15 · Registrar adquisición", "Compra con precio y condiciones vigentes.", "P11, P15, P17", "Alta", tag(C)],
             ["RF-16 · Saldo de sesiones", "Adquiridas, utilizadas (por tipo), reservadas y libres; compra más antigua primero.", "P13, P14", "Alta", tag(C)],
             ["RF-17 · Registrar abono", "Aplicar a una compra y recalcular saldo.", "P16", "Alta", tag(C)],
             ["RF-18 · Atención con adeudo", "Autorización de administración con motivo.", "P15", "Media", tag(C)],
             ["RF-19 · Catálogo y precios", "Solo compras futuras; anterior, nuevo y motivo.", "P17", "Media", tag(C)]]
    rows.append(rfrow(rf_changed["RF-20"]))
    rows += [["RF-21 · Historial", "Cada operación con fecha, responsable y detalle.", "P01, P17", "Media", tag(C)],
             ["RF-22 · Consultas diarias", "Agenda por terapeuta y espacio, llegadas y faltas, sesiones, citas futuras y saldos por rol.", "P18", "Alta", tag(C)],
             ["RF-23 · Operación no confirmada", "Informar y permitir comprobar lo guardado antes de repetir.", "P20", "Alta", tag(C)],
             ["RF-24 · Respaldar y recuperar", "Conservar todas las operaciones confirmadas (RPO) y recuperar el servicio en ≤ 4 h hábiles (RTO); verificación pendiente (CA-23).", "P20, FUE-08", "Alta", tag(C)]]
    rows += [rfrow(rf_changed[k]) for k in ["RF-25", "RF-26", "RF-27"]]
    b += table(["ID y nombre", "Enunciado", "Fuente", "Prior.", "Estado"], rows, ["21%", "52%", "11%", "6%", "10%"])
    b += '<h3>3.2.1 Ficha RF-06 · Reservar cita</h3>' + kv([["Actor", "Recepción y administración (PER-05)."], ["Precondiciones", "Paciente registrado; fecha hoy a 30 días; día laborable; bloque futuro."], ["Flujo", "Verificar rol → fecha y bloque → bloqueo y cita del terapeuta → espacio → paciente sin otra cita " + tag(S) + " → compra más antigua con sesión libre → guardar y registrar movimiento."], ["Errores", "ERR-03, ERR-04, ERR-05, ERR-11; no se guarda nada."], ["Aceptación", "CA-01 a CA-03."]])
    b += '<h3>3.2.2 Ficha RF-10 · Confirmar atención</h3>' + kv([["Actor", "Solo el terapeuta de la cita (PER-07)."], ["Flujo", "Estado «llegó» → terminaron 50 min → adeudo autorizado → sesiones por consumir → consumo tipo «atención», cita «completada»."], ["Repetición", "No crea un segundo consumo (RN-21)."], ["Aceptación", "CA-04, CA-05."]])
    b += '<h3>3.2.3 Ficha RF-17 · Registrar abono</h3>' + kv([["Actor", "Recepción y administración (PER-14)."], ["Flujo", "Importe positivo, fecha no futura, no superar el saldo; guardar y registrar."], ["Errores", "ERR-01, ERR-06 (devolución pendiente, PC-09)."], ["Aceptación", "CA-09, CA-10."]])
    b += '<h3>3.2.4 Ficha RF-08 · Cancelar cita (regla de 4 horas) ' + tag(M) + '</h3>' + kv([
        ["Enunciado", "Cuando recepción o administración registre una cancelación, el sistema deberá pedir quién canceló y la hora del aviso, calcular la anticipación, mostrar la consecuencia, liberar el horario y aplicar un único descuento si corresponde."],
        ["Fuente", "P09, P10, FUE-07 (SC-01) · Prioridad alta · " + tag(C) + " regla · " + tag(C) + " hora del aviso y de captura (PC-12, RN-27)"],
        ["Actor", "Recepción y administración (PER-05, PER-09)."],
        ["Precondiciones", "Cita en estado «reservada» o «llegó». Para cancelación del paciente: antes del inicio."],
        ["Entradas", "Quién cancela (paciente | centro); hora del aviso (≤ hora actual); motivo (≥ 5 caracteres)."],
        ["Flujo principal", "1) Verificar rol y estado. 2) Calcular anticipación = inicio − aviso (min). 3) Mostrar vista previa (RF-27). 4) Al confirmar: centro → «cancelada», sin descuento, contacto pendiente; paciente con ≥ 240 min → «cancelada», sin descuento; paciente con ≤ 239 min y paquete → «cancelación tardía» y consumo tipo «cancelación tardía». 5) Liberar el bloque. 6) Registrar movimiento con quién canceló, anticipación, hora del aviso y del registro."],
        ["Alternativas y errores", "Paciente tras el inicio → ERR-13 (registrar inasistencia). Aviso futuro → ERR-14. Descuento previo → ERR-12. Sesión individual → sin descuento (PC-10)."],
        ["Postcondiciones", "Horario libre; a lo sumo un consumo por cita; utilizadas +1 y comprometidas −1 si hubo descuento."],
        ["Aceptación", "CA-15 a CA-21 · CP-15 a CP-21."]])
    b += '<h2>3.3 Rendimiento y capacidad</h2>' + table(["ID", "Enunciado", "Estado"], [["REN-01", "Agenda del día en ≤ 2 s (P95) con 3 usuarios.", tag(S)], ["REN-02", "Escrituras confirmadas en ≤ 3 s (P95).", tag(S)], ["REN-03", "3 usuarios simultáneos sin perder ni duplicar operaciones (incluye descuentos).", tag(C)], ["Volumen", "No definido (PC-05).", tag(P)]], ["10%", "76%", "14%"])
    b += '<h2>3.4 Datos y conservación</h2>' + table(["Entidad", "Campos principales", "Integridad"], [
        ["DAT-01 Paciente", "id, nombre*, nacimiento*, teléfono*, correo, alterno", "No se elimina con compras o citas."],
        ["DAT-02/03 Terapeuta · Espacio", "id, nombre", "Una cita por espacio y bloque."],
        ["DAT-04 Catálogo", "id, nombre, sesiones, precio vigente", "Cambios no alteran compras."],
        ["DAT-05 Compra", "id, paciente, sesiones, precio acordado, fecha", "Conserva condiciones."],
        {"cls": "chg", "cells": ["DAT-06 Cita", "id, paciente, compra, fecha, bloque, terapeuta, espacio, estado, motivo, contacto, adeudo, llegada; <b>canceladaPor (paciente|centro), horaAviso, anticipaciónMin, registradoEn</b>", "Conserva la original al reprogramar; la anticipación se calcula, no se captura."]},
        {"cls": "chg", "cells": ["DAT-07 Consumo", "id, cita, compra, válido, fecha, responsable, motivo de reversión; <b>tipo (atención | cancelación tardía | inasistencia)</b>", "Máximo un consumo válido por cita; no se borra, se revierte."]},
        ["DAT-08 Pago", "id, compra, importe, fecha, medio, referencia, responsable, válido", "No se borra; se corrige."],
        ["DAT-09 Bloqueo", "id, terapeuta, fecha, bloque, motivo", "No elimina citas."],
        ["DAT-10 Movimiento", "id, fecha, responsable, operación, detalle", "Solo se agrega."],
        ["DAT-11 Usuario", "id, nombre, rol, activo " + tag(S), "Cuentas inactivas (PC-04)."],
    ], ["20%", "48%", "32%"])
    b += table(["Campo nuevo", "Tipo", "Obligatorio", "Validación y ejemplo"], [["canceladaPor", "Enumeración", "En cancelación", "paciente | centro"], ["horaAviso", "Fecha y hora", "En cancelación", "≤ hora actual; ej. 2026-11-30 10:00"], ["anticipaciónMin", "Entero (calculado)", "En cancelación", "inicio − aviso; ej. 240"], ["registradoEn", "Fecha y hora (servidor)", "Sí", "Diferente de horaAviso si se capturó tarde"], ["Consumo.tipo", "Enumeración", "Sí", "atención | cancelación tardía | inasistencia"]], ["20%", "20%", "16%", "44%"])
    b += note("Representación: dinero en centavos MXN; fechas en America/Mexico_City con el reloj del servidor como referencia " + tag(S) + "; identificadores con prefijo (PAC, COM, CIT, CON, AB, BL, MOV) " + tag(C) + "; datos de prueba ficticios.")
    b += '<h2>3.5 Restricciones de diseño</h2><p>Las del cliente están en 2.4 (RES-01 a RES-09). Las decisiones técnicas del equipo no cambian obligaciones sin control de cambios. Comprobación: inspección en las tres máquinas (RES-01), sin integración de pago (RES-02), CA-01/CA-02 (RES-05).</p>'
    b += '<h2>3.6 Atributos de calidad</h2>' + table(["ID", "Atributo", "Medida", "Estado"], [
        {"cls": "chg", "cells": ["CAL-01", "Integridad: nunca más sesiones que las adquiridas; un solo descuento por cita; pagos ≤ precio.", "CP-03, CP-10, CP-20", tag(C)]},
        ["CAL-02", "Disponibilidad en la jornada.", "≥ 99 % propuesta", tag(S)], ["CAL-03", "Seguridad: cuentas y permisos en servidor.", "CP-14; vulnerabilidades", tag(C)],
        ["CAL-04", "Usabilidad: registrar una cita en ≤ 2 min.", "Prueba con usuarios", tag(S)], ["CAL-05", "Recuperación: lo confirmado no se pierde.", "Prueba de restauración (RF-24)", tag(P)],
        ["CAL-06", "Trazabilidad de correcciones.", "CP-11, CP-12, CP-22", tag(C)], ["CAL-07", "Mantenibilidad.", "Revisión", tag(S)], ["CAL-08", "Portabilidad.", "3 máquinas", tag(S)],
        {"cls": "new", "cells": ["CAL-09", "Exactitud de la regla de 4 h en el límite.", "CP-16, CP-17 (4:00 y 3:59)", tag(C)]},
    ], ["8%", "50%", "28%", "14%"])
    b += '<h3>Recuperación · aprobada por el cliente (RF-24)</h3>' + table(["Parámetro", "Acuerdo", "Estado"], [["RPO", "Ninguna operación confirmada se pierde: registro continuo + copia nocturna.", tag(C)], ["RTO", "≤ 4 horas hábiles.", tag(C)], ["Respaldo", "Copia fuera del servidor.", tag(S)], ["Prueba", "Restauración en el periodo de pruebas: tiempo y recuperación de cita, descuento y saldo (CA-23, CP-26). Verificación pendiente.", tag(P)]], ["18%", "68%", "14%"])
    b += '<h2>3.7 Permisos, estados, reglas y errores</h2><h3>3.7.1 Matriz de permisos</h3>' + table(["ID", "Acción", "Recepción", "Terapeuta", "Admin.", "Estado"], [
        ["PER-01", "Iniciar sesión con cuenta propia", "✓", "✓", "✓", tag(C)], ["PER-02", "Registrar y editar pacientes", "✓", "✗", "✓", tag(C)], ["PER-03", "Consultar datos administrativos", "✓", "✗", "✓", tag(C)],
        ["PER-04", "Consultar agenda", "toda", "propia", "toda", tag(C)], {"cls": "chg", "cells": ["PER-05", "Reservar, reprogramar y cancelar (indicando quién canceló)", "✓", "✗", "✓", tag(C)]},
        ["PER-06", "Registrar llegada", "✓", "✗", "✓", tag(C)], ["PER-07", "Confirmar atención", "✗", "✓ propias", "✗", tag(C)], ["PER-08", "Registrar inasistencia", "✓", "✗", "✓", tag(S)],
        {"cls": "chg", "cells": ["PER-09", "Registrar cancelación del centro", "✓ <b>registra</b>", "✗", "✓ identifica", tag(C) + " SC-01"]}, ["PER-10", "Registrar contacto", "✓", "✗", "✓", tag(C)],
        ["PER-11", "Asignación / cambio de terapeuta", "registra", "✗", "confirma", tag(C)], ["PER-12", "Horarios y bloqueos", "✗", "✗", "✓", tag(C)], ["PER-13/14", "Adquisiciones y abonos", "✓", "✗", "✓", tag(C)],
        ["PER-15", "Consultar saldos", "✓", "✗", "✓", tag(C)], ["PER-16", "Autorizar adeudo", "✗", "✗", "✓", tag(C)], ["PER-17", "Corregir pagos y consumos", "✗", "✗", "✓", tag(C)],
        {"cls": "new", "cells": ["PER-21", "Revertir un descuento por regla de 4 h", "✗", "✗", "✓", tag(C) + " PC-13"]},
        ["PER-18", "Cambiar precios futuros", "✗", "✗", "✓", tag(C)], ["PER-19", "Consultar historial", "✓", "✗", "✓", tag(S)], ["PER-20", "Consultar toda la operación", "✗", "✗", "✓", tag(C)],
    ], ["9%", "41%", "13%", "11%", "12%", "14%"])
    b += note("Regla por defecto " + tag(S) + ": se deniega lo no autorizado; el servidor verifica cada solicitud; las cuentas se desactivan, no se borran. El selector de roles del prototipo es solo una simulación.")
    b += '<h3>3.7.2 Estados de la cita y transiciones</h3>' + table(["ID", "Estado", "Significado", "Tipo"], [["EST-01", "reservada", "Compromete una sesión.", "Inicial"], ["EST-02", "llegó", "En recepción; sigue comprometida.", "Intermedio"], ["EST-03", "completada", "Consumo tipo «atención».", "Terminal (corregible)"], {"cls": "chg", "cells": ["EST-04", "cancelada", "Paciente a tiempo o centro; sin descuento; horario liberado.", "Terminal"]}, ["EST-05", "reprogramada", "Sustituida; se conserva.", "Terminal"], {"cls": "chg", "cells": ["EST-06", "inasistencia", "Sin atención; en paquetes, consumo tipo «inasistencia».", "Terminal (corregible)"]}, ["EST-07", "corregida", "Consumo de atención revertido.", "Terminal"], {"cls": "new", "cells": ["EST-08", "cancelación tardía", "Paciente con menos de 4 h; en paquetes, consumo tipo «cancelación tardía»; horario liberado.", "Terminal (corregible)"]}], ["9%", "17%", "54%", "20%"])
    b += table(["Origen · evento", "Condición", "Destino y efectos", "Rechazo"], [
        ["reservada · llegada", "Mismo día, antes de 50 min", "llegó", "ERR-10"],
        {"cls": "chg", "cells": ["reservada · cancela paciente", "Antes del inicio; aviso ≥ 240 min", "cancelada; reserva liberada; sin descuento", "ERR-13, ERR-14"]},
        {"cls": "new", "cells": ["reservada · cancela paciente", "Antes del inicio; aviso ≤ 239 min; paquete", "cancelación tardía; −1 sesión; horario libre", "ERR-12, ERR-13"]},
        {"cls": "chg", "cells": ["reservada o llegó · cancela centro", "Recepción o admin.; motivo", "cancelada; sin descuento; contacto pendiente", "ERR-02"]},
        ["reservada · reprogramar", "Antes del inicio; con < 4 h a petición del paciente aplica RN-26", "reprogramada (o cancelación tardía) + nueva", "ERR-03, 04"],
        ["llegó · confirmar atención", "Terapeuta; 50 min cumplidos", "completada; consumo «atención»", "ERR-07, 10"],
        {"cls": "chg", "cells": ["reservada o llegó · inasistencia", "Terminado el tiempo de atención", "inasistencia; −1 sesión si es paquete", "ERR-10, 12"]},
        ["completada · corregir", "Administración; motivo", "corregida; sesión restituida", "ERR-02"],
        {"cls": "new", "cells": ["tardía o inasistencia · revertir descuento", "Administración; motivo", "Estado se conserva; consumo revertido", "ERR-02"]},
    ], ["26%", "28%", "32%", "14%"])
    b += fig(V / "18_agenda_resultados.png", "", "1%") if False else ""
    b += STATE_SVG
    b += '<h3>Reglas de negocio · agenda y cancelaciones</h3>' + table(["ID", "Regla", "Detalle", "Origen"], [
        ["RN-01", "Bloque de una hora", "50 + 10 min.", "RA-01"], ["RN-02", "Horario", "L–V 9–18; descanso 13–14.", "RA-02"], ["RN-03", "Disponibilidad", "Terapeuta y espacio libres; máx. 2 simultáneos.", "RA-03"],
        ["RN-04", "Ventana", "Hoy a 30 días.", "RA-04"], ["RN-05", "Asignación", "Admin. confirma; recepción registra.", "RA-05"],
        {"cls": "chg", "cells": ["RN-06", "Cancelación y reprogramación", "Antes del inicio; conserva original y motivo; libera el horario; la regla de 4 h define si hay descuento (RN-20).", "RA-06"]},
        {"cls": "chg", "cells": ["RN-08", "Cancelación del centro", "Sin descuento; motivo y contacto; recepción puede registrarla.", "RA-08"]},
        ["RN-09", "Cambio de horario", "Señala citas afectadas.", "RA-09"],
    ] + [{"cls": "new" if r[4] == N else "chg", "cells": [r[0], r[1], r[2], r[3]]} for r in RULES_NEW], ["8%", "20%", "58%", "14%"])
    b += '<h3>Reglas de paquetes, pagos y datos</h3>' + table(["ID", "Regla", "Detalle"], [["RN-10", "Catálogo", "$400 / $1,800 / $3,400."], ["RN-11", "Personales", "Sin vencimiento ni transferencia."], ["RN-12", "Orden de uso", "Compra más antigua con sesión libre."], {"cls": "chg", "cells": ["RN-13", "Reservar y consumir", "Reservar compromete. Consumen: la atención confirmada, la cancelación tardía y la inasistencia (paquetes)."]}, ["RN-14", "Límite", "Libres = adquiridas − utilizadas − comprometidas."], ["RN-15", "Adeudo", "Autorizado por admin.; no crea sesiones."], ["RN-16", "Saldo", "Precio − pagos válidos."], ["RN-17", "Correcciones", "Con historial; nada se borra."], ["RN-18", "Sin citas simultáneas del paciente " + tag(S), "PEN-08."], ["RN-19", "Duplicados", "Advertir; no fusionar."]], ["8%", "28%", "64%"])
    b += '<h3>3.7.3 Errores y recuperación</h3>' + table(["ID", "Condición", "Respuesta visible", "Efectos"], [
        ["ERR-01", "Campo inválido", "«Revise los campos indicados»", "Sin persistencia"], ["ERR-02", "Acceso denegado", "Mensaje sin datos", "Sin cambios"], ["ERR-03", "Conflicto de agenda", "Recurso ocupado", "Elegir otro bloque"],
        ["ERR-04", "Sin sesiones libres", "Registrar adquisición", "Sin cita"], ["ERR-05", "Fuera de ventana", "Explica el límite", "Sin cambios"], ["ERR-06", "Sobrepago", "Supera el saldo", "Sin abono"],
        ["ERR-07", "Adeudo sin autorización", "Admin. debe autorizar", "Sin consumo"], ["ERR-08", "Operación no confirmada", "Resultado desconocido", "Verificar antes de reintentar"], ["ERR-09", "Posible duplicado", "Coincidencias", "Solo con confirmación"],
        ["ERR-10", "Transición no permitida", "Estado actual", "Sin cambios"], ["ERR-11", "Bloqueo", "Terapeuta bloqueado", "Sin cita"],
        {"cls": "new", "cells": ["ERR-12", "Segundo descuento en la misma cita", "«Esta cita ya generó un descuento»", "Sin cambios"]},
        {"cls": "new", "cells": ["ERR-13", "Paciente cancela después del inicio", "«La cita ya inició: registra la inasistencia»", "Sin cambios"]},
        {"cls": "new", "cells": ["ERR-14", "Hora del aviso futura", "«El aviso no puede ser posterior a la hora actual»", "Sin cambios"]},
    ], ["9%", "27%", "38%", "26%"])
    b += '<h2>3.8 Criterios de aceptación y pruebas</h2>' + table(["ID", "Req.", "Dado", "Cuando", "Entonces"], [
        ["CA-01", "RF-06", "Dos espacios ocupados a las 9:00", "Tercera reserva", "ERR-03"], ["CA-02", "RN-01", "Atención 9:00–9:50", "Reservar 9:50", "Rechazo"], ["CA-03", "RN-14", "Paquete 5: 2 usadas, 2 pendientes", "Reservar", "Libres 1; la siguiente ERR-04"],
        ["CA-04", "RN-07", "Llegó tarde y fue atendido", "Confirmar", "1 consumo"], ["CA-05", "RF-10", "Atención confirmada", "Confirmar de nuevo", "Sin segundo consumo"],
        {"cls": "chg", "cells": ["CA-06", "RF-08, 11, 12", "Cancelación a tiempo o del centro", "Se registra", "Reserva liberada sin consumo; motivo guardado"]},
        ["CA-07", "RF-03", "Mismo nombre y fecha", "Registrar", "Advertencia; sin fusión"], ["CA-08", "RN-12", "Dos compras", "Reservar", "Usa la más antigua"], ["CA-09", "RN-16", "$1,800 con abono $1,000", "Abonar $800", "Saldo $0"],
        ["CA-10", "RF-17", "Saldo $800", "Abonar $900", "ERR-06"], ["CA-11", "RF-20", "Pago o consumo", "Corregir", "Anterior y nuevo visibles"], ["CA-12", "RF-19", "Compra a $1,800", "Cambiar catálogo", "Compra sin cambio"],
        ["CA-13", "RF-21", "Operaciones", "Ver historial", "Fecha, responsable, detalle"], ["CA-14", "RF-23", "Corte durante abono", "Reconexión", "Verificar; sin duplicar"],
    ] + [{"cls": "new", "cells": r} for r in CA_NEW], ["7%", "12%", "27%", "24%", "30%"])
    b += table(["ID", "Vínculo", "Pasos", "Resultado esperado"], [{"cls": "new", "cells": r} for r in [
        ["CP-15", "CA-15", "Reloj 08:30; cancelar como paciente la cita de 14:00.", "«A tiempo · 5 h 30 min»; sin descuento."],
        ["CP-16", "CA-16", "Reloj 10:00; cancelar la de 14:00.", "«A tiempo · 4 h 00 min»; sin descuento."],
        ["CP-17", "CA-17", "Reloj 10:01; cancelar la de 14:00.", "«Cancelación tardía · 3 h 59 min»; −1 sesión."],
        ["CP-18", "CA-18", "Reloj 9:50; registrar inasistencia de la cita de 9:00 (paquete).", "−1 sesión tipo inasistencia."],
        ["CP-19", "CA-19", "Como recepción, cancelar eligiendo «el centro».", "Sin descuento; contacto pendiente."],
        ["CP-20", "CA-20", "Intentar un segundo descuento sobre una cita ya penalizada.", "ERR-12."],
        ["CP-21", "CA-21", "Paquete con 2 usadas y 1 reservada; cancelación tardía.", "3 / 0 / 2."],
        ["CP-22", "CA-22", "Como administración, revertir un descuento con motivo.", "Sesión restituida; registros conservados."], ["CP-23", "CA-24", "Reloj 10:30; el paciente pide reprogramar la cita de 14:00 (paquete); repetir eligiendo «el centro».", "Paciente: original como cancelación tardía (−1) y nueva reservada. Centro: sin descuento."], ["CP-24", "CA-25", "Reloj 10:07; cancelar la de 14:00 con aviso 10:00.", "«A tiempo · 4 h 00 min»; aviso 10:00 y captura 10:07 guardados."], ["CP-25", "CA-22", "Revertir un descuento y revisar Movimientos.", "Movimiento original conservado; quién, cuándo y por qué registrados."], ["CP-26", "CA-23", "Simular una falla del servidor y restaurar desde el respaldo.", "≤ 4 h hábiles; cita, descuento y saldo recuperados. <b>Pendiente</b> (entorno de servidor)."]]], ["8%", "8%", "50%", "34%"])
    b += note("<b>Criterio de aceptación de la entrega:</b> RF-01 a RF-23 y RF-25 a RF-27 aprobados, con CP-01 a CP-26 ejecutados en el entorno acordado y sin defectos críticos. CP-15 a CP-25 ya se ejecutaron en el prototipo v2.2 (resultado correcto; PF-28 a PF-33) y deberán repetirse en el sistema integrado; CP-26 (restauración de RF-24) queda pendiente hasta contar con el entorno de servidor.")
    b += '<h2>3.9 Trazabilidad, pendientes y supuestos</h2>' + table(["Requisito", "Fuente", "Dependencias", "Pruebas"], [
        ["RF-01–RF-05", "P02, P06, P18, P19", "PER-01, DAT-01, DAT-09", "CA-07, CA-14 · CP-07, CP-14"], ["RF-06, RF-07", "P05–P09, P13, P15", "RN-01–RN-06, RN-14", "CA-01–CA-03 · CP-01–CP-03, CP-06"],
        {"cls": "chg", "cells": ["RF-08", "P09, FUE-07", "RN-06, RN-20–RN-23", "CA-06, CA-15–CA-17, CA-21 · CP-15–CP-17, CP-21"]}, ["RF-09, RF-10", "P01, P09, P13", "EST-02, RN-07, RN-13", "CA-04, CA-05"],
        {"cls": "chg", "cells": ["RF-11", "P09, FUE-07", "RN-07, RN-21", "CA-18 · CP-18"]}, {"cls": "chg", "cells": ["RF-12", "P10, FUE-07", "RN-08, RN-22", "CA-19 · CP-19"]},
        ["RF-13–RF-19", "P04, P06, P11–P17", "RN-09–RN-17", "CA-08–CA-12"], {"cls": "chg", "cells": ["RF-20", "P17", "RN-17, RN-25", "CA-11, CA-22 · CP-11, CP-22"]},
        ["RF-21–RF-23", "P01, P17, P18, P20", "DAT-10, INT-01, ERR-08", "CA-13, CA-14"], ["RF-24", "P20, FUE-08", "CAL-05", "CA-23 · CP-26 (verificación pendiente)"],
        {"cls": "new", "cells": ["RF-25–RF-27", "FUE-07, FUE-08", "RN-20, RN-21, RN-24, RN-27, DAT-06, DAT-07", "CA-15–CA-21, CA-25 · CP-15–CP-21, CP-24"]}, {"cls": "new", "cells": ["RF-07 (PC-11)", "P09, FUE-08", "RN-06, RN-26", "CA-24 · CP-23"]},
    ], ["14%", "20%", "32%", "34%"])
    b += note("Cobertura de especificación: 27 de 27 requisitos con fuente y criterio de aceptación (RF-24 con verificación pendiente de la prueba de restauración). Pendientes que bloquean: PEN-01, PEN-02, PEN-03 y PEN-08. PEN-09 cerrado (FUE-08).")
    return b + '</div>'

STATE_SVG = '''<figure><svg viewBox="0 0 760 220" style="width:100%;font-family:Segoe UI,Arial;font-size:11px">
<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#1b4f4a"/></marker></defs>
<circle cx="18" cy="40" r="7" fill="#1b4f4a"/><line x1="25" y1="40" x2="48" y2="40" stroke="#1b4f4a" marker-end="url(#ar)"/>
<rect x="50" y="20" width="120" height="42" rx="8" fill="#e4f0e9" stroke="#176b64"/><text x="110" y="38" text-anchor="middle" font-weight="700">reservada</text><text x="110" y="53" text-anchor="middle" font-size="9">compromete 1 sesión</text>
<rect x="250" y="20" width="110" height="42" rx="8" fill="#e4f0e9" stroke="#176b64"/><text x="305" y="38" text-anchor="middle" font-weight="700">llegó</text><text x="305" y="53" text-anchor="middle" font-size="9">sigue comprometida</text>
<rect x="440" y="20" width="130" height="42" rx="8" fill="#e7effa" stroke="#176b64"/><text x="505" y="38" text-anchor="middle" font-weight="700">completada</text><text x="505" y="53" text-anchor="middle" font-size="9">consumo «atención»</text>
<rect x="630" y="20" width="115" height="42" rx="8" fill="#f6ead6" stroke="#895719"/><text x="687" y="38" text-anchor="middle" font-weight="700">corregida</text><text x="687" y="53" text-anchor="middle" font-size="9">consumo revertido</text>
<line x1="170" y1="41" x2="248" y2="41" stroke="#1b4f4a" marker-end="url(#ar)"/><text x="209" y="35" text-anchor="middle" font-size="9">llegada</text>
<line x1="360" y1="41" x2="438" y2="41" stroke="#1b4f4a" marker-end="url(#ar)"/><text x="399" y="35" text-anchor="middle" font-size="9">terapeuta confirma</text>
<line x1="570" y1="41" x2="628" y2="41" stroke="#895719" marker-end="url(#ar)"/><text x="599" y="35" text-anchor="middle" font-size="9">corrige</text>
<rect x="10" y="150" width="150" height="50" rx="8" fill="#fff" stroke="#1b4f4a"/><text x="85" y="170" text-anchor="middle" font-weight="700">cancelada</text><text x="85" y="186" text-anchor="middle" font-size="9">≥ 4 h o centro · sin descuento</text>
<rect x="180" y="150" width="160" height="50" rx="8" fill="#fbeaea" stroke="#a33636" stroke-width="2"/><text x="260" y="170" text-anchor="middle" font-weight="700" fill="#8a2f2f">cancelación tardía (NUEVO)</text><text x="260" y="186" text-anchor="middle" font-size="9">&lt; 4 h · paquete: −1 sesión</text>
<rect x="360" y="150" width="120" height="50" rx="8" fill="#fff" stroke="#1b4f4a"/><text x="420" y="170" text-anchor="middle" font-weight="700">reprogramada</text><text x="420" y="186" text-anchor="middle" font-size="9">se conserva la original</text>
<rect x="500" y="150" width="160" height="50" rx="8" fill="#fbeaea" stroke="#a33636" stroke-width="2"/><text x="580" y="170" text-anchor="middle" font-weight="700" fill="#8a2f2f">inasistencia (MODIFICADO)</text><text x="580" y="186" text-anchor="middle" font-size="9">paquete: −1 sesión «inasistencia»</text>
<line x1="80" y1="62" x2="80" y2="148" stroke="#1b4f4a" marker-end="url(#ar)"/><text x="84" y="110" font-size="9">cancelar</text>
<line x1="120" y1="62" x2="250" y2="148" stroke="#a33636" marker-end="url(#ar)"/><text x="190" y="100" font-size="9" fill="#8a2f2f">paciente &lt; 4 h</text>
<line x1="150" y1="62" x2="410" y2="148" stroke="#1b4f4a" marker-end="url(#ar)"/><text x="300" y="112" font-size="9">reprogramar</text>
<line x1="320" y1="62" x2="570" y2="148" stroke="#a33636" marker-end="url(#ar)"/><text x="470" y="108" font-size="9" fill="#8a2f2f">no se presentó</text>
<line x1="300" y1="62" x2="110" y2="148" stroke="#1b4f4a" stroke-dasharray="4 3" marker-end="url(#ar)"/><text x="215" y="130" font-size="9">centro</text>
</svg><figcaption>Diagrama de estados de la cita · versión 2 (rojo: cambios por SC-01). Los descuentos pueden revertirse por administración sin cambiar el estado.</figcaption></figure>'''

def metodo():
    b = secband("03", "Método y métricas de calidad", "Scrum con prácticas de Kanban y cinco métricas de calidad (sin cambios de fondo en v2).")
    b += '<h2>3.1 Metodología: Scrum con prácticas de Kanban</h2><p>Scrum organiza el trabajo en sprints semanales con objetivo, demostración y retrospectiva; Kanban visualiza tareas pendientes, en proceso y terminadas con un límite de 2 tareas en proceso por persona. La solicitud SC-01 es un ejemplo de por qué se eligió un método ágil: el cliente revisó la minuta 0.3, pidió un cambio y este se incorporó antes de construir, con su impacto medido.</p>'
    b += '<div class="cols"><div>' + fig(IMG / "diag_102.png", "Ciclo de Scrum.") + '</div><div>' + fig(IMG / "diag_103.png", "Tablero Kanban (ilustrativo).") + '</div></div>'
    b += '<h2>3.2 Justificación</h2><div class="cols3"><div class="card"><b>Adaptabilidad</b>Reorganiza prioridades ante cambios como SC-01.</div><div class="card"><b>Organización</b>Sprints + estado visible de cada tarea.</div><div class="card"><b>Control del avance</b>Revisión al cierre de cada sprint.</div><div class="card"><b>Participación del cliente</b>Demostraciones con preguntas concretas.</div><div class="card"><b>Proyecto mediano</b>Estructura sin burocracia.</div><div class="card"><b>Cascada descartada</b>Fijar todo al inicio no admite reglas que el cliente revisa después (P09, P12, SC-01).</div></div>'
    b += note("<b>Cliente complaciente:</b> se usan preguntas cerradas, ejemplos reproducibles (casos A–F de la regla de 4 h) y registro de cada acuerdo en Slack con versión y fecha. Lo no respondido no se considera confirmado.")
    b += '<h2>3.3 Las cinco métricas</h2>' + table(["Métrica", "Característica", "Fórmula", "Qué comprueba"], [
        ["1. Cumplimiento de pruebas funcionales", "Adecuación funcional", "aprobadas / ejecutadas × 100", "Reglas de agenda, paquetes, pagos y la regla de 4 h."],
        ["2. Densidad de defectos", "Fiabilidad", "defectos / KLOC", "Que sesiones y pagos no se alteren."],
        ["3. Tiempo de respuesta", "Eficiencia", "fin − inicio (promedio y P95)", "Recepción sin esperas."],
        ["4. Disponibilidad", "Fiabilidad", "tiempo disponible / acordado × 100", "Agenda disponible L–V 9–18."],
        ["5. Vulnerabilidades", "Seguridad", "Total por gravedad", "Datos de pacientes y pagos protegidos."],
    ], ["26%", "16%", "26%", "32%"])
    b += '<h2>3.4 Métricas, requisitos y metas</h2>' + table(["Métrica", "Requisitos", "Meta propuesta", "Medición"], [
        {"cls": "chg", "cells": ["Cumplimiento", "RF-01–RF-27; CP-01–CP-26", "100 % de pruebas obligatorias", "Cada sprint y demostración final"]},
        ["Densidad", "CAL-01", "Sin defectos críticos", "Cierre de sprint"], ["Respuesta", "REN-01, REN-02", "P95 ≤ 2 s / ≤ 3 s", "Carga simulada con 3 usuarios"],
        ["Disponibilidad", "CAL-02", "≥ 99 % en jornada", "Periodo de pruebas"], ["Vulnerabilidades", "CAL-03, PER", "0 críticas y altas", "Antes de entregar"],
    ], ["18%", "26%", "28%", "28%"])
    return b + '</div>'

def plan():
    b = secband("04", "Plan de desarrollo", "Orden de implementación, entregas, impacto de SC-01, riesgos y dependencias.")
    b += '<h2>4.1 Orden de implementación</h2>' + note("Los hitos económicos (anticipo 15 %, segundo pago 35 %, final 50 %; no reembolsable tras 20 %; congelamiento de cambios grandes al 80 %) son <b>propuestas del equipo</b> no confirmadas por el cliente (PEN-06).", "warn")
    b += table(["N.º", "Paso", "Descripción"], [["1", "Entrevista y mínimos", "Hecho (3 nov). SC-01 añadió la regla de 4 h."], ["2", "Presentación del prototipo", "v1 preparado; <b>v2 con la regla de 4 h listo para demostrar</b>."], ["3", "SRS para aprobación", "Versión 0.4 aprobada por el cliente (30 nov 2026)."], ["4", "Contrato y anticipo", "Alcance, límites, plazos y costos."], ["5", "Revisiones semanales", "Avance funcional por sprint."], ["6–8", "Hitos 20 %, 50 % y 80 %", "Propuestas de pago y congelamiento."], ["9", "Demostración final", "Flujo completo."], ["10–11", "Pruebas e informe", "3 usuarios, tableta, cortes de internet, restauración."], ["12–13", "Licencia, guías y cierre", "Guía por rol y guía técnica."]], ["8%", "28%", "64%"])
    b += '<h2>4.2 Primeras entregas e impacto de SC-01</h2>' + table(["Entrega", "Qué revisará el cliente", "Depende de", "Cambio v2"], [
        ["1. Cuentas y roles", "Inicio de sesión y opciones por rol", "—", "—"], ["2. Pacientes", "Registro y duplicados", "1", "—"], ["3. Terapeutas y horarios", "Bloqueos", "1", "—"], ["4. Agenda", "Reserva sin empalmes", "2, 3", "—"],
        {"cls": "chg", "cells": ["5. Asistencia y cambios", "Llegada, cancelación con <b>quién canceló y regla de 4 h</b>, reprogramación, inasistencia", "4", "+0.5 semana"]},
        {"cls": "chg", "cells": ["6. Paquetes y sesiones", "Utilizadas por tipo (atención, tardía, inasistencia); un solo descuento", "5", "Ajuste menor"]},
        ["7. Pagos y saldos", "Abonos y saldo por compra", "6", "—"], {"cls": "chg", "cells": ["8. Historial y correcciones", "Incluye reversión de descuentos", "5–7", "Ajuste menor"]}, ["9. Consultas diarias", "Agenda del día y descuentos", "Todas", "Indicador nuevo"],
    ], ["22%", "46%", "12%", "20%"])
    b += fig(IMG / "diag_118.png", "Dependencias entre entregas (sin cambios).", "80%")
    b += effort_table() + note("Calendario: de 10 a 10.5 semanas (entrega 5 de 1 a 1.5 semanas). Si SC-01 se aprueba antes de iniciar la entrega 5, no hay retrabajo de código.", "ok")
    b += '<h2>4.3 Riesgos y dependencias</h2>' + table(["Riesgo", "Causa", "Cómo lo atenderemos"], [
        ["1. Complejidad", "Cambios de requisitos o interfaz; ampliaciones fuera de v1; reglas entrelazadas.", "Validar prototipo antes de construir; registrar cambios con costo y tiempo (como SC-01)."],
        ["2. Retraso", "Cambios después del 50 %; decisiones pendientes.", "Congelamiento al 80 %; PC-10 a PC-13 ya resueltos (30 nov 2026)."],
        ["3. Implementación", "Hardware, cortes de internet, concurrencia, tableta compartida, respaldo sin tiempos.", "Confirmar equipos (PC-07); avisos de operación no confirmada; validación en servidor; RF-24."],
        ["4. No completar", "Contrato, inconformidad, financiamiento.", "Contrato claro y cobros por etapas."],
        {"cls": "new", "cells": ["5. Disputas por la regla de 4 h", "Pacientes que cuestionen la hora de su aviso o un descuento; citas de 9:00 con límite nocturno.", "Guardar hora del aviso y del registro; vista previa antes de confirmar; reversión con motivo; informar la regla al vender paquetes."]},
    ], ["18%", "40%", "42%"])
    b += '<h2>4.4 Observaciones</h2><ul><li><b>Consecuencia resuelta:</b> la v1 advertía que, sin penalización, un paciente podía faltar sin perder sesiones; SC-01 atiende esa observación.</li><li><b>Datos personales:</b> protección y consulta por definir (PC-04, PC-05).</li><li><b>Entorno:</b> el prototipo guarda datos en el navegador; cuentas reales y recuperación requieren servidor (PEN-03, RF-24).</li></ul>'
    return b + '</div>'

def minuta():
    b = secband("05", "Minuta de alcance · versión 0.4", "Alcance, exclusiones, prioridades, reglas, responsabilidades y pendientes, con SC-01 incorporada.")
    b += kv([["Proyecto", "Rehabilita Agenda · 502-B · Equipo II"], ["Versión y fecha", f"0.4 · {FECHA} (0.3 fue revisada por el cliente, que solicitó SC-01)"], ["Estado", "Reglas aceptadas para prototipar; la regla de 4 horas y esta minuta están <b>pendientes de confirmación explícita</b>."], ["Cliente", "Miguel Herrera (personaje simulado por el docente)."], ["Equipo", "Haniel López Osorio, Cesar Zaid Martínez, Irving Damian Álvarez Olivera y Luis Angel Sánchez Aguilar."]])
    b += '<h2>5.1 Alcance acordado</h2><div class="cols3"><div class="card"><b>Pacientes</b>Registro y contacto.</div><div class="card"><b>Citas</b>Con terapeuta y espacio.</div><div class="card"><b>Asistencia</b>Llegada, cancelación (regla de 4 h), cambio, inasistencia.</div><div class="card"><b>Sesiones</b>Compras, utilizadas por tipo y reservadas.</div><div class="card"><b>Pagos</b>Abonos y adeudos por compra.</div><div class="card"><b>Historial</b>Movimientos y descuentos con su tipo.</div></div>'
    b += '<h2>5.2 Exclusiones confirmadas</h2>' + table(["Queda fuera", "Sustento"], [["Cargos bancarios reales", "FUE-01, P11"], ["Cuentas de pacientes", "P03"], ["Mensajes automáticos (también para avisar de descuentos)", "P10"], ["Impresión y exportación", "P18"], ["Equipos adicionales", "P07"], ["Descuentos comerciales", "P17"], ["Transferencias o paquetes compartidos", "P14"], ["Caducidad de sesiones", "P12"], ["Funcionamiento sin conexión", "P20"], ["Otros servicios o duraciones", "P05"]], ["74%", "26%"])
    b += '<h2>5.3 Prioridades propuestas</h2>' + table(["Prioridad", "Funcionalidad"], [["Alta", "Pacientes, citas, disponibilidad, asistencia y cancelaciones con regla de 4 h, paquetes, pagos y adeudos."], ["Alta transversal", "Permisos, autorizaciones e historial (incluye reversión de descuentos)."], ["Media", "Terapeutas, usuarios y permisos, historial de movimientos."], ["Baja / posterior", "Reportes, vigencia, otros servicios."]], ["18%", "82%"])
    b += '<h2>5.4 Reglas de pacientes y agenda</h2>' + table(["Tema", "Regla"], [
        ["Datos", "Nombre, nacimiento y teléfono obligatorios; identificador del sistema; advertencia de duplicados sin fusión."], ["Asignación", "Administración confirma; recepción registra; cambio con autorizador y motivo."],
        ["Servicio y horarios", "50 + 10 min; L–V 9–18, descanso 13–14; 3 terapeutas, 2 espacios."], ["Reservas", "Terapeuta y espacio libres todo el bloque; hoy a 30 días; sin encimar."], ["Bloqueos", "Señalan citas afectadas sin borrarlas."],
        {"cls": "chg", "cells": ["Cancelación (paquetes)", "Con <b>4 horas o más</b> de anticipación: conserva la sesión. Con <b>menos de 4 horas</b>: se descuenta 1 sesión («cancelación tardía»). Exactamente 4 h cuenta como a tiempo. En todos los casos el horario queda disponible de inmediato."]},
        {"cls": "chg", "cells": ["Inasistencia (paquetes)", "Si no se presenta, se descuenta 1 sesión («inasistencia»). La llegada tarde atendida consume normalmente."]},
        {"cls": "chg", "cells": ["Cancelación del centro", "El paciente conserva su sesión. Recepción o administración registran quién canceló; recepción contacta al paciente."]},
        {"cls": "new", "cells": ["Un solo descuento", "Cada cita puede generar un solo descuento y el historial indica si fue por cancelación tardía o inasistencia."]},
    ], ["22%", "78%"])
    b += '<h2>5.5 Reglas de sesiones y pagos</h2>' + table(["Compra", "Sesiones", "Precio de ejemplo", "Regla de 4 h"], [["Sesión individual", "1", "$400 MXN", "No aplica: manejo actual (PC-10)"], ["Paquete de 5", "5", "$1,800 MXN", "Aplica"], ["Paquete de 10", "10", "$3,400 MXN", "Aplica"]])
    b += table(["Tema", "Regla"], [["Saldo de sesiones", "Personales, sin vencimiento; compra más antigua primero; nunca más de lo adquirido."], {"cls": "chg", "cells": ["Reserva y consumo", "Reservar compromete. Consumen: atención confirmada, cancelación tardía e inasistencia (paquetes). Cancelar a tiempo o del centro libera sin consumo."]}, ["Adquisición y adeudos", "Sesión libre para reservar; adeudo solo con autorización."], ["Abonos", "Por compra, con medio, referencia y responsable; sin cobros reales."], ["Precios y correcciones", "Precios futuros; correcciones (incluida la reversión de descuentos) por administración con historial."]], ["22%", "78%"])
    b += '<h2>5.6 Responsabilidades</h2>' + table(["Rol", "Responsabilidades"], [{"cls": "chg", "cells": ["Recepción", "Pacientes, citas, asistencia, <b>cancelaciones indicando quién canceló</b>, pagos y contacto tras cancelación del centro."]}, ["Terapeutas", "Consultan su agenda y confirman atenciones."], {"cls": "chg", "cells": ["Administración", "Toda la operación, horarios, precios, cambios de terapeuta, adeudos, correcciones y <b>reversión de descuentos</b> con motivo."]}], ["18%", "82%"])
    b += '<h2>5.7 Consultas y dependencias</h2><ul><li>Consultas en pantalla: agenda, llegadas, <b>cancelaciones tardías e inasistencias con descuento</b>, sesiones, citas futuras, adeudos e historial.</li><li>Sin internet: notas y captura posterior con la hora del aviso (PC-12); verificar antes de repetir.</li><li>Entorno: servidor y almacenamiento compartido; respaldo con RPO sin pérdida de operaciones confirmadas y RTO ≤ 4 h hábiles (RF-24, aprobado).</li></ul>'
    b += '<h2>5.8 Pendientes</h2>' + table(["Pendiente", "Acción"], [["PEN-01 Alcance", "Validar el incremento."], ["PEN-02 Permisos", "Definir permisos y excepciones."], ["PEN-03 Entorno y RF-24", "RPO/RTO aprobados; ejecutar la prueba de restauración (CA-23)."], ["PEN-04 Evidencia", "Validar citas simultáneas y exclusión clínica."], {"cls": "new", "cells": ["PEN-09 SC-01", "<b>Cerrado (FUE-08):</b> PC-10 a PC-13 decididos; ver 5.10."]}], ["28%", "72%"])
    b += '<h2>5.9 Registro de validación de la minuta 0.4</h2>' + table(["Elemento", "Registro"], [["Versión revisada", "0.4 (con el informe rápido v2)"], ["Solicitud atendida", "SC-01 (FUE-07)"], ["Fecha", "30 de noviembre de 2026 · respuesta en Slack (FUE-08)"], ["Participantes", "Miguel Herrera (cliente) · Equipo 2"], ["Observaciones", "Pide compartir, con el flujo integrado, los resultados de 4 h exactas, reprogramación tardía y reversión; y el resultado de la restauración de RF-24 (tiempo y recuperación de cita, descuento y saldo)."], ["Decisiones PC-10 a PC-13", "Aprobadas (5.10 y 1.11)"], ["RF-24 (RPO/RTO)", "Aprobado: RTO ≤ 4 h hábiles, sin pérdida de operaciones confirmadas; verificación pendiente"], ["Plan", "Ajuste de 10 a 10.5 semanas aceptado"], ["Quién aprueba", "Miguel Herrera, administrador del centro"], ["Enlace de Slack", "Hilo del informe rápido v2 (FUE-08)"], ["Resultado", tag(C) + " Validada, con verificaciones pendientes (VER-01 a VER-04)"]], ["32%", "68%"])
    return b + '</div>'

def prototipo():
    b = secband("06", "Prototipo v2: UML, funciones e interfaz", "Rehabilita_Agenda_v2.html con la regla de 4 horas; diagramas, funciones nuevas y pantallas.")
    b += '<h2>6.1 Visión general</h2><p>Prototipo interactivo de un solo archivo con datos ficticios, selector de rol simulado y reloj de demostración. La versión 2 agrega: diálogo de cancelación con «¿quién cancela?», hora del aviso y vista previa de la consecuencia; descuento único con tipo; inasistencia con descuento en paquetes; reversión administrativa; indicador de descuentos; y un simulador de la regla en «Reglas y equipo».</p>'
    b += table(["Demuestra", "No demuestra"], [["Agenda sin empalmes, reservar ≠ consumir, abonos por compra, historial.", "Seguridad real (rol simulado)."], ["<b>Regla de 4 h: a tiempo, exactamente 4 h, 3 h 59 min, centro, inasistencia, descuento único.</b>", "Concurrencia de 3 usuarios ni recuperación del servidor."], ["Hora del aviso y de captura en el historial; reprogramación tardía (v2.2).", "Pruebas en el sistema integrado (VER-01 a VER-04)."]])
    b += '<h2>6.2 Casos de uso</h2><div class="cols"><div>' + fig(IMG / "diag_144.png", "Recepción y terapeutas. En v2, «Cancelar cita» incluye «Indicar quién canceló» y «Aplicar regla de 4 h».") + '</div><div>' + fig(IMG / "diag_145.png", "Administración. En v2 se agrega «Revertir descuento» y recepción también registra la cancelación del centro.") + '</div></div>'
    b += '<h2>6.3 Diagrama de clases</h2>' + fig(IMG / "diag_147.png", "Diagrama de clases (v1). Cambios v2: Cita + canceladaPor, horaAviso, anticipaciónMin, registradoEn, estado (8 valores); Consumo + tipo (atención | cancelación tardía | inasistencia).", "88%")
    b += '<h2>6.4 Estados</h2>' + STATE_SVG + fig(IMG / "diag_150.png", "Estados de la compra: la cancelación tardía y la inasistencia mueven una sesión de «comprometida» a «utilizada».", "80%")
    b += '<h2>6.5 Secuencia · cancelar con la regla de 4 horas (nuevo)</h2>' + table(["#", "Actor → destino", "Mensaje"], [["1", "Recepción → Interfaz", "Abre la cita y pulsa «Cancelar cita…»"], ["2", "Interfaz → Recepción", "Pide quién cancela, hora del aviso y motivo"], ["3", "Interfaz → Reglas", "ruleOutcome(quién, anticipación, paquete)"], ["4", "Reglas → Interfaz", "Vista previa: a tiempo / tardía / centro (RF-27)"], ["5", "Recepción → Interfaz", "Confirma"], ["6", "Interfaz → Estado", "applyPenalty() si corresponde (rechaza un segundo descuento); estado de la cita; horario liberado"], ["7", "Interfaz → Movimientos", "Registra quién canceló, anticipación, hora del aviso y del registro, tipo de descuento"]], ["5%", "25%", "70%"])
    b += '<div class="cols"><div>' + fig(IMG / "diag_151.png", "Secuencia · reservar (sin cambios).") + '</div><div>' + fig(IMG / "diag_152.png", "Secuencia · llegada y confirmación (consumo tipo «atención»).") + '</div></div>'
    b += '<h2>6.6 Diagramas de flujo</h2>' + fig(IMG / "diag_154.png", "Validación de una reserva (sin cambios).", "80%")
    b += '<h3>Flujo nuevo · cancelación e inasistencia</h3>' + FLOW_SVG
    b += '<h2>6.7 Funciones del prototipo · nuevas o modificadas en v2</h2>' + table(["Función", "Qué hace", "Cómo ayuda a la solicitud"], [
        {"cls": "new", "cells": ["ruleOutcome(quién, min, paquete)", "Devuelve la consecuencia: a tiempo, tardía, centro, inasistencia o sesión individual sin descuento.", "Una sola fuente de la regla para diálogo y simulador."]},
        {"cls": "new", "cells": ["minsBetween, fmtMins", "Calculan la anticipación en minutos y la muestran como «h min».", "Límite exacto de 240 min."]},
        {"cls": "new", "cells": ["applyPenalty(cita, tipo)", "Crea un consumo de tipo «cancelación tardía» o «inasistencia» solo en paquetes; rechaza un segundo.", "Un solo descuento por cita."]},
        {"cls": "new", "cells": ["penaltyOf(id)", "Localiza el descuento válido de una cita.", "Etiquetas «−1 sesión» en agenda y detalle."]},
        {"cls": "chg", "cells": ["cancelAppointment()", "Diálogo con quién cancela, hora del aviso, motivo y vista previa; inasistencia con descuento.", "Recepción registra quién canceló."]},
        {"cls": "chg", "cells": ["reverseConsumption()", "También revierte descuentos, con motivo.", "Excepciones controladas."]},
        {"cls": "chg", "cells": ["agendaView(), appointmentDetail(), purchaseDetail()", "Indicador de descuentos, horario liberado, tipo de cada consumo.", "Historial claro."]},
        {"cls": "new", "cells": ["calcOut()", "Simulador con ejemplos: 6 h, exactamente 4 h, 3 h 59 min, 1 h, inasistencia, centro.", "Mostrar al cliente qué ve recepción."]},
    ], ["26%", "44%", "30%"])
    b += note("Las demás funciones de v1 (seed, validState, save, audit, commit, can/need, paid/owed, used/committed/free, validateBooking, newAppointment, arrive, finish, newBlock, priceForm, clockForm, etc.) se conservan; validState ahora acepta el estado «tardia» y la versión de datos 2.")
    b += '<h2>6.8 Esquemático de la interfaz (pantallas v2)</h2>'
    b += fig(V / "01_agenda_admin.png", "Agenda · indicador «Descuentos por regla 4 h» y panel de la regla.", "82%")
    b += '<div class="cols"><div>' + fig(V / "12_cancelar_a_tiempo.png", "A tiempo (5 h 30 min).") + '</div><div>' + fig(V / "13_cancelar_tardia.png", "Tardía (3 h 30 min).") + '</div><div>' + fig(V / "15_exactamente_4h.png", "Exactamente 4 h: a tiempo.") + '</div><div>' + fig(V / "16_tres_59.png", "3 h 59 min: tardía.") + '</div><div>' + fig(V / "14_cancelar_centro.png", "Canceló el centro.") + '</div><div>' + fig(V / "17_inasistencia.png", "Inasistencia en paquete.") + '</div></div>'
    b += fig(V / "18_agenda_resultados.png", "Resultado: horarios liberados y descuentos etiquetados.", "75%")
    b += '<div class="cols"><div>' + fig(V / "20_compra_tipos.png", "Consumos por tipo en la compra.") + '</div><div>' + fig(V / "22_simulador.png", "Simulador de la regla.") + '</div></div>'
    b += '<h2>6.9 Justificación del diseño (nuevo en v2)</h2>' + table(["Decisión", "Justificación"], [["Vista previa con color antes de confirmar", "Recepción ve la consecuencia y evita aplicar mal la regla (verde: conserva; rojo: −1; ámbar: sesión individual o caso especial)."], ["«¿Quién cancela?» como primera pregunta", "Es el dato que cambia la regla (CE-12)."], ["Hora del aviso editable y registrada", "Permite capturar avisos nocturnos o tras un corte sin perder trazabilidad (PC-12)."], ["Etiqueta «−1 sesión · tipo»", "El historial distingue cancelación tardía e inasistencia, como pidió el cliente."], ["Simulador en Reglas y equipo", "Explicar la regla al personal y al cliente sin modificar datos."]], ["32%", "68%"])
    b += '<h2>6.10 Alcance y límites</h2>' + table(["Aspecto", "Prototipo", "Versión real"], [["Roles", "Selector simulado", "Cuentas y permisos en servidor"], ["Almacenamiento", "localStorage (clave v2)", "Base de datos con respaldo (RF-24)"], ["Reloj", "Reloj demo", "Reloj del servidor (America/Mexico_City)"], ["Regla de 4 h", "Implementada en el navegador", "Validada en el servidor"], ["PC-10 a PC-13", "Implementado según la aprobación (v2.2)", "Validado en el servidor"]])
    return b + '</div>'

FLOW_SVG = '''<figure><svg viewBox="0 0 760 250" style="width:100%;font-family:Segoe UI,Arial;font-size:10px">
<defs><marker id="a2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#1b4f4a"/></marker></defs>
<rect x="290" y="5" width="180" height="30" rx="8" fill="#176b64"/><text x="380" y="24" text-anchor="middle" fill="#fff" font-weight="700">¿Qué ocurre con la cita?</text>
<g stroke="#1b4f4a" marker-end="url(#a2)"><line x1="330" y1="35" x2="95" y2="62"/><line x1="370" y1="35" x2="300" y2="62"/><line x1="410" y1="35" x2="510" y2="62"/><line x1="450" y1="35" x2="680" y2="62"/></g>
<rect x="10" y="64" width="170" height="28" rx="6" fill="#e7effa" stroke="#176b64"/><text x="95" y="82" text-anchor="middle">Cancela el paciente · ≥ 240 min</text>
<rect x="215" y="64" width="170" height="28" rx="6" fill="#e7effa" stroke="#176b64"/><text x="300" y="82" text-anchor="middle">Cancela el paciente · ≤ 239 min</text>
<rect x="425" y="64" width="170" height="28" rx="6" fill="#e7effa" stroke="#176b64"/><text x="510" y="82" text-anchor="middle">Cancela el centro</text>
<rect x="615" y="64" width="135" height="28" rx="6" fill="#e7effa" stroke="#176b64"/><text x="682" y="82" text-anchor="middle">No se presenta (tras 50 min)</text>
<g stroke="#1b4f4a" marker-end="url(#a2)"><line x1="95" y1="92" x2="95" y2="112"/><line x1="300" y1="92" x2="300" y2="112"/><line x1="510" y1="92" x2="510" y2="112"/><line x1="682" y1="92" x2="682" y2="112"/></g>
<rect x="10" y="114" width="170" height="26" rx="6" fill="#e4f0e9" stroke="#176b64"/><text x="95" y="131" text-anchor="middle">Vista previa verde</text>
<rect x="215" y="114" width="170" height="26" rx="6" fill="#e4f0e9" stroke="#176b64"/><text x="300" y="131" text-anchor="middle">¿Es paquete? (sí: rojo · no: ámbar, sin descuento)</text>
<rect x="425" y="114" width="170" height="26" rx="6" fill="#e4f0e9" stroke="#176b64"/><text x="510" y="131" text-anchor="middle">Vista previa azul · motivo</text>
<rect x="615" y="114" width="135" height="26" rx="6" fill="#e4f0e9" stroke="#176b64"/><text x="682" y="131" text-anchor="middle">¿Es paquete?</text>
<g stroke="#1b4f4a" marker-end="url(#a2)"><line x1="95" y1="140" x2="95" y2="160"/><line x1="300" y1="140" x2="300" y2="160"/><line x1="510" y1="140" x2="510" y2="160"/><line x1="682" y1="140" x2="682" y2="160"/></g>
<rect x="10" y="162" width="170" height="38" rx="6" fill="#fff" stroke="#1b4f4a"/><text x="95" y="178" text-anchor="middle" font-weight="700">«cancelada» · sin descuento</text><text x="95" y="192" text-anchor="middle">horario liberado</text>
<rect x="215" y="162" width="170" height="38" rx="6" fill="#fbeaea" stroke="#a33636"/><text x="300" y="178" text-anchor="middle" font-weight="700" fill="#8a2f2f">«cancelación tardía» · −1</text><text x="300" y="192" text-anchor="middle">si no hay descuento previo (ERR-12)</text>
<rect x="425" y="162" width="170" height="38" rx="6" fill="#fff" stroke="#1b4f4a"/><text x="510" y="178" text-anchor="middle" font-weight="700">«cancelada» · sin descuento</text><text x="510" y="192" text-anchor="middle">contacto pendiente</text>
<rect x="615" y="162" width="135" height="38" rx="6" fill="#fbeaea" stroke="#a33636"/><text x="682" y="178" text-anchor="middle" font-weight="700" fill="#8a2f2f">«inasistencia» · −1</text><text x="682" y="192" text-anchor="middle">(individual: sin descuento)</text>
<rect x="10" y="215" width="740" height="26" rx="6" fill="#0b0f17"/><text x="380" y="232" text-anchor="middle" fill="#fff">En todos los casos: movimiento con quién canceló, anticipación, hora del aviso y del registro · un solo descuento por cita · administración puede revertirlo con motivo</text>
</svg><figcaption>Flujo de cancelación e inasistencia · versión 2.</figcaption></figure>'''

def cierre():
    b = '<div class="sec"><h2>Referencias de imágenes y figuras</h2>' + table(["Elemento", "Fuente"], [["Logotipo UTM", "Imagen institucional proporcionada por el equipo."], ["Figuras 1 a 4", "Capturas de Slack 502_B_2 (FUE-01, FUE-02)."], ["Diagramas reutilizados", "Elaboración propia del equipo (versión 1 del documento)."], ["Diagramas de estados y flujo v2", "Elaboración propia a partir de SC-01."], ["Pantallas", "Prototipo Rehabilita_Agenda_v2.html con datos ficticios."], ["Plantilla", "IEEE Std 830-1998 adaptada (sustituida por ISO/IEC/IEEE 29148:2011)."]])
    b += '<h2>Declaración del uso de IA</h2><p>Se emplearon herramientas digitales de apoyo, entre ellas herramientas con inteligencia artificial, en la organización, redacción y revisión del contenido. El equipo revisó, editó y asume la responsabilidad del resultado final. Quienes firman este trabajo verificaron las fuentes.</p>'
    b += f'<img src="{uri(IMG/"p178_0.png")}" style="width:55mm;border:1px solid #c7d5ea"><p><b>Sánchez Aguilar Luis Angel</b><br>Líder del equipo 2 · Grupo 502-B<br>Ingeniería de software · Universidad Tecnológica de la Mixteca<br>Versión 1: 3 de noviembre de 2026 · Versión 2: {FECHA}</p></div>'
    return b

def toc(entries):
    return '<div class="sec"><h1>Índice</h1><table class="toc"><tbody>' + "".join(f"<tr><td>{a}</td><td>{x}</td></tr>" for a, x in entries) + "</tbody></table>" + LEGEND + "</div>"

FULL_TOC = [("<b>Presentación</b>", "Resumen, introducción, equipo, cómo leer"), ("<b>01 Evidencia de entrevistas</b>", "1.1–1.8 entrevista · <b>1.9 Solicitud de cambio SC-01 · 1.10 Respuesta del equipo (viabilidad, qué ve recepción, impacto, RF-24)</b>"), ("<b>02 SRS 0.4</b>", "Introducción, descripción, interfaces, RF (incl. RF-25 a RF-27), datos, calidad, permisos, estados, reglas, errores, criterios y trazabilidad"), ("<b>03 Método y métricas</b>", "Scrum + Kanban, cinco métricas"), ("<b>04 Plan de desarrollo</b>", "Orden, entregas e impacto de SC-01, riesgos"), ("<b>05 Minuta 0.4</b>", "Alcance, reglas actualizadas, pendientes, validación"), ("<b>06 Prototipo v2</b>", "UML, flujos, funciones nuevas, pantallas"), ("<b>Cierre</b>", "Referencias y declaración de IA")]

def full_doc():
    body = cover("Documento guía · Versión 2", "Evidencia de entrevistas · SRS 0.4 · Método y métricas · Plan · Minuta 0.4 · Prototipo v2. Incorpora la solicitud de cambio SC-01 (regla de 4 horas).", "Versión compacta del documento 502-B: mismo contenido, sin páginas de espacio vacío.")
    body += toc(FULL_TOC) + presentacion() + evidencia() + srs() + metodo() + plan() + minuta() + prototipo() + cierre()
    return page_html("502-B v2", body)

def srs_doc():
    body = cover("Especificación de requisitos de software · SRS 0.4 aprobado", "Plantilla IEEE 830 adaptada. Incluye la regla de 4 horas para paquetes (SC-01) y las decisiones aprobadas por el cliente el 30 de noviembre de 2026 (PC-10 a PC-13, RF-24).", "SRS completo versión 0.4 + resumen de la solicitud de cambio.")
    body += '<div class="sec"><h1>Resumen de la versión 0.4</h1>' + LEGEND + '<h2>Solicitud de cambio SC-01</h2><div class="qa"><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in CLIENT_MSG) + '</div></div>' + answer_block() + rf24_block() + '<h2>Aceptación formal del cliente (FUE-08)</h2>' + acceptance_quote() + decisions_table() + '<h3>Verificaciones pendientes</h3>' + verify_table() + '</div>'
    body += srs() + cierre()
    return page_html("SRS 0.4", body)

if __name__ == "__main__":
    D = ROOT / "Documentacion" / "Informes" / "Version2"
    render_pdf([
        (srs_doc(), D / "SRS_502_B_v2.pdf", "REHABILITA AGENDA · SRS 0.4", "Versión 2 · aprobada " + FAPR, "Especificación de requisitos de software · IEEE 830 adaptada", False),
    ])
