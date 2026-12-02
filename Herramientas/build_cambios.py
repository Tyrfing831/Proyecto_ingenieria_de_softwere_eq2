from build_doc import *

def cambios_doc():
    b = cover("Cambios realizados · Versión 2", "Solicitud de cambio SC-01 del cliente sobre la minuta 0.3. Lista de cambios para aprobación, respuesta a las preguntas y registro de decisión.", "Resumen · respuestas al cliente · CR-01 a CR-18 · preguntas pendientes · aprobación por cambio.")
    b += '<div class="sec"><h1>1. Resumen para el cliente</h1>'
    b += kv([["Solicitud", "SC-01 · Miguel Herrera, tras revisar la minuta 0.3 (FUE-07)."], ["Qué cambia", "Regla de 4 horas para paquetes: cancelar con 4 h o más conserva la sesión; con menos de 4 h o sin presentarse se descuenta 1 sesión. Si cancela el centro no hay descuento. El horario se libera de inmediato y cada cita genera un solo descuento, con su tipo en el historial."], ["Versiones", "SRS 0.3 → <b>0.4</b> · Minuta 0.3 → <b>0.4</b> · Prototipo v1 → <b>v2</b>."], ["Impacto", "≈ 26 horas-persona; entrega 5 +0.5 semana; plan de 10 a 10.5 semanas."], ["Entregables v2", "502_B_2_v2.pdf (documento completo, compacto) · SRS_502_B_v2.pdf · este documento · Rehabilita_Agenda_v2.html · Interfaz_Prototipo_v2.pdf · Guia_de_Interfaz_v2.pdf."], ["Estado", "<b>Aprobado por el cliente el " + FAPR + "</b> (FUE-08): SC-01, PC-10 a PC-13, RPO/RTO de RF-24 y plan de 10.5 semanas. Respuestas en la sección 4; registro en la sección 5."]])
    b += '<h2>Mensaje del cliente</h2><div class="qa"><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in CLIENT_MSG) + '</div></div></div>'
    b += '<div class="sec"><h1>2. Respuesta a sus preguntas</h1>' + answer_block() + rf24_block() + '</div>'
    b += '<div class="sec"><h1>3. Lista de cambios realizados</h1>' + table(["ID", "Cambio", "Secciones", "Antes (v1 · 0.3)", "Después (v2 · 0.4)"], cr_rows(), ["7%", "21%", "12%", "28%", "32%"])
    b += '<h2>Reglas nuevas y modificadas</h2>' + table(["ID", "Regla", "Detalle", "Fuente", "Tipo"], [[r[0], r[1], r[2], r[3], tag(r[4])] for r in RULES_NEW], ["8%", "18%", "52%", "12%", "10%"])
    b += '<h2>Requisitos funcionales nuevos y modificados</h2>' + table(["ID", "Enunciado", "Fuente", "Prioridad", "Tipo"], [[r[0], r[1], r[2], r[3], tag(r[4])] for r in RF_CHANGED], ["20%", "54%", "11%", "7%", "8%"])
    b += '<h2>Criterios de aceptación nuevos</h2>' + table(["ID", "Regla", "Dado", "Cuando", "Entonces"], CA_NEW, ["7%", "12%", "24%", "27%", "30%"])
    b += note("Los escenarios CA-15 a CA-21 se ejecutaron en el prototipo v2 con el resultado esperado (incluido el límite exacto 10:00 → a tiempo y 10:01 → tardía para una cita a las 14:00).", "ok")
    b += '<h2>Cambios en el prototipo</h2><div class="cols"><div>' + fig(V / "15_exactamente_4h.png", "Ejemplo pedido: aviso justo 4 h antes.") + '</div><div>' + fig(V / "16_tres_59.png", "Un minuto después: cancelación tardía.") + '</div></div>'
    b += fig(V / "18_agenda_resultados.png", "Agenda con horarios liberados y descuentos etiquetados por tipo.", "62%") + '</div>'
    b += '<div class="sec"><h1>4. Preguntas al cliente y sus respuestas</h1>' + table(["ID", "Pregunta", "Respuesta del cliente (FUE-08 · " + FAPR + ")"], [[r[0], r[1], r[2]] for r in PC_NEW] + [["RF-24", "¿Acepta la propuesta de RPO (ninguna operación confirmada se pierde) y RTO (≤ 4 horas hábiles)?", "<b>Sí.</b> Recuperar el servicio en hasta 4 horas hábiles conservando todas las operaciones confirmadas. La verificación queda pendiente de la prueba de restauración (CA-23)."], ["Plan", "¿Acepta el ajuste de 10 a 10.5 semanas?", "<b>Sí.</b>"]], ["8%", "46%", "46%"])
    b += '<h1 style="margin-top:12px">5. Aprobación por cambio</h1><p>El cliente aprobó SC-01 y las decisiones PC-10 a PC-13 el ' + FAPR + ' (FUE-08); los cambios CR-01 a CR-18 implementan esa solicitud.</p>'
    b += table(["ID", "Cambio", "Aprueba", "Rechaza", "Comentarios"], [[r[0], r[1], "☑", "☐", "Aprobado con SC-01 (FUE-08)"] for r in cr_rows()], ["7%", "45%", "9%", "9%", "30%"])
    b += '<h2>Registro de la decisión</h2>' + table(["Elemento", "Registro"], [["Versión revisada", "SRS 0.4 · Minuta 0.4 · Prototipo v2 (informe rápido v2)"], ["Resultado global", "☑ Aprobado  ☐ Aprobado con cambios  ☐ Rechazado · con verificaciones pendientes (4 h exactas, reprogramación tardía, reversión y restauración de RF-24)"], ["Nombre de quien aprueba", "Miguel Herrera, administrador del centro"], ["Fecha", FAPR], ["Enlace del mensaje de aprobación en Slack", "Hilo del informe rápido v2 (FUE-08)"], ["Firma", "Aprobación por mensaje en Slack"]], ["36%", "64%"])
    b += note("Elaborado por el Equipo 2 (502-B). Se emplearon herramientas digitales de apoyo, entre ellas herramientas con inteligencia artificial, en la organización, redacción y revisión del contenido. El equipo revisó, editó y asume la responsabilidad del resultado final.")
    b += '</div>'
    return page_html("Cambios realizados v2", b)

if __name__ == "__main__":
    D = ROOT / "Documentacion" / "Informes" / "Version2"
    render_pdf([
        (cambios_doc(), D / "Cambios_realizados_v2.pdf", "REHABILITA AGENDA · Cambios realizados", "SC-01 · aprobado " + FAPR, "Cambios aprobados por el cliente · " + FAPR, False),
    ])
