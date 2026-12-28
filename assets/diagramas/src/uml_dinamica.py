"""Vista de actividades y diagrama de comunicación, con posiciones a mano."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE, Caja, ancho  # noqa: E402

SAL = AQUI.parent


def accion(d, cx, y, texto, w=None):
    w = w or ancho(texto, 13) + 30
    c = d.rect(cx - w / 2, y, w, 32, radio=16)
    d.texto(cx, y + 21, texto, 13, "middle")
    return c


def objeto(d, cx, y, texto):
    w = ancho(texto, 13) + 24
    c = d.rect(cx - w / 2, y, w, 28)
    d.texto(cx, y + 19, texto, 13, "middle")
    return c


def rombo(d, cx, cy):
    d.crudo(f'<path d="M{cx} {cy - 15} L{cx + 22} {cy} L{cx} {cy + 15} L{cx - 22} {cy} Z" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>',
            (cx - 22, cy - 15), (cx + 22, cy + 15))
    return Caja(cx - 22, cy - 15, 44, 30)


def barra(d, x, y, w):
    d.crudo(f'<rect x="{x}" y="{y}" width="{w}" height="6" fill="{TINTA}"/>', (x, y), (x + w, y + 6))
    return Caja(x, y, w, 6)


def actividades():
    d = Dibujo("Diagrama de actividades de un pedido con tres calles (cliente, ventas y depósito): decisión por stock, "
               "bifurcación para pagar y preparar en paralelo, unión y entrega")
    calles = [("Cliente", 0, 200), ("Ventas", 200, 240), ("Depósito", 440, 200)]
    alto = 560
    for n, x, w in calles:
        d.rect(x, 0, w, alto, "#ffffff")
        d.rect(x, 0, w, 28, SUAVE)
        d.texto(x + w / 2, 19, n, 13, "middle", negrita=True)
    c, v, p = 100, 320, 540
    d.crudo(f'<circle cx="{c}" cy="52" r="8" fill="{TINTA}"/>', (c - 8, 44), (c + 8, 60))
    a1 = accion(d, c, 82, "Hacer el pedido")
    a2 = accion(d, v, 82, "Registrar el pedido")
    d.relacion([(c, 60), a1.arriba()], fin="abierta")
    d.relacion([a1.der(), a2.izq()], fin="abierta")
    r = rombo(d, v, 152)
    d.relacion([a2.abajo(), r.arriba()], fin="abierta")
    # no hay stock
    av = accion(d, v + 50, 196, "Avisar al cliente")
    d.relacion([(r.x + 44, 152), (v + 50, 152), av.arriba()], fin="abierta")
    d.texto(v + 56, 146, "[no]", 12)
    fx, fy = v + 50, 262
    d.crudo(f'<circle cx="{fx}" cy="{fy}" r="10" fill="#ffffff" stroke="{TINTA}" stroke-width="1.4"/><circle cx="{fx}" cy="{fy}" r="5.5" fill="{TINTA}"/>',
            (fx - 10, fy - 10), (fx + 10, fy + 10))
    d.relacion([av.abajo(), (fx, fy - 10)], fin="abierta")
    # hay stock: fork
    fk = barra(d, 60, 300, 540)
    d.relacion([(r.x, 152), (222, 152), (222, 300)], fin="abierta")
    d.texto(270, 146, "[sí]", 12, "middle")
    pg = accion(d, c, 330, "Pagar")
    pr = accion(d, p, 330, "Preparar el pedido")
    d.relacion([(c, 306), pg.arriba()], fin="abierta")
    d.relacion([(p, 306), pr.arriba()], fin="abierta")
    ob = objeto(d, v, 332, "Pedido [pagado]")
    d.relacion([pg.der(), ob.izq()], fin="abierta")
    jn = barra(d, 60, 396, 540)
    d.relacion([ob.abajo(), (v, 396)], fin="abierta")
    d.relacion([pr.abajo(), (p, 396)], fin="abierta")
    en = accion(d, p, 428, "Entregar")
    d.relacion([(p, 402), en.arriba()], fin="abierta")
    rc = accion(d, c, 428, "Recibir el pedido")
    d.relacion([en.izq(), rc.der()], fin="abierta")
    fy = 510
    d.crudo(f'<circle cx="{c}" cy="{fy}" r="10" fill="#ffffff" stroke="{TINTA}" stroke-width="1.4"/><circle cx="{c}" cy="{fy}" r="5.5" fill="{TINTA}"/>',
            (c - 10, fy - 10), (c + 10, fy + 10))
    d.relacion([rc.abajo(), (c, fy - 10)], fin="abierta")
    gris = "#52606d"
    d.texto(652, 308, "bifurcación (fork)", 12, color=gris, cursiva=True)
    d.texto(652, 404, "unión (join): espera a todos", 12, color=gris, cursiva=True)
    d.texto(652, 156, "decisión", 12, color=gris, cursiva=True)
    d.linea([(648, 152), (v + 100, 152)], guion=True, color="#b8c2cc")
    d.guardar(SAL / "actividades.svg")


def comunicacion():
    d = Dibujo("Diagrama de comunicación: cliente, PantallaVenta, GestorVenta, Venta y ServicioCorreo, con mensajes numerados")

    def obj(x, y, t, w=None):
        w = w or ancho(t, 13) + 26
        c = d.rect(x, y, w, 32)
        d.texto(x + w / 2, y + 21, t, 13, "middle")
        return c

    def mensaje(x, y, texto, sentido="der", ancla="start", fin="llena"):
        d.texto(x, y, texto, 12, ancla, halo=True)
        w = ancho(texto, 12)
        x0 = x if ancla == "start" else x - w / 2
        yy = y + 9
        if sentido == "der":
            d.relacion([(x0, yy), (x0 + 34, yy)], fin=fin)
        elif sentido == "izq":
            d.relacion([(x0 + w, yy), (x0 + w - 34, yy)], fin="llena")
        elif sentido == "abajo":
            d.relacion([(x0 - 9, y - 10), (x0 - 9, y + 14)], fin="llena")

    act = d.actor(16, 0, "cliente")
    ui = obj(190, 14, ":PantallaVenta")
    g = obj(480, 14, ":GestorVenta")
    m = obj(860, 14, ":ServicioCorreo")
    v = obj(474, 182, "v: Venta {new}")
    lv = obj(190, 96, "LV(*): Venta")
    d.relacion([(34, 30), ui.izq()])
    d.relacion([ui.der(), g.izq()])
    d.relacion([g.der(), m.izq()])
    d.relacion([g.abajo(), (g.cx, v.y)])
    d.relacion([(g.x + 16, g.y + g.h), (g.x + 16, lv.cy), lv.der()])
    mensaje(48, 12, "1: confirmar compra")
    mensaje(ui.x + ui.w + 12, 12, "1.1: registrarVenta(items)")
    mensaje(g.x + g.w + 10, 12, "1.1.5 [total > 0]: enviarComprobante(v)", fin="abierta")
    mensaje(g.cx + 24, 74, "1.1.1: create()", "abajo")
    mensaje(g.cx + 24, 104, "1.1.2 *[por cada item]: agregarLinea(prod, cant)", "abajo")
    mensaje(g.cx + 24, 134, "1.1.3: total := calcularTotal()", "abajo")
    mensaje(g.cx + 24, 164, "1.1.4 [total = 0]: anular()", "abajo")
    mensaje(lv.x + lv.w + 16, lv.cy - 18, "1.1.4 [total > 0]: add(v)", "izq")
    d.guardar(SAL / "comunicacion-notacion.svg")


def rayo(d, x1, y1, x2, y2):
    """Flecha en zigzag, para excepciones e interrupciones."""
    xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
    d.linea([(x1, y1), (xm + 7, ym - 7), (xm - 7, ym + 7)], grosor=1.5)
    d.relacion([(xm - 7, ym + 7), (x2, y2)], fin="abierta")


def coleccion(d, x, y):
    """Nodo de expansión: una cajita dividida en compartimentos."""
    d.rect(x, y, 12, 40)
    for k in (1, 2, 3):
        d.linea([(x, y + 10 * k), (x + 12, y + 10 * k)], grosor=1)


def regiones():
    d = Dibujo("Tres construcciones: un manejador de excepción unido por una flecha en rayo, una región interrumpible punteada de la que se sale por un evento "
               "y una región de expansión que repite dos acciones para cada elemento de una colección")
    # manejador de excepción
    d.texto(0, -14, "Manejador de excepción", 13, negrita=True)
    a = accion(d, 75, 6, "Cobrar con tarjeta", 150)
    b = accion(d, 75, 96, "Pedir otra tarjeta", 150)
    s = accion(d, 265, 6, "Emitir la entrada", 140)
    d.relacion([a.der(), s.izq()], fin="abierta")
    rayo(d, 75, 38, 75, 96)
    d.texto(92, 71, "TarjetaRechazada", 12)
    d.relacion([b.der(), (265, b.cy), s.abajo()], fin="abierta")
    # región interrumpible
    x0 = 400
    d.texto(x0, -14, "Región interrumpible", 13, negrita=True)
    d.rect(x0, 0, 330, 52, "none", radio=14, guion=True)
    p = accion(d, x0 + 78, 10, "Elegir butaca", 120)
    q = accion(d, x0 + 246, 10, "Cargar datos", 120)
    d.relacion([p.der(), q.izq()], fin="abierta")
    r = accion(d, x0 + 246, 96, "Liberar la butaca", 150)
    rayo(d, x0 + 246, 46, x0 + 246, 96)
    d.texto(x0 + 266, 78, "pasaron 10 min", 12)
    # región de expansión
    y0 = 178
    d.texto(0, y0 - 14, "Región de expansión", 13, negrita=True)
    d.rect(130, y0, 390, 78, "none", radio=14, guion=True)
    d.texto(144, y0 + 18, "«iterative»", 12, cursiva=True)
    coleccion(d, 124, y0 + 26)
    coleccion(d, 514, y0 + 26)
    e = accion(d, 230, y0 + 30, "Buscar precio", 122)
    f = accion(d, 412, y0 + 30, "Aplicar descuento", 146)
    d.relacion([(136, y0 + 46), e.izq()], fin="abierta")
    d.relacion([e.der(), f.izq()], fin="abierta")
    d.relacion([f.der(), (514, y0 + 46)], fin="abierta")
    d.relacion([(70, y0 + 46), (124, y0 + 46)], fin="abierta")
    d.relacion([(526, y0 + 46), (580, y0 + 46)], fin="abierta")
    d.texto(64, y0 + 42, "lista de", 12, "end")
    d.texto(64, y0 + 57, "productos", 12, "end")
    d.texto(586, y0 + 42, "lista de", 12)
    d.texto(586, y0 + 57, "precios", 12)
    d.guardar(SAL / "actividades-regiones.svg")


if __name__ == "__main__":
    actividades()
    comunicacion()
    regiones()
