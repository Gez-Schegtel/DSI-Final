"""Ejercicio de arquitectura de la cátedra: reservas y pedidos anticipados de un restaurante. Tres vistas."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE  # noqa: E402
from arquitectura import caja, bd  # noqa: E402
from uml_fisica import nodo, artefacto  # noqa: E402

SAL = AQUI.parent


def paquete(d, x, y, w, h, nombre):
    """Paquete sin contenido a la vista: el nombre va adentro."""
    d.rect(x, y - 11, 34, 11)
    c = d.rect(x, y, w, h)
    d.texto(c.cx, c.cy + 4.5, nombre, 13, "middle", negrita=True)
    return c


def componentes_conectores():
    d = Dibujo("Restaurante, vista de componentes y conectores: las aplicaciones entran por un API Gateway a los servicios de clientes, menú, "
               "reservas y pedidos, cada uno con su base; reservas y pedidos publican eventos que recibe notificaciones")
    web = caja(d, 210, 0, 130, 36, "app web")
    mov = caja(d, 400, 0, 130, 36, "app móvil")
    gw = caja(d, 200, 84, 340, 36, "API Gateway", relleno=SUAVE, negrita=True)
    d.relacion([(web.cx, 36), (web.cx, gw.y)], fin="llena")
    d.relacion([(mov.cx, 36), (mov.cx, gw.y)], fin="llena")
    d.texto(web.cx + 8, 66, "HTTPS", 12)
    xs = {"clientes": 0, "menú": 190, "pedidos": 390, "reservas": 580}
    cajas = {}
    for i, (n, x) in enumerate(xs.items()):
        c = caja(d, x, 176, 140, 44, n, negrita=True)
        cajas[n] = c
        sx = gw.x + 40 + i * 87
        d.relacion([(sx, gw.y + gw.h), (sx, 140 if i in (0, 3) else 148), (c.cx, 140 if i in (0, 3) else 148), (c.cx, c.y)], fin="llena")
        bd(d, x + 44, 252, "BD", w=62)
        d.linea([(x + 44, c.y + c.h), (x + 44, 252)])
    pe, me, re = cajas["pedidos"], cajas["menú"], cajas["reservas"]
    d.relacion([(pe.x, pe.cy), (me.x + me.w, me.cy)], fin="llena")
    d.texto((pe.x + me.x + me.w) / 2, pe.cy - 8, "precios", 12, "middle", halo=True)
    bus = caja(d, 190, 352, 530, 32, "bus de eventos", relleno=SUAVE, negrita=True)
    for c, t in ((pe, "PedidoConfirmado"), (re, "ReservaConfirmada")):
        x = c.x + 112
        d.relacion([(x, c.y + c.h), (x, bus.y)], fin="abierta", guion=True)
        d.texto(x + 7, 336, t, 12, halo=True) if c is re else d.texto(x + 7, 318, t, 12, halo=True)
    no = caja(d, 390, 430, 150, 44, "notificaciones", negrita=True)
    d.relacion([(no.cx, bus.y + bus.h), (no.cx, no.y)], fin="abierta", guion=True)
    ex = caja(d, 620, 430, 150, 44, "correo y avisos", "(externo)", tam=12, guion=True)
    d.relacion([(no.x + no.w, no.cy), (ex.x, ex.cy)], fin="llena")
    # leyenda
    d.relacion([(0, 440), (46, 440)], fin="llena")
    d.texto(56, 444, "pedido y respuesta (REST)", 12)
    d.relacion([(0, 464), (46, 464)], fin="abierta", guion=True)
    d.texto(56, 468, "evento (publicar y suscribirse)", 12)
    d.guardar(SAL / "rest-cyc.svg")


def modulos():
    d = Dibujo("Restaurante, vista de módulos: a la izquierda, los módulos del sistema y sus dependencias de uso; a la derecha, las capas del módulo reservas")
    d.texto(200, -14, "Módulos del sistema", 14, "middle", negrita=True)
    app = paquete(d, 60, 10, 110, 40, "app-web")
    apm = paquete(d, 230, 10, 110, 40, "app-movil")
    gw = paquete(d, 145, 104, 110, 40, "gateway")
    fila = [paquete(d, x, 204, 92, 40, n) for x, n in ((0, "clientes"), (103, "menu"), (206, "pedidos"), (309, "reservas"))]
    no = paquete(d, 0, 304, 120, 40, "notificaciones")
    co = paquete(d, 246, 304, 130, 40, "eventos")
    for a in (app, apm):
        d.relacion([(a.cx, a.y + a.h), (a.cx, 72), (gw.cx, 72), (gw.cx, gw.y)], fin="abierta", guion=True)
    for f in fila:
        d.relacion([(gw.cx, gw.y + gw.h), (gw.cx, 168), (f.cx, 168), (f.cx, f.y)], fin="abierta", guion=True)
    for f in fila[2:]:
        d.relacion([(f.cx, f.y + f.h), (f.cx, 272), (co.cx, 272), (co.cx, co.y)], fin="abierta", guion=True)
    d.relacion([(no.x + no.w, no.cy), (co.x, co.cy)], fin="abierta", guion=True)
    d.texto(gw.cx + 8, 92, "«usa»", 12)
    ox = 470
    d.texto(ox + 130, -14, "Adentro de «reservas»: capas", 14, "middle", negrita=True)
    capas = [("api", "recibe los pedidos REST"), ("aplicación", "ver disponibilidad, reservar"),
             ("dominio", "Mesa, Reserva, Turno"), ("infraestructura", "base de datos, bus de eventos")]
    cs = []
    for i, (n, t) in enumerate(capas):
        y = 6 + i * 92
        c = d.rect(ox, y, 260, 56, SUAVE if n == "dominio" else "#ffffff")
        d.texto(c.cx, y + 23, n, 14, "middle", negrita=True)
        d.texto(c.cx, y + 42, t, 12, "middle")
        cs.append(c)
    for a, b in ((0, 1), (1, 2)):
        d.relacion([(cs[a].cx, cs[a].y + cs[a].h), (cs[b].cx, cs[b].y)], fin="abierta", guion=True)
    d.relacion([(cs[3].cx, cs[3].y), (cs[2].cx, cs[2].y + cs[2].h)], fin="abierta", guion=True)
    d.texto(cs[2].cx + 10, cs[2].y + cs[2].h + 23, "implementa sus interfaces", 12)
    d.guardar(SAL / "rest-modulos.svg")


def asignacion():
    d = Dibujo("Restaurante, vista de asignación: el dispositivo del cliente se conecta por HTTPS al nodo de entrada; los servicios corren en contenedores "
               "replicados dentro de un clúster, con un servidor de bases de datos y otro para el bus de eventos")
    n1 = nodo(d, 0, 80, 150, 100, "PC o celular", "device")
    artefacto(d, 15, 126, "app", 120)
    n2 = nodo(d, 230, 80, 140, 100, "entrada")
    artefacto(d, 245, 116, "gateway", 110)
    n3 = nodo(d, 460, 14, 330, 236, "clúster de contenedores")
    for i, t in enumerate(("reservas  ×3", "pedidos  ×3", "menú  ×2", "clientes  ×2", "notificaciones  ×1")):
        x = 476 + (i % 2) * 152
        y = 44 + (i // 2) * 66
        artefacto(d, x, y, t, 146 if i < 4 else 146)
    n4 = nodo(d, 460, 326, 150, 92, "servidor de BD")
    artefacto(d, 475, 360, "4 esquemas", 120)
    n5 = nodo(d, 640, 326, 150, 92, "servidor de bus")
    artefacto(d, 655, 360, "colas", 120)
    d.linea([(n1.x + n1.w + 14, 130), (n2.x, 130)])
    d.texto(197, 122, "HTTPS", 12, "middle")
    d.linea([(n2.x + n2.w + 14, 130), (n3.x, 130)])
    d.texto(422, 122, "HTTP", 12, "middle")
    d.linea([(535, n3.y + n3.h), (535, n4.y - 14)])
    d.texto(543, 292, "SQL", 12)
    d.linea([(715, n3.y + n3.h), (715, n5.y - 14)])
    d.texto(723, 292, "eventos", 12)
    d.guardar(SAL / "rest-asignacion.svg")


if __name__ == "__main__":
    componentes_conectores()
    modulos()
    asignacion()
