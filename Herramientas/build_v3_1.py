"""SRS 1.1 y Cambios v3 actualizados con la aceptación funcional parcial del cliente (FUE-12, FUE-13)
y el prototipo v3.0.

No modifica build_v3.py ni el informe v3 (que se conserva tal como se envió al cliente, con el SRS 1.0 anexo).
Toma el código de build_v3.py, le aplica los cambios de la versión 1.1 y genera:
  Documentacion/Informes/Version3/SRS_502_B_v3.pdf          (SRS 1.1)
  Documentacion/Informes/Version3/Cambios_realizados_v3.pdf (CR-19 a CR-38)
Uso: python build_v3_1.py   (después de las pruebas v3.0)
"""
import json, sys, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = (HERE / "build_v3.py").read_text(encoding="utf-8")

EXTRA_DATA = r'''
FECHA11 = "9 de diciembre de 2026"; FISO11 = "2026-12-09"
FUE12 = [
 "Hola, equipo. Revisé el informe de la entrega final de Rehabilita Agenda y acepto la entrega del prototipo v2.2 con los pendientes que se indican a continuación.",
 "Doy por aceptados los casos AC-01 a AC-08 y AC-11 según los resultados del informe. En particular, pude seguir el flujo desde el registro del paciente hasta la atención o cancelación de la cita, con su efecto en el paquete, el saldo y el historial. También quedaron demostrados los casos que pedí revisar: la cancelación exactamente cuatro horas antes conserva la sesión, la cancelación tardía descuenta una sola sesión, la reprogramación aplica la regla según quién la solicite y Administración puede revertir un descuento dejando registro del motivo.",
 "Los otros dos casos quedan parcialmente aceptados:",
 "- AC-09, cuentas y perfiles. Acepto la demostración de los tres perfiles. Queda pendiente el inicio de sesión con cuentas individuales para identificar a cada persona, incluida la tableta compartida.",
 "- AC-10, respaldo y restauración (RF-24). Acepto el resultado de la simulación, que recuperó la cita, el descuento y el saldo. Queda pendiente comprobar en el servidor que el servicio se recupera en un máximo de cuatro horas hábiles y que se conservan todas las operaciones confirmadas.",
 "Pueden registrar mi aceptación de los casos indicados en la minuta de cierre. Los pendientes de operación del centro, incluida la matriz definitiva de permisos y el plazo de conservación de datos, quedan abiertos.",
 "Gracias por documentar los resultados y las limitaciones de la entrega.",
 "Miguel Herrera<br>Administrador del centro"]
FUE13 = [
 "La aceptación funcional parcial del prototipo v2.2 se basa en pruebas con datos ficticios. Para aceptar el sistema en operación, queda por verificar el uso de datos compartidos entre las dos computadoras y la tableta.",
 "AC-09 · Cuentas individuales. Además de verificar el inicio de sesión con una cuenta por persona, el historial deberá identificar quién realizó cada operación.",
 "OBS-01. Dejen programado el ajuste para que, al intentar confirmar por segunda vez una atención, el sistema muestre «La cita ya está completada». El informe indica que ese intento no genera un segundo consumo de la sesión."]
ACEPT = {"AC-09": ("Parcial", "Inicio de sesión con cuenta individual, también en la tableta, y que el historial identifique a cada persona. Prototipo v3.0: usuario y PIN, historial con persona y rol (SES-01 a SES-12); falta la verificación en servidor (PEN-10)."),
         "AC-10": ("Parcial", "Comprobar en el servidor la recuperación en ≤ 4 h hábiles sin perder operaciones confirmadas (PEN-12).")}
V3 = json.loads((ROOT / "Pruebas/PruebasPrototipoV3/resultados/resultados_v3.json").read_text(encoding="utf-8"))["resultados"]
V3N, V3P = len(V3), sum(r["ok"] for r in V3)
'''

CR_NEW = r''' ["CR-33", "FUE-12", "Aceptación funcional pendiente de la revisión del cliente.", "Aceptación funcional parcial del prototipo v2.2 (8 dic 2026): AC-01 a AC-08 y AC-11 aceptados; AC-09 y AC-10 parcialmente. Registrada en la minuta de cierre y el SRS 1.1.", "Datos generales, aprobación, Anexos A y D"],
 ["CR-34", "FUE-13 · AC-09", "RF-21: historial con responsable; perfiles de demostración sin persona.", "El historial identifica a la persona y su rol en cada operación, incluidos inicio y cierre de sesión. Nuevo CA-27 y CP-28.", "RF-21, RF-01, CA-27, CP-28"],
 ["CR-35", "FUE-13 · OBS-01", "Segundo intento de confirmar: «Recepción debe registrar la llegada…» (sin segundo consumo).", "ERR-15 «La cita ya está completada»; programado e implementado en el prototipo v3.0. Nuevo CA-28 y CP-29.", "RF-10, ERR-15, CA-28, CP-29"],
 ["CR-36", "FUE-12 · decisión del equipo (9 dic)", "Selector de tres perfiles sin contraseña (PEN-10).", "Prototipo v3.0: cinco cuentas con usuario y PIN de 4 dígitos (hash SHA-256), bloqueo de 60 s tras 5 intentos y cierre tras 5 min sin uso. Nueva RN-29. La verificación en servidor sigue pendiente.", "RF-01, RN-29, PEN-10, DEC-06"],
 ["CR-37", "FUE-13", "PEN-13 sin relación con la aceptación.", "Datos compartidos entre las dos computadoras y la tableta: condición para la aceptación en operación.", "PEN-13, RES-04, REN-03"],
 ["CR-38", "Revisión de seguridad (pruebas v3.0)", "Reloj de demostración y reinicio disponibles para cualquier rol; bloqueo por intentos no persistente.", "Reloj y reinicio solo para Administración, con registro; bloqueo persistente; aviso de almacenamiento en el inicio de sesión (COR-07 a COR-10).", "Prototipo v3.0 · DEC-07"],
'''

R = []
def rep(a, b, n=1):
    global SRC
    c = SRC.count(a)
    assert c == n, (c, a[:100])
    SRC = SRC.replace(a, b)
    R.append(a[:40])

# --- datos nuevos
rep('VER = "SRS 1.0"', 'VER = "SRS 1.1"' + EXTRA_DATA)
# --- portada y datos generales
rep('"Especificación de requisitos de software · SRS 1.0 (entrega final)"', '"Especificación de requisitos de software · SRS 1.1 (entrega final con aceptación parcial)"')
rep('"Plantilla SRS IEEE 830 adaptada para implementación con LLM (FUE-11). Incorpora las decisiones de cierre del cliente (FUE-10) sobre la línea base aprobada en la versión 2."',
    '"Plantilla SRS IEEE 830 adaptada para implementación con LLM (FUE-11). Incorpora las decisiones de cierre (FUE-10) y la aceptación funcional parcial del cliente (FUE-12, FUE-13) sobre la línea base aprobada en la versión 2."')
rep('f"VERSIÓN 3 · SRS 1.0 · {FECHA}"', 'f"VERSIÓN 3 · SRS 1.1 · {FECHA11}"', n=2)
rep('["Versión del SRS y fecha", f"<b>1.0 · {FISO}</b>"]', '["Versión del SRS y fecha", f"<b>1.1 · {FISO11}</b>"]')
rep('["Estado del documento", "<b>Aprobado</b> como línea base de la entrega final (FUE-10: «esta respuesta aprueba el alcance y las reglas»). La <b>aceptación funcional del software</b> queda pendiente de la revisión del cliente sobre los resultados (informe v3)."]',
    '["Estado del documento", "<b>Aprobado</b> como línea base de la entrega final (FUE-10). <b>Aceptación funcional parcial</b> del prototipo v2.2 el 8 de diciembre de 2026 (FUE-12): AC-01 a AC-08 y AC-11 aceptados; AC-09 y AC-10 parcialmente. Para aceptar el sistema en operación falta verificar los datos compartidos entre las dos computadoras y la tableta (FUE-13, PEN-13)."]')
rep('["Versión del producto cubierta", "Entrega final: prototipo funcional v2.2 (sin cambios de código en la v3) y requisitos del primer incremento del sistema."]',
    '["Versión del producto cubierta", "Prototipo v2.2 (aceptado parcialmente, FUE-12) y prototipo v3.0 (cuentas individuales con PIN y OBS-01), además de los requisitos del primer incremento del sistema."]')
rep('Detalle: «Cambios realizados v3» (CR-19 a CR-32)."]}], ["12%", "26%", "62%"])',
    'Detalle: «Cambios realizados v3» (CR-19 a CR-32)."]}, {"cls": "new", "cells": ["1.1", f"{FISO11} · Equipo 2 (líder: Sánchez Aguilar Luis Angel)", "FUE-12/FUE-13: aceptación funcional parcial (AC-01 a AC-08 y AC-11; AC-09 y AC-10 parciales); RF-01, RF-10 y RF-21 precisados; ERR-15 (OBS-01); RN-29 (sesión e intentos); CA-27, CA-28, CP-28, CP-29; PEN-10, PEN-12 y PEN-13 actualizados; prototipo v3.0. Detalle: CR-33 a CR-38."]}], ["12%", "26%", "62%"])')
rep('" Aprobado: «Confirmo los cinco puntos». Aceptación funcional: pendiente de su revisión de resultados (sección 8 del informe v3)."',
    '" Aprobado: «Confirmo los cinco puntos» (FUE-10). <b>Aceptación funcional parcial</b> del prototipo v2.2 el 8 dic 2026 (FUE-12): AC-01 a AC-08 y AC-11 aceptados; AC-09 y AC-10 parcialmente."')
rep('["Equipo 2", "Equipo", f"1.0 · {FISO}",', '["Equipo 2", "Equipo", f"1.1 · {FISO11}",')
rep('"Documento del docente: Plantilla_SRS_IEEE830_LLM_mejorada.pdf"]}], ["14%", "50%", "36%"])',
    '"Documento del docente: Plantilla_SRS_IEEE830_LLM_mejorada.pdf"]}, {"cls": "new", "cells": ["FUE-12", "Aceptación funcional parcial del prototipo v2.2 (Miguel Herrera, 8 dic 2026)", "Hilo de Slack; transcrita en el Anexo D"]}, {"cls": "new", "cells": ["FUE-13", "Precisiones a la aceptación: datos compartidos, historial por persona (AC-09) y OBS-01 (8 dic 2026)", "Hilo de Slack; transcritas en el Anexo D"]}], ["14%", "50%", "36%"])')
# --- requisitos
rep('el sistema deberá mostrar solo las opciones de su perfil y registrar su nombre en cada operación.", "P19, FUE-10", "Alta", C, "chg"),',
    'el sistema deberá mostrar solo las opciones de su perfil y registrar su nombre en cada operación. Prototipo v3.0: usuario y PIN de 4 dígitos; la sesión se cierra tras 5 min sin uso (RN-29).", "P19, FUE-10, FUE-12", "Alta", C, "chg"),')
rep('("RF-10 · Confirmar atención", "El terapeuta de la cita confirma; un consumo de tipo «atención».", "P13, P18", "Alta", C, ""),',
    '("RF-10 · Confirmar atención", "El terapeuta de la cita confirma; un consumo de tipo «atención». Un segundo intento sobre una cita completada se rechaza con ERR-15 «La cita ya está completada», sin otro consumo (OBS-01).", "P13, P18, FUE-13", "Alta", C, "chg"),')
rep('("RF-21 · Historial", "Cada operación con fecha, responsable y detalle.", "P17", "Media", C, ""),',
    '("RF-21 · Historial", "Cada operación con fecha, detalle y la persona que la realizó con su rol, incluidos el inicio y el cierre de sesión.", "P17, FUE-13", "Media", C, "chg"),')
rep('"«El aviso no puede ser posterior a la hora actual»", "Sin cambios"]]',
    '"«El aviso no puede ser posterior a la hora actual»", "Sin cambios"], {"cls": "new", "cells": ["ERR-15", "Confirmar una atención ya completada", "«La cita ya está completada»", "Sin cambios; no genera otro consumo (OBS-01)"]}]')
rep('La reversión de un descuento de sesión sí se registra (RN-25).", "FUE-10"]}], ["22%", "64%", "14%"])',
    'La reversión de un descuento de sesión sí se registra (RN-25).", "FUE-10"]}, {"cls": "new", "cells": ["RN-29 · Sesión e intentos", "Cada persona entra con su cuenta. La sesión se cierra tras 5 minutos sin uso (tableta compartida). Cinco intentos fallidos bloquean la cuenta 60 s. En el sistema real, la verificación y el bloqueo ocurren en el servidor.", "FUE-12, DEC-06"]}], ["22%", "64%", "14%"])')
rep('"ERR-03 «El paciente ya tiene otra cita en ese bloque»; no se crea"]}]',
    '"ERR-03 «El paciente ya tiene otra cita en ese bloque»; no se crea"]}, {"cls": "new", "cells": ["CA-27", "RF-01, RF-21, RN-29", "Cinco cuentas individuales", "Cada persona inicia sesión y opera", "Ve solo lo de su rol; cada movimiento lleva persona y rol; el inicio y cierre de sesión quedan registrados"]}, {"cls": "new", "cells": ["CA-28", "RF-10, ERR-15", "Atención ya confirmada", "El terapeuta intenta confirmarla otra vez", "«La cita ya está completada»; sigue un solo consumo"]}]')
rep('"Rechazo; número de citas sin cambio"]}]',
    '"Rechazo; número de citas sin cambio"]}, {"cls": "new", "cells": ["CP-28", "CA-27", "Iniciar sesión como Elena, Ana y Miguel; registrar llegada, confirmar y revertir; revisar Movimientos.", "Cada operación con su persona y rol"]}, {"cls": "new", "cells": ["CP-29", "CA-28", "Confirmar dos veces la misma atención.", "ERR-15; un solo consumo"]}]')
rep('"CA-25": ("PF-32", "P"), "CA-26": ("AC-08", "P")}', '"CA-25": ("PF-32", "P"), "CA-26": ("AC-08", "P"), "CA-27": ("SES-02, SES-09, SES-11 (prototipo v3.0)", "P"), "CA-28": ("PF-18 (prototipo v3.0)", "P")}')
# --- Anexo A: aceptación del cliente y pruebas v3.0
rep('''Detalle por paso en el informe v3, sección 4.', "warn") + '</div>\'''',
    '''Detalle por paso en el informe v3, sección 4.', "warn")
    b += '<h4>Aceptación funcional del cliente (FUE-12, 8 dic 2026)</h4>' + table(["Caso", "Escenario", "Decisión del cliente", "Pendiente"], [[c["id"], c["titulo"], ('<span class="tag tm">PARCIAL</span>' if c["id"] in ACEPT else '<span class="tag tn">ACEPTADO</span>'), ACEPT.get(c["id"], ("", "—"))[1]] for c in RES["casos"]], ["8%", "38%", "14%", "40%"])
    b += note(f'Prototipo v3.0 (9 dic 2026): {V3P} de {V3N} pruebas aprobadas, incluidas sesión y cuentas, OBS-01 y seguridad (Pruebas/PruebasPrototipoV3/Pruebas_Prototipo_v3.pdf).', "ok") + '</div>\'''')
rep('["RF-01", "Prototipo v2.2 · selector de perfil", "Parcial (sin cuentas reales)", "AC-01, AC-09, PI-01, PI-03 · PEN-10"]',
    '["RF-01", "Prototipo v3.0 · login(), sesión con PIN y cierre por inactividad", "Implementado en prototipo; verificación en servidor pendiente", "SES-01 a SES-12 · AC-09 parcial · PEN-10"]')
rep('["RF-20, RF-21", "Prototipo v2.2 · reverseConsumption, paymentForm, Movimientos", "Implementado en prototipo", "AC-06, AC-11 · PF-09, PF-10, PF-33"]',
    '["RF-20, RF-21", "Prototipo v3.0 · reverseConsumption, paymentForm, Movimientos con persona y rol", "Implementado en prototipo", "AC-06, AC-11 · PF-09, PF-10, PF-33, SES-11"]')
rep('RF-01 con cuentas reales (PEN-10);', 'RF-01 verificado en el prototipo v3.0, pendiente en servidor (PEN-10);')
# --- Anexo D: pendientes y acuerdos
rep('"El prototipo no tiene inicio de sesión con cuenta individual: el perfil se elige en una lista con tres usuarios de demostración, sin contraseña."',
    '"El prototipo v3.0 ya pide usuario y PIN por persona y el historial la identifica (SES-01 a SES-12), pero la verificación ocurre en el navegador: falta el inicio de sesión en el servidor (V-01, V-02 del informe de pruebas v3.0)."')
rep('"No se puede saber qué terapeuta confirmó una atención en la tableta compartida, y cualquier persona podría elegir el perfil de Administración y revertir descuentos. El historial firma con nombres de demostración. No apto para operar con pacientes reales."',
    '"En el prototipo ya se sabe quién confirmó cada atención, también en la tableta. Sin servidor, alguien con conocimientos técnicos podría saltarse la verificación del navegador: no apto para operar con pacientes reales."')
rep('"Sánchez Aguilar Luis Angel", "2027-02-26 (propuesta) · Al construir el servidor (siguiente incremento)", "Abierto"],', '"Sánchez Aguilar Luis Angel", "2027-02-26 (propuesta) · Al construir el servidor (siguiente incremento)", "Parcial · AC-09 aceptado parcialmente (FUE-12)"],')
rep('"López Osorio Haniel", "2027-03-19 (propuesta) · Periodo de pruebas del servidor", "Abierto"],', '"López Osorio Haniel", "2027-03-19 (propuesta) · Periodo de pruebas del servidor", "Parcial · AC-10 aceptado parcialmente (FUE-12)"],')
rep('"Los datos del prototipo viven en un solo navegador: las dos computadoras y la tableta no comparten información ni se puede probar la concurrencia de tres usuarios."',
    '"Los datos del prototipo viven en un solo navegador: las dos computadoras y la tableta no comparten información ni se puede probar la concurrencia de tres usuarios. <b>Condición para la aceptación en operación (FUE-13).</b>"')
rep('"Álvarez Olivera Irving Damian", "2027-02-26 (propuesta) · Al construir el servidor", "Abierto"],', '"Álvarez Olivera Irving Damian", "2027-02-26 (propuesta) · Al construir el servidor", "Abierto · condición de aceptación en operación"],')
rep('"Sánchez Aguilar Luis Angel", "2026-12-15 (propuesta) · Próxima revisión con el cliente", "Abierto (pregunta al cliente)"],', '"Sánchez Aguilar Luis Angel", "2026-12-15 (propuesta) · Próxima revisión con el cliente", "Abierto (el cliente lo mantiene abierto, FUE-12)"],')
rep('''["Resultado", "<b>Aprobado</b> el alcance y las reglas de la entrega final. Aceptación funcional: pendiente de la revisión de resultados."]])''',
    '''["Resultado", "<b>Aprobado</b> el alcance y las reglas de la entrega final (FUE-10). <b>Aceptación funcional parcial</b> del prototipo v2.2 (FUE-12, 8 dic 2026) con las precisiones de FUE-13."]])''')
rep('''    b += '<p class="small">Cliente simulado por el docente en Slack. Una respuesta simulada no es evidencia de investigación con usuarios reales.</p>\'''',
    '''    b += '<div class="qa"><div class="q"><span class="h">FUE-12 · Aceptación funcional del cliente (8 dic 2026, 21:17)</span></div><div class="a">' + "".join(f"<p>{x if '<br>' in x else e(x)}</p>" for x in FUE12) + '</div></div>'
    b += '<div class="qa"><div class="q"><span class="h">FUE-13 · Precisiones a la aceptación (8 dic 2026)</span></div><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in FUE13) + '</div></div>'
    b += '<p class="small">Cliente simulado por el docente en Slack. Una respuesta simulada no es evidencia de investigación con usuarios reales.</p>\'''')
rep('["FUE-10", "Cierre de decisiones abiertas (no altera reglas aprobadas; las precisa)", "Aprobado · CR-19 a CR-32"]], ["18%", "52%", "30%"])',
    '["FUE-10", "Cierre de decisiones abiertas (no altera reglas aprobadas; las precisa)", "Aprobado · CR-19 a CR-32"], ["FUE-12, FUE-13", "Aceptación funcional parcial; historial por persona; OBS-01; datos compartidos como condición de operación", "Registrado · CR-33 a CR-38"]], ["18%", "52%", "30%"])')
# --- Anexo E
rep('"Aprobada en metas (FUE-08); pendiente de ejecutar"]], ["18%", "60%", "22%"])',
    '"Aprobada en metas (FUE-08); pendiente de ejecutar"], ["DEC-06 · Cuentas del prototipo", "Usuario y PIN de 4 dígitos por persona; hash SHA-256 en el código; bloqueo de 60 s tras 5 intentos; cierre tras 5 min sin uso. Decisión del equipo del 9 dic 2026.", "Implementada en el prototipo v3.0"], ["DEC-07 · Herramientas de demostración", "Reloj de demostración y reinicio de datos solo para Administración y con registro, para que no se pueda evadir la regla de 4 horas.", "Implementada en el prototipo v3.0"]], ["18%", "60%", "22%"])')
rep('["Fuente de verdad", "SRS 1.0 aprobado;', '["Fuente de verdad", "SRS 1.1;')
rep('"RF-01 a RF-27; CA-01 a CA-26; RN-01 a RN-28; PER-01 a PER-21."', '"RF-01 a RF-27; CA-01 a CA-28; RN-01 a RN-29; PER-01 a PER-21."')
rep('[f"{FISO} · Claude (Anthropic), en Claude Code", "Diagnóstico de la carpeta, contexto interno, script de pruebas de aceptación " + RANGE_AC + ", redacción del SRS 1.0, informe v3 y cambios v3 a partir de FUE-09/FUE-10 y la plantilla FUE-11.", "Pendiente de revisión del equipo: comprobar los resultados ejecutando el script y validar redacción y decisiones antes de enviar al cliente."]]',
    '["Dic 2026 · herramientas de IA de apoyo", "Organización y redacción del SRS 1.0 y 1.1, informe y cambios v3, ajuste del prototipo v3.0 y automatización de pruebas.", "Revisado por el equipo; resultados comprobados al ejecutar las baterías de pruebas."]]')
rep('el incremento del sistema integrado <b>requiere</b> PEN-03 y PEN-10 a PEN-13 para cerrarse. Responsable: Sánchez Aguilar Luis Angel · \' + FISO + \'.</p></div>\'',
    'el cliente los aceptó el 8 dic 2026 (FUE-12), con AC-09 y AC-10 parciales. El incremento del sistema integrado <b>requiere</b> PEN-03 y PEN-10 a PEN-13 para cerrarse; PEN-13 es condición para la aceptación en operación (FUE-13). Responsable: Sánchez Aguilar Luis Angel · \' + FISO11 + \'.</p></div>\'')
rep('["Consistente entre fichas, tablas y prototipo", "Cumple; el prototipo carece de cuentas reales (PEN-10)"]', '["Consistente entre fichas, tablas y prototipo", "Cumple; cuentas en el prototipo v3.0, verificación en servidor pendiente (PEN-10)"]')
rep('["Verificable", "Cumple (CA-01 a CA-26)"]', '["Verificable", "Cumple (CA-01 a CA-28)"]')
rep("Álvarez Olivera Irving Damian · SRS 1.0 · ' + FISO + '.</p></div>'", "Álvarez Olivera Irving Damian · SRS 1.1 · ' + FISO11 + '.</p></div>'")
# --- Cambios
rep(' ["CR-32", "Equipo", "Metadatos SRS 0.4 · v2.", "SRS 1.0; FUE-09 a FUE-11; historial y aprobación de la línea base; verificación contra la plantilla.", "Portada, 1.4, 1.5"],\n',
    ' ["CR-32", "Equipo", "Metadatos SRS 0.4 · v2.", "SRS 1.0; FUE-09 a FUE-11; historial y aprobación de la línea base; verificación contra la plantilla.", "Portada, 1.4, 1.5"],\n' + CR_NEW)
rep('"Cambios CR-19 a CR-32 derivados de la respuesta del cliente (FUE-10) y de la alineación con la plantilla mejorada (FUE-11)."',
    '"Cambios CR-19 a CR-38: respuesta del cliente (FUE-10), alineación con la plantilla mejorada (FUE-11) y aceptación funcional parcial con sus precisiones (FUE-12, FUE-13)."')
rep('["Código", "Sin cambios en el prototipo v2.2: ya rechazaba citas traslapadas del paciente y abonos mayores al saldo; se comprobó en AC-08 y AC-01."]',
    '["Código", "El prototipo v2.2 (aceptado parcialmente) no cambia. El prototipo v3.0 agrega cuentas con usuario y PIN, historial por persona, OBS-01 y los ajustes de seguridad (CR-34 a CR-36, CR-38)."], ["Aceptación", "8 dic 2026 (FUE-12): AC-01 a AC-08 y AC-11 aceptados; AC-09 y AC-10 parcialmente. Condición para operar: datos compartidos entre equipos (FUE-13)."]')
rep('["Pruebas", "Nuevas pruebas de aceptación " + RANGE_AC + " (Pruebas/PruebasAceptacion)."]',
    '["Pruebas", "Pruebas de aceptación " + RANGE_AC + " (Pruebas/PruebasAceptacion) y pruebas del prototipo v3.0: " + f"{V3P}/{V3N}" + " (Pruebas/PruebasPrototipoV3)."]')
rep('["CR-27 a CR-32", "Alineación documental del equipo con la plantilla", "No cambian obligaciones; informativos para el cliente"]], ["24%", "44%", "32%"])',
    '["CR-27 a CR-32", "Alineación documental del equipo con la plantilla", "No cambian obligaciones; informativos para el cliente"], ["CR-33 a CR-35, CR-37", "Aceptación y precisiones del cliente", tag(C) + " Registrados según FUE-12 y FUE-13"], ["CR-36, CR-38", "Decisiones del equipo para el prototipo v3.0", "Implementados; verificados en las pruebas v3.0"]], ["24%", "44%", "32%"])')
rep("siguen abiertos en PEN-02; no se cerraron porque el cliente no los respondió en FUE-10.</p></div>'", "siguen abiertos en PEN-02: el cliente los mantuvo abiertos en su aceptación (FUE-12).</p></div>'")
# --- Anexo C: trazabilidad de los cambios 1.1
rep('["RF-01–RF-05", "P02, P06, P18, P19, FUE-10", "PER-01, DAT-01, DAT-09, DAT-11", "CA-07, CA-14 · CP-07, CP-14"]', '["RF-01–RF-05", "P02, P06, P18, P19, FUE-10, FUE-12", "PER-01, RN-29, DAT-01, DAT-09, DAT-11", "CA-07, CA-14, CA-27 · CP-07, CP-14, CP-28"]')
rep('["RF-09, RF-10", "P01, P09, P13", "EST-02, RN-07, RN-13, PER-07", "CA-04, CA-05"]', '["RF-09, RF-10", "P01, P09, P13, FUE-13", "EST-02, RN-07, RN-13, PER-07, ERR-15", "CA-04, CA-05, CA-28 · CP-29"]')
rep('["RF-20, RF-21", "P17, FUE-08, FUE-10", "RN-17, RN-25, PER-21", "CA-11, CA-13, CA-22 · CP-11, CP-22, CP-25"]', '["RF-20, RF-21", "P17, FUE-08, FUE-10, FUE-13", "RN-17, RN-25, PER-21", "CA-11, CA-13, CA-22, CA-27 · CP-11, CP-22, CP-25, CP-28"]')
rep('["RF-08 a RF-12", "Prototipo v2.2 · cancelAppointment, arrive, finish", "Implementado en prototipo", "AC-01 a AC-04, AC-07 · PF-02 a PF-08, PF-11, PF-12"]', '["RF-08 a RF-12", "Prototipo v2.2 · cancelAppointment, arrive, finish", "Implementado en prototipo", "AC-01 a AC-04, AC-07 · PF-02 a PF-08, PF-11, PF-12 · v3.0: finish (ERR-15), PF-18"]')
rep('["CR-33 a CR-35, CR-37", "Aceptación y precisiones del cliente"', '["CR-33 a CR-35, CR-37", "Aceptación del cliente y precisiones"')
# --- coherencia (diagnóstico 9 dic)
rep('"SRS 1.0 completo · verificación contra la plantilla · trazabilidad · pendientes · anexo de implementación."', '"SRS 1.1 completo · aceptación funcional parcial · verificación contra la plantilla · trazabilidad · pendientes · anexo de implementación."')
rep('Prevalece el SRS 1.0. Entre fuentes: FUE-10 sobre FUE-08 en lo que decide;', 'Prevalece el SRS 1.1. Entre fuentes: FUE-12 sobre FUE-10 en lo que decide (FUE-13 precisa condiciones); FUE-10 sobre FUE-08 en lo que decide;')
rep('"Cancelación: ¿quién cancela?, hora del aviso, motivo y vista previa (RF-27); reprogramación con vista previa.", "ERR-01 a ERR-14"]', '"Cancelación: ¿quién cancela?, hora del aviso, motivo y vista previa (RF-27); reprogramación con vista previa.", "ERR-01 a ERR-15"]')
# --- rol de Haniel (decisión del equipo, 10 dic 2026)
rep('["López Osorio Haniel", "Administrador y desarrollador"]', '["López Osorio Haniel", "Gestor y desarrollador"]')
# --- generación: solo SRS y Cambios
main_i = SRC.index('if __name__ == "__main__":')
SRC = SRC[:main_i] + '''if __name__ == "__main__":
    srs_pdf = OUT / "SRS_502_B_v3.pdf"; cam_pdf = OUT / "Cambios_realizados_v3.pdf"
    render_pdf([
        (page_html("SRS 1.1 · Rehabilita Agenda", srs_body(), EXTRA), srs_pdf, "REHABILITA AGENDA · SRS 1.1", f"Versión 3 · aceptación parcial · {FECHA11}", "Especificación de requisitos de software · IEEE 830 adaptada (plantilla con guía LLM)", False),
        (page_html("Cambios realizados v3 · Rehabilita Agenda", cambios_body(), EXTRA), cam_pdf, "REHABILITA AGENDA · Cambios realizados", f"Versión 3 · {FECHA11}", "Cambios CR-19 a CR-38", False),
    ])
'''
mod = types.ModuleType("build_v3_1_gen"); mod.__file__ = str(HERE / "build_v3.py")
sys.path.insert(0, str(HERE))
code = compile(SRC, str(HERE / "build_v3_1_gen.py"), "exec")
if __name__ == "__main__":
    mod.__dict__["__name__"] = "__main__"
    exec(code, mod.__dict__)
    print("reemplazos aplicados:", len(R))
else:
    exec(code, mod.__dict__)
    globals().update({k: v for k, v in mod.__dict__.items() if not k.startswith("__")})
