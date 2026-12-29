"""Maquetas de pantalla del práctico (ejercicio 2 del final), en gris y con llamadas numeradas."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, ancho  # noqa: E402

SAL = AQUI.parent
GRIS = "#5b6773"
CLARO = "#c3ccd4"
FONDO = "#f3f5f7"
ACENTO = "#1f4e79"
LLAMADA = "#b3261e"


def marco(d, w, h, url):
    d.rect(0, 0, w, h, "#ffffff", TINTA, 1.3, 8)
    d.crudo(f'<path d="M0 26 V8 A8 8 0 0 1 8 0 H{w - 8} A8 8 0 0 1 {w} 8 V26 Z" fill="{FONDO}" stroke="{TINTA}" stroke-width="1.3"/>')
    for i in range(3):
        d.crudo(f'<circle cx="{16 + i * 14}" cy="13" r="4" fill="{CLARO}"/>')
    d.rect(66, 5, w - 82, 16, "#ffffff", CLARO, 1, 8)
    d.texto(76, 17, url, 11, color=GRIS)


def boton(d, x, y, texto, primario=False, w=None, h=30):
    w = w or ancho(texto, 13, True) + 28
    d.rect(x, y, w, h, ACENTO if primario else "#ffffff", ACENTO, 1.4, 5)
    d.texto(x + w / 2, y + h / 2 + 4.5, texto, 13, "middle", negrita=True, color="#ffffff" if primario else ACENTO)
    return w


def enlace(d, x, y, texto, tam=13, ancla="start"):
    d.texto(x, y, texto, tam, ancla, color=ACENTO, subrayado=True)


def panel(d, x, y, w, h, titulo):
    d.rect(x, y, w, h, "#ffffff", CLARO, 1.2, 6)
    d.texto(x + 14, y + 24, titulo, 15, negrita=True)


def campo(d, x, y, w, etiqueta, valor="", h=30, tipo="texto", nota=None, ejemplo=False):
    """Etiqueta arriba y control abajo. tipo: texto, lista, fecha."""
    d.texto(x, y, etiqueta, 13, negrita=True)
    d.rect(x, y + 7, w, h, "#ffffff", GRIS, 1.1, 4)
    d.texto(x + 9, y + 7 + h / 2 + 4.5, valor, 13, color=GRIS if ejemplo else TINTA)
    if tipo == "lista":
        cx, cy = x + w - 16, y + 7 + h / 2
        d.crudo(f'<path d="M{cx - 5} {cy - 2.5} L{cx} {cy + 3} L{cx + 5} {cy - 2.5}" fill="none" stroke="{TINTA}" stroke-width="1.6"/>')
    if tipo == "fecha":
        cx, cy = x + w - 23, y + 7 + h / 2 - 6
        d.crudo(f'<g fill="none" stroke="{TINTA}" stroke-width="1.2"><rect x="{cx}" y="{cy}" width="13" height="12"/><path d="M{cx} {cy + 4} H{cx + 13} M{cx + 3.5} {cy - 2} V{cy + 2} M{cx + 9.5} {cy - 2} V{cy + 2}"/></g>')
    if nota:
        d.texto(x, y + h + 22, nota, 11.5, color=GRIS)


def opcion(d, x, y, texto, marcada=False, redonda=True, detalle=None):
    if redonda:
        d.crudo(f'<circle cx="{x + 7}" cy="{y}" r="7" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>')
        if marcada:
            d.crudo(f'<circle cx="{x + 7}" cy="{y}" r="3.6" fill="{ACENTO}"/>')
    else:
        d.rect(x, y - 7, 14, 14, ACENTO if marcada else "#ffffff", TINTA, 1.2, 2)
        if marcada:
            d.crudo(f'<path d="M{x + 3} {y} L{x + 6} {y + 3.5} L{x + 11} {y - 3.5}" fill="none" stroke="#ffffff" stroke-width="1.8"/>')
    d.texto(x + 22, y + 4.5, texto, 13, negrita=marcada and redonda)
    if detalle:
        d.texto(x + 22, y + 21, detalle, 11.5, color=GRIS)


def llamada(d, x, y, n):
    """Círculo numerado que remite a la justificación."""
    d.crudo(f'<circle cx="{x}" cy="{y}" r="10" fill="{LLAMADA}" stroke="#ffffff" stroke-width="1.5"/>', (x - 11, y - 11), (x + 11, y + 11))
    d.texto(x, y + 4.5, str(n), 12.5, "middle", negrita=True, color="#ffffff")


def etapas(d, x, y, w, pasos, actual):
    """pasos: [(nombre, detalle)]. actual: índice de la etapa en curso."""
    n = len(pasos)
    xs = [x + w * i / (n - 1) for i in range(n)]
    d.linea([(xs[0], y), (xs[-1], y)], color=CLARO, grosor=3)
    d.linea([(xs[0], y), (xs[actual], y)], color=ACENTO, grosor=3)
    for i, (nombre, det) in enumerate(pasos):
        hecho = i < actual
        d.crudo(f'<circle cx="{xs[i]:.1f}" cy="{y}" r="11" fill="{ACENTO if hecho else "#ffffff"}" stroke="{ACENTO if i <= actual else CLARO}" stroke-width="2.4"/>')
        if hecho:
            d.crudo(f'<path d="M{xs[i] - 5:.1f} {y} L{xs[i] - 1.5:.1f} {y + 4} L{xs[i] + 5:.1f} {y - 4}" fill="none" stroke="#ffffff" stroke-width="2"/>')
        elif i == actual:
            d.crudo(f'<circle cx="{xs[i]:.1f}" cy="{y}" r="4.5" fill="{ACENTO}"/>')
        d.texto(xs[i], y + 28, nombre, 13, "middle", negrita=i == actual)
        d.texto(xs[i], y + 44, det, 11.5, "middle", color=GRIS)


def cabecera(d, w, marca, secciones, activa, usuario):
    d.texto(20, 57, marca, 17, negrita=True)
    x = 20 + ancho(marca, 17, True) + 34
    for s in secciones:
        a = s == activa
        t = ancho(s, 13, a)
        d.texto(x, 56, s, 13, negrita=a)
        if a:
            d.linea([(x, 64), (x + t, 64)], color=ACENTO, grosor=3)
        x += t + 24
    enlace(d, w - 20, 56, usuario, 13, "end")
    enlace(d, w - 34 - ancho(usuario, 13), 56, "Ayuda", 13, "end")
    d.linea([(0, 74), (w, 74)], color=CLARO)


def glam_seguimiento():
    w = 800
    d = Dibujo("Maqueta de la página de seguimiento de Glam Eventos")
    marco(d, w, 668, "glameventos.com.ar/mi-evento")
    cabecera(d, w, "Glam Eventos", ["Mi evento", "Contrato", "Pagos", "Invitaciones"], "Mi evento", "Salir")
    d.texto(20, 108, "Casamiento de Marina y Tomás", 21, negrita=True)
    d.texto(20, 130, "Sábado 13/03/2027 · Quinta Los Aromos · 150 personas", 13, color=GRIS)
    enlace(d, w - 20, 108, "Ver otro evento", 13, "end")
    etapas(d, 70, 172, w - 140, [("Cita", "02/11"), ("Detalles", "02/11"), ("Contrato", "aceptado 20/11"),
                                 ("Preparación", "en curso"), ("Evento", "13/03")], 3)
    # lo próximo
    d.rect(20, 240, w - 40, 62, "#eaf1f8", ACENTO, 1.2, 6)
    d.texto(36, 265, "Falta una decisión tuya", 15, negrita=True)
    d.texto(36, 286, "Elegí el menú del lunch antes del 10/01 para no atrasar la preparación.", 13)
    boton(d, w - 156, 256, "Elegir menú", True, w=120)
    # servicios
    panel(d, 20, 320, 500, 246, "Servicios contratados")
    cols = (34, 164, 316)
    for x, t in zip(cols, ("Servicio", "Estado", "Qué sigue")):
        d.texto(x, 368, t, 12, negrita=True, color=GRIS)
    d.linea([(34, 376), (506, 376)], color=TINTA, grosor=1)
    filas = [("Lunch", "Espera tu respuesta", "Elegir menú, hasta el 10/01"),
             ("Ornamentación", "En preparación", "Propuesta para vos: 20/01"),
             ("DJ", "Confirmado", "Enviar temas (opcional)"),
             ("Sesión de fotos", "Confirmado", "13/03 a las 17:00")]
    for i, (a, b, c) in enumerate(filas):
        y = 400 + i * 42
        enlace(d, cols[0], y, a)
        forma = {"Espera tu respuesta": '<path d="M{x} {b} L{c} {t} L{r} {b} Z" fill="#ffffff" stroke="#8a4b00" stroke-width="1.6"/>',
                 "En preparación": '<circle cx="{c}" cy="{m}" r="5" fill="#ffffff" stroke="#1f4e79" stroke-width="1.8"/>',
                 "Confirmado": '<circle cx="{c}" cy="{m}" r="5.6" fill="#1f4e79"/>'}[b]
        x0 = cols[1]
        d.crudo(forma.format(x=x0, c=x0 + 6, r=x0 + 12, b=y + 1, t=y - 10, m=y - 4.5))
        d.texto(x0 + 18, y, b, 13, negrita=b == "Espera tu respuesta")
        d.texto(cols[2], y, c, 13)
        if i < 3:
            d.linea([(34, y + 16), (506, y + 16)], color=CLARO)
    # pagos
    panel(d, 536, 320, 244, 118, "Pagos")
    d.texto(550, 367, "Pagaste $ 1.920.000 de $ 4.800.000", 12.5)
    d.rect(550, 376, 216, 9, FONDO, CLARO, 1, 4)
    d.rect(550, 376, 216 * .4, 9, ACENTO, ACENTO, 1, 4)
    d.texto(550, 403, "Próxima cuota: 15/01, $ 960.000", 12.5)
    enlace(d, 550, 425, "Ver pagos")
    # invitaciones
    panel(d, 536, 450, 244, 116, "Invitaciones")
    d.texto(550, 497, "Enviaste 150", 12.5)
    d.texto(550, 516, "96 van · 12 no van · 42 sin responder", 12.5)
    enlace(d, 550, 545, "Ver respuestas")
    # ayuda
    d.rect(20, 584, w - 40, 62, FONDO, CLARO, 1.2, 6)
    d.texto(36, 610, "¿Dudas? Carla organiza tu evento", 14, negrita=True)
    d.texto(36, 630, "Responde de lunes a viernes, de 9 a 18. Última actualización de esta página: hoy, 10:15.", 12, color=GRIS)
    boton(d, w - 176, 600, "Escribir a Carla", w=140)
    for n, x, y in ((1, 6, 52), (2, 362, 101), (3, 14, 172), (4, 14, 246), (5, 208, 339), (6, 610, 339), (7, 290, 590)):
        llamada(d, x, y, n)
    d.guardar(SAL / "glam-pantalla.svg")


def grow_contratar():
    w = 800
    d = Dibujo("Maqueta de la página de contratación de GrowStronger, en el paso de datos personales")
    marco(d, w, 676, "growstronger.com.ar/contratar/tus-datos")
    cabecera(d, w, "GrowStronger", [], "", "Salir")
    d.texto(20, 108, "Contratar tratamiento", 21, negrita=True)
    etapas(d, 70, 146, w - 140, [("Tratamiento", "elegido"), ("Tus datos", "2 minutos"), ("Salud", ""), ("Pago", ""),
                                 ("Confirmar", "")], 1)
    panel(d, 20, 212, 500, 376, "Tus datos")
    campo(d, 34, 262, 225, "Nombre y apellido", "Lucía Benítez")
    campo(d, 281, 262, 225, "DNI", "38 456 712", nota="Solo números")
    campo(d, 34, 338, 225, "Celular", "362 455-0199", nota="Con código de área, sin 0 ni 15")
    campo(d, 281, 338, 225, "Correo electrónico", "lucia.benitez")
    d.rect(281, 345, 225, 30, "none", LLAMADA, 2, 4)
    d.texto(281, 391, "Falta el @. Ejemplo: nombre@correo.com", 11.5, color=LLAMADA)
    d.linea([(34, 416), (506, 416)], color=CLARO)
    d.texto(34, 442, "Tu obra social", 15, negrita=True)
    enlace(d, 506, 442, "¿Por qué la pedimos?", 12, "end")
    campo(d, 34, 470, 225, "Obra social", "INSSSEP", tipo="lista")
    campo(d, 281, 470, 225, "N.º de afiliado", "", nota="Está en el frente de tu credencial")
    d.texto(34, 560, "Guardamos lo que vas cargando: podés seguir más tarde.", 12, color=GRIS)
    # resumen
    panel(d, 536, 212, 244, 376, "Tu pedido")
    d.texto(550, 262, "Estimular el crecimiento", 14, negrita=True)
    d.texto(550, 282, "Espuma y 1 pastilla por día", 12.5, color=GRIS)
    enlace(d, 550, 304, "Cambiar tratamiento")
    d.linea([(550, 320), (766, 320)], color=CLARO)
    d.texto(550, 344, "Por mes", 13)
    d.texto(766, 344, "$ 38.000", 13, "end", negrita=True)
    d.texto(550, 367, "Por trimestre", 13)
    d.texto(766, 367, "$ 102.600", 13, "end", negrita=True)
    d.texto(550, 392, "Elegís cuál cuando te aprueben", 12, color=GRIS)
    d.texto(550, 408, "el tratamiento.", 12, color=GRIS)
    d.rect(550, 424, 216, 92, "#eaf1f8", ACENTO, 1.2, 6)
    d.texto(562, 446, "Hoy no pagás nada", 14, negrita=True)
    for i, l in enumerate(("Te cobramos recién cuando un", "profesional apruebe el tratamiento", "y vos lo confirmes.")):
        d.texto(562, 465 + i * 16, l, 12)
    d.texto(550, 540, "Podés darte de baja cuando", 12, color=GRIS)
    d.texto(550, 556, "quieras, desde tu cuenta.", 12, color=GRIS)
    boton(d, 20, 610, "Volver", w=90, h=36)
    boton(d, 330, 610, "Continuar con salud", True, w=190, h=36)
    for n, x, y in ((1, 178, 46), (2, 14, 146), (3, 126, 231), (4, 512, 360), (5, 14, 492), (6, 636, 231), (7, 526, 612)):
        llamada(d, x, y, n)
    d.guardar(SAL / "grow-pantalla.svg")


def cuota(d, x, y, ancho_fila, mes, estado, detalle, marcada=None):
    """Una fila de la lista de cuotas: casilla (si se puede pagar), mes, estado con forma propia e importe."""
    if marcada is not None:
        opcion(d, x, y, mes, marcada, redonda=False)
    else:
        d.crudo(f'<path d="M{x + 2} {y} L{x + 6} {y + 4} L{x + 13} {y - 5}" fill="none" stroke="{ACENTO}" stroke-width="2.2"/>')
        d.texto(x + 22, y + 4.5, mes, 13)
    d.texto(x + 98, y + 4.5, estado, 13, negrita=estado == "Vencida", color=LLAMADA if estado == "Vencida" else TINTA)
    d.texto(x + ancho_fila, y + 4.5, detalle, 13, "end", color=GRIS if marcada is None else TINTA)


def leonas_pago():
    w, h = 640, 480
    d = Dibujo("Maqueta de la página para registrar el pago de cuotas de Las Leonas del Sur, en versión web y en versión móvil")
    marco(d, w, h, "leonasdelsur.com.ar/pagos/nuevo")
    cabecera(d, w, "Las Leonas del Sur", ["Pagos", "Deudoras"], "Pagos", "Salir")
    d.texto(20, 106, "Registrar pago", 21, negrita=True)
    campo(d, 20, 134, 360, "Jugadora", "Sofía Acuña")
    enlace(d, 370, 160, "Cambiar", 12, "end")
    d.texto(20, 190, "Sub-12 · DNI 52 318 904 · Tutora: Laura Ríos", 12, color=GRIS)
    panel(d, 20, 206, 360, 200, "Cuotas de 2026")
    filas = [("Abril", "Pagada", "08/04", None), ("Mayo", "Vencida", "$ 18.000", True), ("Junio", "Pendiente", "$ 18.000", True),
             ("Julio", "Pendiente", "$ 18.000", False)]
    for i, (m, e, t, c) in enumerate(filas):
        cuota(d, 34, 254 + i * 34, 332, m, e, t, c)
        if i < 3:
            d.linea([(34, 271 + i * 34), (366, 271 + i * 34)], color=CLARO, grosor=1)
    enlace(d, 34, 394, "Ver años anteriores", 12)
    panel(d, 396, 206, 224, 256, "Este pago")
    d.texto(410, 254, "Mayo y junio", 13)
    d.texto(606, 254, "$ 36.000", 16, "end", negrita=True)
    campo(d, 410, 286, 196, "Fecha de pago", "24/06/2026", tipo="fecha")
    campo(d, 410, 350, 196, "Medio de pago", "Transferencia", tipo="lista")
    boton(d, 410, 410, "Registrar $ 36.000", True, w=196, h=36)
    d.texto(20, 430, "El comprobante se envía al correo de la tutora.", 12, color=GRIS)
    # móvil
    x0, mw = 690, 250
    d.rect(x0, 0, mw, h, "#ffffff", TINTA, 1.5, 22)
    d.texto(x0 + 18, 38, "Las Leonas", 15, negrita=True)
    d.crudo(f'<path d="M{x0 + mw - 40} 28 h20 M{x0 + mw - 40} 34 h20 M{x0 + mw - 40} 40 h20" stroke="{TINTA}" stroke-width="2"/>')
    d.linea([(x0, 52), (x0 + mw, 52)], color=CLARO)
    d.texto(x0 + 18, 80, "Registrar pago", 18, negrita=True)
    campo(d, x0 + 18, 104, mw - 36, "Jugadora", "Sofía Acuña", h=34)
    enlace(d, x0 + mw - 28, 132, "Cambiar", 12, "end")
    d.texto(x0 + 18, 164, "Sub-12 · Tutora: Laura Ríos", 12, color=GRIS)
    for i, (m, e, t, c) in enumerate(filas[1:]):
        cuota(d, x0 + 18, 192 + i * 36, mw - 36, m, e, t, c)
        d.linea([(x0 + 18, 210 + i * 36), (x0 + mw - 18, 210 + i * 36)], color=CLARO, grosor=1)
    enlace(d, x0 + 18, 300, "Ver las pagadas", 12)
    campo(d, x0 + 18, 326, 100, "Fecha", "24/06", h=34)
    campo(d, x0 + 128, 326, 104, "Medio", "Transf.", h=34, tipo="lista")
    d.rect(x0 + 1.5, 396, mw - 3, 1, CLARO, CLARO, 0)
    d.texto(x0 + 18, 416, "Mayo y junio", 12, color=GRIS)
    boton(d, x0 + 18, 424, "Registrar $ 36.000", True, w=mw - 36, h=40)
    for n, x, y in ((1, 14, 146), (2, 14, 254), (3, 104, 270), (4, 390, 250), (5, 404, 428), (6, x0, 192), (7, x0, 444)):
        llamada(d, x, y, n)
    d.guardar(SAL / "leonas-pantalla.svg")


def viajes_publicar():
    w, h = 660, 640
    d = Dibujo("Maqueta de la página para publicar un viaje, en versión web y en versión móvil")
    marco(d, w, h, "viajesjuntos.com.ar/viajes/nuevo")
    cabecera(d, w, "Viajes Juntos", ["Publicar", "Mis viajes", "Mensajes"], "Publicar", "Salir")
    d.texto(20, 106, "Publicar un viaje", 21, negrita=True)
    panel(d, 20, 122, 390, 158, "¿De dónde a dónde?")
    campo(d, 34, 170, 175, "Salgo de", "Resistencia, Chaco", tipo="lista")
    campo(d, 221, 170, 175, "Voy a", "Sáenz Peña, Chaco", tipo="lista")
    campo(d, 34, 230, 110, "Fecha", "14/03/2027", tipo="fecha")
    campo(d, 156, 230, 80, "Hora", "07:30")
    d.texto(252, 257, "Son 170 km", 13, color=GRIS)
    panel(d, 20, 292, 390, 116, "Tu vehículo")
    campo(d, 34, 340, 190, "Vehículo", "Fiat Cronos, AB 123 CD", tipo="lista")
    d.texto(242, 340, "Vacantes", 13, negrita=True)
    for i in range(4):
        d.rect(242 + i * 38, 347, 32, 30, ACENTO if i == 2 else "#ffffff", ACENTO, 1.4, 5)
        d.texto(258 + i * 38, 367, str(i + 1), 13, "middle", negrita=True, color="#ffffff" if i == 2 else ACENTO)
    d.texto(242, 396, "Tu auto lleva hasta 4", 11.5, color=GRIS)
    panel(d, 20, 420, 390, 206, "Condiciones")
    d.texto(34, 466, "¿Quién lo puede ver?", 13, negrita=True)
    for i, t in enumerate(("Todos", "Mis contactos", "Y los contactos de ellos")):
        opcion(d, (34, 110, 236)[i], 484, t, i == 0)
    d.texto(34, 516, "Acepto", 13, negrita=True)
    opcion(d, 34, 534, "Mascotas", False, redonda=False)
    opcion(d, 136, 534, "Menores de 10, con un adulto", True, redonda=False)
    d.texto(34, 566, "Contales cómo va a ser el viaje", 13, negrita=True)
    d.rect(34, 573, 362, 42, "#ffffff", GRIS, 1.1, 4)
    d.texto(43, 591, "Salgo puntual de la terminal. Paro una vez en Quitilipi.", 12)
    panel(d, 424, 122, 216, 286, "Así lo van a ver")
    for i, (t, n, c) in enumerate((("Resistencia a Sáenz Peña", True, TINTA), ("Domingo 14/03, 7:30", False, TINTA), ("3 lugares", False, TINTA),
                                   ("Sin mascotas", False, GRIS), ("Menores con un adulto", False, GRIS))):
        d.texto(438, 174 + i * 22, t, 13, negrita=n, color=c)
    d.linea([(438, 278), (626, 278)], color=CLARO)
    for i, l in enumerate(("Se comparten solo el", "combustible y los peajes.", "La plata se arregla entre", "ustedes: acá no se paga.")):
        d.texto(438, 300 + i * 17, l, 12, negrita=i == 0 or i == 1)
    enlace(d, 438, 388, "Por qué es así", 12)
    boton(d, 424, 424, "Publicar viaje", True, w=216, h=38)
    d.texto(532, 484, "Lo podés cambiar hasta que", 12, "middle", color=GRIS)
    d.texto(532, 500, "alguien confirme.", 12, "middle", color=GRIS)
    # móvil
    x0, mw = 710, 250
    d.rect(x0, 0, mw, h, "#ffffff", TINTA, 1.5, 22)
    d.texto(x0 + 18, 38, "Viajes Juntos", 15, negrita=True)
    d.crudo(f'<path d="M{x0 + mw - 40} 28 h20 M{x0 + mw - 40} 34 h20 M{x0 + mw - 40} 40 h20" stroke="{TINTA}" stroke-width="2"/>')
    d.linea([(x0, 52), (x0 + mw, 52)], color=CLARO)
    d.texto(x0 + 18, 80, "Publicar un viaje", 18, negrita=True)
    campo(d, x0 + 18, 106, mw - 36, "Salgo de", "Resistencia, Chaco", h=34, tipo="lista")
    campo(d, x0 + 18, 168, mw - 36, "Voy a", "Sáenz Peña, Chaco", h=34, tipo="lista", nota="Son 170 km")
    campo(d, x0 + 18, 252, 118, "Fecha", "14/03/2027", h=34, tipo="fecha")
    campo(d, x0 + 148, 252, 84, "Hora", "07:30", h=34)
    campo(d, x0 + 18, 316, mw - 36, "Vehículo", "Fiat Cronos, AB 123 CD", h=34, tipo="lista")
    d.texto(x0 + 18, 380, "Vacantes", 13, negrita=True)
    for i in range(4):
        d.rect(x0 + 18 + i * 54, 387, 48, 36, ACENTO if i == 2 else "#ffffff", ACENTO, 1.4, 5)
        d.texto(x0 + 42 + i * 54, 410, str(i + 1), 13, "middle", negrita=True, color="#ffffff" if i == 2 else ACENTO)
    d.linea([(x0 + 18, 446), (x0 + mw - 18, 446)], color=CLARO)
    d.texto(x0 + 18, 472, "Condiciones", 14, negrita=True)
    enlace(d, x0 + mw - 18, 472, "Cambiar", 13, "end")
    d.texto(x0 + 18, 494, "Lo ven todos. Sin mascotas.", 12, color=GRIS)
    d.texto(x0 + 18, 511, "Menores con un adulto.", 12, color=GRIS)
    d.rect(x0 + 1.5, 552, mw - 3, 1, CLARO, CLARO, 0)
    d.texto(x0 + mw / 2, 574, "Solo combustible y peajes", 12, "middle", color=GRIS)
    boton(d, x0 + 18, 584, "Publicar viaje", True, w=mw - 36, h=40)
    for n, x, y in ((1, 14, 142), (2, 338, 252), (3, 404, 362), (4, 14, 484), (5, 634, 142), (6, 418, 300), (7, 418, 443), (8, x0, 604)):
        llamada(d, x, y, n)
    d.guardar(SAL / "via-pantalla.svg")


if __name__ == "__main__":
    viajes_publicar()
    glam_seguimiento()
    grow_contratar()
    leonas_pago()
