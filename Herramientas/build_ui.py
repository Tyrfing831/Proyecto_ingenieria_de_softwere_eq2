import json
from common import *

meta = json.loads((SHOTS / "meta.json").read_text(encoding="utf-8"))
LAND = "@page{size:Letter landscape;margin:12mm}"

def cover(ver, title, sub, h="180mm"):
    return f"""<div class="cover" style="height:{h}"><div><div style="font-size:9pt;color:#9fb0c8">Universidad Tecnológica de la Mixteca · Ingeniería de software · Grupo 502-B · Equipo 2</div>
<h1>Rehabilita <em>Agenda</em></h1><div class="sub">{title}</div><div class="vpill">Prototipo {"v2.2" if ver == "v2" else ver}</div></div>
<div class="box"><b>CONTENIDO</b><p style="margin:4px 0 0;color:#dfe6f2">{sub}</p></div></div>"""

def interfaz(ver):
    shots = meta[ver]
    body = cover(ver, "Pantallas del prototipo", "Únicamente las interfaces del prototipo " + ("Rehabilita_Agenda_v1.html (versión 1)" if ver == "v1" else "Rehabilita_Agenda_v2.html (versión 2.2: regla de 4 horas con las decisiones aprobadas por el cliente)") + f". {len(shots)} pantallas con datos ficticios.")
    for i, s in enumerate(shots, 1):
        body += f'<div class="sec"><h3 style="margin:0 0 4px">{i:02d} · {e(s["title"])}</h3><img src="{uri(SHOTS/ver/s["file"])}" style="width:100%;max-height:172mm;object-fit:contain;object-position:top;border:1px solid #d5dde8;border-radius:4px"></div>'
    return page_html("Interfaz " + ver, body, LAND)

def shot(ver, name, cap, h="150mm"):
    return f'<figure><img src="{uri(SHOTS/ver/name)}" style="max-height:{h};max-width:100%"><figcaption>{e(cap)}</figcaption></figure>'

def guia(ver):
    v2 = ver == "v2"
    b = cover(ver, "Guía de interfaz", "Cómo está organizada la interfaz, qué hace cada rol y paso a paso de las tareas principales" + (", incluida la regla de cancelación de 4 horas y las decisiones aprobadas por el cliente (v2.2)." if v2 else "."), "240mm")
    b += '<div class="sec"><h1>1. Cómo abrir y recorrer el prototipo</h1>'
    b += table(["Paso", "Qué hacer"], [
        ["1", f"Abrir <b>{'Prototipo/Funcional/Version2/Rehabilita_Agenda_v2.html' if v2 else 'Prototipo/Funcional/Version1/Rehabilita_Agenda_v1.html'}</b> con un navegador actual (Chrome, Edge o Firefox). No requiere instalación ni internet."],
        ["2", "Elegir el <b>rol de demostración</b> en la barra superior: Administración (Miguel), Recepción (Elena) o Terapeuta (Ana). Es una simulación: el sistema real usará cuentas individuales."],
        ["3", "Usar el <b>reloj demo</b> (botón con la hora, arriba a la derecha) para avanzar el tiempo y probar llegadas, confirmaciones" + (", inasistencias y la regla de 4 horas." if v2 else " e inasistencias.")],
        ["4", "Los datos son ficticios y se guardan en el navegador. «Reiniciar demostración» (barra lateral) restaura los ejemplos."],
    ], ["8%", "92%"])
    b += '<h2>Estructura de la pantalla</h2>' + table(["Zona", "Contenido", "Para qué sirve"], [
        ["Barra lateral", "Marca, navegación por rol, nota del prototipo", "Ir a Agenda, Pacientes, Paquetes y pagos, Movimientos y Reglas"],
        ["Barra superior", "Reloj demo, selector de rol, avatar", "Simular el momento del día y la persona que opera"],
        ["Contenido", "Encabezado, indicadores y paneles", "Trabajar sin cambiar de página"],
        ["Ventanas de diálogo", "Formularios y detalles", "Capturar con validación; los errores se explican sin perder lo escrito"],
    ], ["20%", "38%", "42%"])
    b += '<h2>Qué ve cada rol</h2>' + table(["Pantalla", "Administración", "Recepción", "Terapeuta"], [
        ["Agenda", "Toda", "Toda", "Solo la propia"], ["Pacientes", "Sí", "Sí", "No"], ["Paquetes y pagos", "Sí", "Sí", "No"],
        ["Movimientos", "Sí", "Sí", "No"], ["Reglas y equipo", "Sí (edita precios y bloqueos)", "Consulta", "Consulta"],
    ]) + '</div>'
    b += '<div class="sec"><h1>2. Agenda</h1>' + shot(ver, "01_agenda_admin.png", "Agenda diaria (administración)", "175mm")
    b += table(["Elemento", "Uso"], [
        ["Indicadores", "Citas del día, pacientes en recepción, atenciones confirmadas y " + ("descuentos por la regla de 4 h." if v2 else "capacidad (2 pacientes por bloque).")],
        ["Cuadrícula", "Una fila por hora y una columna por espacio. «+ Reservar» abre la reserva en ese bloque. 13:00–14:00 es descanso."],
        ["Filtros", "Por terapeuta y por estado de la cita."],
        ["Paneles", "«Preparar la atención» (próximos pacientes) y la regla «Reservar ≠ consumir»" + (" junto con el resumen de la regla de 4 horas." if v2 else ".")],
    ], ["22%", "78%"]) + '</div>'
    b += '<div class="sec"><h1>3. Reservar una cita</h1><div class="cols"><div>' + shot(ver, "02_nueva_cita.png", "Nueva cita", "120mm") + '</div><div>'
    b += '<ol><li>Pulsar <b>+ Nueva cita</b> o «+ Reservar» en un bloque libre.</li><li>Elegir paciente, fecha (hoy a 30 días), bloque, terapeuta y espacio.</li><li>El aviso muestra cuántas sesiones libres tiene y qué compra se usará (la más antigua con disponibilidad).</li><li>Si la compra tiene adeudo, solo administración autoriza con motivo.</li><li>Confirmar. Si el terapeuta, el espacio o el paciente están ocupados, se rechaza y se explica el motivo.</li></ol>'
    b += note("La cita <b>compromete</b> una sesión; no la consume. Solo la confirmación del terapeuta la convierte en utilizada.") + '</div></div>'
    b += '<h2>Detalle de cita y acciones</h2><div class="cols"><div>' + shot(ver, "03_detalle_cita.png", "Detalle de cita", "110mm") + '</div><div>'
    b += table(["Acción", "Quién", "Cuándo"], [
        ["Registrar llegada", "Recepción / Admin.", "El día de la cita, antes de terminar los 50 min"],
        ["Confirmar atención", "Terapeuta de la cita", "Después de los 50 min; consume 1 sesión"],
        ["Reprogramar", "Recepción / Admin.", "Antes del inicio; conserva la cita original" + ("; con menos de 4 h a petición del paciente cuenta como cancelación tardía" if v2 else "")],
        ["Cancelar" + (" cita…" if v2 else ""), "Recepción / Admin." if v2 else "Recepción / Admin. (centro: Admin.)", "Antes del inicio" + (" (el centro, en cualquier momento)" if v2 else "")],
        ["Registrar inasistencia", "Recepción / Admin.", "Al terminar el tiempo de atención"],
    ]) + '</div></div></div>'
    if v2:
        b += '<div class="sec"><h1>4. Cancelar una cita (regla de 4 horas · nuevo en v2)</h1>'
        b += '<ol><li>Abrir la cita y pulsar <b>Cancelar cita…</b>.</li><li>Indicar <b>quién cancela</b>: el paciente o el centro.</li><li>Revisar la <b>hora en que avisó</b> el paciente (por defecto, la hora actual). Si avisó antes de que se capturara, se escribe la hora del aviso: el sistema guarda también la hora de captura (PC-12).</li><li>Escribir el motivo. Antes de confirmar, el recuadro de color muestra la consecuencia exacta.</li><li>Confirmar. El horario queda disponible de inmediato.</li></ol>'
        b += table(["Color del recuadro", "Significado"], [
            ['<span class="tag tn">VERDE</span>', "A tiempo (4 h o más) o canceló el centro: conserva la sesión."],
            ['<span class="tag" style="background:#a33636">ROJO</span>', "Cancelación tardía (menos de 4 h) o inasistencia en paquete: se descuenta 1 sesión."],
            ['<span class="tag tm">ÁMBAR</span>', "Sesión individual: se mantiene el manejo actual, sin descuento (PC-10); o la cita ya inició."],
        ], ["22%", "78%"])
        b += '<div class="cols"><div>' + shot(ver, "12_cancelar_a_tiempo.png", "A tiempo: 5 h 30 min", "95mm") + '</div><div>' + shot(ver, "13_cancelar_tardia.png", "Tardía: 3 h 30 min", "95mm") + '</div></div></div>'
        b += '<div class="sec"><h2>El caso límite: exactamente 4 horas</h2><div class="cols"><div>' + shot(ver, "15_exactamente_4h.png", "Cita 14:00, aviso 10:00 → 4 h 00 min: a tiempo", "95mm") + '</div><div>' + shot(ver, "16_tres_59.png", "Cita 14:00, aviso 10:01 → 3 h 59 min: tardía", "95mm") + '</div></div>'
        b += note("Regla: anticipación = inicio de la cita − hora del aviso, en minutos. Si es <b>240 o más</b> (incluye exactamente 4:00), conserva la sesión; con 239 o menos se descuenta.")
        b += '<div class="cols"><div>' + shot(ver, "14_cancelar_centro.png", "Canceló el centro: sin descuento", "95mm") + '</div><div>' + shot(ver, "17_inasistencia.png", "Inasistencia en paquete: −1 sesión", "95mm") + '</div></div></div>'
        b += '<div class="sec"><h2>Dónde se ve el resultado</h2>' + shot(ver, "18_agenda_resultados.png", "Agenda: horarios liberados y «Otros movimientos del día» con etiquetas de descuento", "120mm")
        b += '<div class="cols"><div>' + shot(ver, "19_detalle_tardia.png", "Detalle de una cancelación tardía", "80mm") + '</div><div>' + shot(ver, "20_compra_tipos.png", "La compra muestra el tipo de cada descuento", "80mm") + '</div></div></div>'
        b += '<div class="sec"><h2>Simulador de la regla (Reglas y equipo)</h2>' + shot(ver, "22_simulador.png", "Botones de ejemplo: 6 h, exactamente 4 h, 3 h 59 min, 1 h, no se presentó, canceló el centro", "90mm")
        b += table(["Situación", "Qué ve recepción", "Sesión"], [
            ["Avisa 6 h antes", "Verde · «A tiempo · 6 h 00 min»", "Se conserva"], ["Avisa exactamente 4 h antes", "Verde · «A tiempo · 4 h 00 min»", "Se conserva"],
            ["Avisa 3 h 59 min antes", "Rojo · «Cancelación tardía»", "−1 (cancelación tardía)"], ["No se presenta", "Rojo · «Inasistencia»", "−1 (inasistencia)"],
            ["Cancela el centro", "Verde · «Canceló el centro · sin descuento»", "Se conserva; contactar al paciente"],
        ]) + note("Administración puede <b>revertir un descuento</b> con motivo (botón «Revertir descuento…»); el registro original se conserva en Movimientos.") + '</div>'
        b += '<div class="sec"><h1>5. Reprogramar con la regla de 4 horas (v2.2 · PC-11)</h1><div class="cols"><div>' + shot(ver, "23_reprogramacion_tardia.png", "Reprogramación tardía a petición del paciente", "165mm") + '</div><div>'
        b += '<ol><li>Abrir la cita y pulsar <b>Reprogramar</b>.</li><li>Elegir la nueva fecha, bloque, terapeuta y espacio, y escribir el motivo.</li><li>Indicar <b>quién solicita el cambio</b>: el paciente o el centro.</li><li>Revisar la <b>hora en que avisó</b>.</li><li>Leer la vista previa y pulsar <b>Confirmar cambio</b>.</li></ol>'
        b += table(["Caso", "Resultado"], [["Paciente, 4 h o más antes", "Sin descuento; la reserva pasa a la nueva cita."], ["Paciente, menos de 4 h (paquete)", "La cita original cuenta como <b>cancelación tardía</b> (−1 sesión); la nueva usa otra sesión libre."], ["Lo solicita el centro", "Sin descuento, a cualquier hora."], ["Sesión individual", "Sin descuento (PC-10)."]], ["40%", "60%"])
        b += shot(ver, "24_reprogramacion_centro.png", "Si el cambio lo solicita el centro, se conserva la sesión.", "40mm") + '</div></div></div>'
        b += '<div class="sec"><h2>Aviso capturado después (PC-12) y reversión de un descuento (PC-13)</h2><div class="cols"><div>' + shot(ver, "25_aviso_captura.png", "Cita 14:00: avisó 10:00, se registró 10:07 → conserva la sesión", "120mm") + '</div><div>'
        b += note("Cuenta la <b>hora en que avisó el paciente</b>. Movimientos muestra el aviso y la captura (por ejemplo, «Aviso registrado con retraso (10:00 → 10:07)»).") + note("<b>Revertir descuento…</b> (solo administración): pide el motivo, restituye la sesión y conserva el movimiento original con quién, cuándo y por qué.", "ok") + '</div></div>'
        b += shot(ver, "26_movimientos_v22.png", "Movimientos: reprogramación tardía y su reversión", "95mm") + '</div>'
        n = 6
    else:
        b += '<div class="sec"><h1>4. Cancelar o registrar inasistencia (v1)</h1>' + shot(ver, "12_cancelar_v1.png", "Cancelación con motivo obligatorio", "110mm")
        b += note("En la versión 1 cancelar o faltar <b>no descuenta</b> sesiones: solo libera la reserva y guarda el motivo. La cancelación del centro la registra administración.", "warn") + '</div>'
        n = 5
    b += f'<div class="sec"><h1>{n}. Pacientes</h1><div class="cols"><div>' + shot(ver, "04_pacientes.png", "Lista de pacientes", "90mm") + '</div><div>' + shot(ver, "05_registrar_paciente.png", "Registrar paciente", "90mm") + '</div></div>'
    b += '<ul><li>Nombre completo, fecha de nacimiento y teléfono son obligatorios.</li><li>Si coinciden nombre y fecha, el sistema advierte y pide revisar el teléfono; nunca fusiona registros.</li><li>«Ver ficha» muestra sesiones utilizadas, reservadas y libres, compras, adeudos y citas.</li></ul>' + shot(ver, "06_ficha_paciente.png", "Ficha del paciente", "95mm") + '</div>'
    b += f'<div class="sec"><h1>{n+1}. Paquetes y pagos</h1>' + shot(ver, "07_paquetes.png", "Catálogo y compras", "110mm")
    b += '<div class="cols"><div>' + shot(ver, "08_detalle_compra.png", "Detalle de compra", "85mm") + '</div><div>' + shot(ver, "09_registrar_abono.png", "Registrar abono", "85mm") + '</div></div>'
    b += '<ul><li><b>Registrar adquisición</b> agrega sesiones; no registra pago.</li><li><b>Registrar abono</b>: importe, fecha, medio y referencia. No se aceptan sobrepagos.</li><li>Solo administración corrige pagos o consumos, siempre con motivo.</li></ul></div>'
    hist = "21_movimientos.png" if v2 else "13_movimientos.png"
    b += f'<div class="sec"><h1>{n+2}. Movimientos, reglas y vista del terapeuta</h1>' + shot(ver, hist, "Movimientos: cada operación con fecha, responsable y detalle", "85mm")
    b += '<div class="cols"><div>' + shot(ver, "27_reglas_aprobadas.png" if v2 else "10_reglas_equipo.png", "Reglas y equipo" + (" (decisiones aprobadas)" if v2 else ""), "95mm") + '</div><div>' + shot(ver, "11_agenda_terapeuta.png", "Vista del terapeuta", "95mm") + '</div></div>'
    b += note("El terapeuta solo ve su agenda y las reglas; confirma sus atenciones y no ve importes.") + '</div>'
    return page_html("Guía " + ver, b)

jobs = []
for ver, folder in [("v1", "Version1"), ("v2", "Version2")]:
    jobs.append((interfaz(ver), ROOT / "Prototipo" / "Funcional" / folder / f"Interfaz_Prototipo_{ver}.pdf", "REHABILITA AGENDA · 502-B · Equipo 2", f"Interfaz del prototipo {'v2.2' if ver == 'v2' else ver}", "Pantallas del prototipo · datos ficticios", True))
    jobs.append((guia(ver), ROOT / "Prototipo" / "Funcional" / folder / f"Guia_de_Interfaz_{ver}.pdf", "REHABILITA AGENDA · 502-B · Equipo 2", f"Guía de interfaz {'v2.2' if ver == 'v2' else ver}", "Guía de interfaz del prototipo", False))
render_pdf(jobs)
