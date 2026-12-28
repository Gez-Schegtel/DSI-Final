"""Estructuras, vistas y estilos arquitectónicos (unidad 4)."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE, Caja, ancho  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def caja(d, x, y, w, h, *lineas, relleno="#ffffff", radio=4, tam=13, negrita=False, guion=False):
    c = d.rect(x, y, w, h, relleno, radio=radio, guion=guion)
    alto = tam + 3
    y0 = y + h / 2 - alto * (len(lineas) - 1) / 2 + tam * 0.36
    for i, t in enumerate(lineas):
        d.texto(x + w / 2, y0 + i * alto, t, tam, "middle", negrita=negrita)
    return c


def bd(d, cx, y, nombre, w=92, h=46):
    """Cilindro de base de datos."""
    x, r = cx - w / 2, 8
    d.crudo(f'<path d="M{x} {y + r} v{h - 2 * r} a{w / 2} {r} 0 0 0 {w} 0 v-{h - 2 * r}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>'
            f'<ellipse cx="{cx}" cy="{y + r}" rx="{w / 2}" ry="{r}" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1.3"/>',
            (x, y), (x + w, y + h))
    d.texto(cx, y + h / 2 + 10, nombre, 12, "middle")
    return Caja(x, y, w, h)


def rotulo(d, x, y, t, ancla="start", tam=12):
    d.texto(x, y, t, tam, ancla, cursiva=True, color=GRIS)


def tres_estructuras():
    d = Dibujo("El mismo sistema cliente-servidor en las tres estructuras de Bass: módulos (código), componentes y "
               "conectores (ejecución) y asignación (equipos físicos)")
    # Módulos
    d.texto(85, 0, "Módulos", 14, "middle", negrita=True)
    rotulo(d, 85, 18, "qué código hay que construir", "middle")
    a = caja(d, 15, 50, 140, 40, "ui.cliente")
    b = caja(d, 15, 130, 140, 40, "servicio.cuentas")
    c = caja(d, 15, 210, 140, 40, "datos.cuentas")
    d.relacion([a.abajo(), b.arriba()], fin="abierta", guion=True)
    d.relacion([b.abajo(), c.arriba()], fin="abierta", guion=True)
    d.texto(92, 115, "«usa»", 12)
    d.texto(92, 195, "«usa»", 12)
    # C&C
    ox = 215
    d.texto(ox + 110, 0, "Componentes y conectores", 14, "middle", negrita=True)
    rotulo(d, ox + 110, 18, "qué hay en ejecución", "middle")
    cs = [caja(d, ox + i * 76, 50, 68, 36, f"cliente {i + 1}", tam=12) for i in range(3)]
    s = caja(d, ox + 60, 135, 100, 36, "servidor")
    for k, q in enumerate(cs):
        d.linea([q.abajo(), (s.x + 20 + 30 * k, s.y)])
    b1 = bd(d, ox + 110, 210, "cuentas")
    d.linea([s.abajo(), (ox + 110, 210)])
    d.texto(ox + 186, 116, "HTTP", 12)
    d.texto(ox + 118, 196, "SQL", 12)
    # Asignación
    ox = 500
    d.texto(ox + 80, 0, "Asignación", 14, "middle", negrita=True)
    rotulo(d, ox + 80, 18, "dónde corre y quién lo hace", "middle")
    for i, (n, q) in enumerate([("Teléfono del cliente", "ui.cliente"), ("Servidor web", "servicio.cuentas"), ("Servidor de datos", "datos.cuentas")]):
        y = 50 + i * 70
        d.rect(ox, y, 160, 56, SUAVE)
        d.texto(ox + 80, y + 17, n, 12, "middle", negrita=True)
        d.rect(ox + 20, y + 25, 120, 23)
        d.texto(ox + 80, y + 41, q, 12, "middle")
        if i:
            d.linea([(ox + 80, y - 14), (ox + 80, y)])
    d.guardar(SAL / "arq-estructuras.svg")


def cuatro_mas_uno():
    d = Dibujo("Vistas 4+1 de Kruchten: lógica, de desarrollo, de proceso y física, unidas por los escenarios o casos de uso")
    v = [(0, 0, "Vista lógica", "clases y objetos clave"), (300, 0, "Vista de desarrollo", "módulos para programar"),
         (0, 150, "Vista de proceso", "procesos en ejecución"), (300, 150, "Vista física", "hardware y despliegue")]
    cajas = []
    for x, y, t, s in v:
        c = d.rect(x, y, 200, 62, radio=4)
        d.texto(x + 100, y + 26, t, 14, "middle", negrita=True)
        d.texto(x + 100, y + 46, s, 12, "middle", color=GRIS)
        cajas.append(c)
    d.crudo(f'<ellipse cx="250" cy="106" rx="92" ry="30" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1.4"/>', (158, 76), (342, 136))
    d.texto(250, 103, "Escenarios", 14, "middle", negrita=True)
    d.texto(250, 119, "casos de uso (+1)", 12, "middle")
    d.relacion([(100, 62), (100, 150)], fin="abierta")
    d.relacion([(400, 62), (400, 150)], fin="abierta")
    d.relacion([(200, 31), (300, 31)], fin="abierta")
    d.relacion([(200, 181), (300, 181)], fin="abierta")
    d.guardar(SAL / "arq-4mas1.svg")


def capas():
    d = Dibujo("Arquitectura en capas: interfaz de usuario, gestión de la interfaz y autenticación, lógica de la aplicación, "
               "y soporte con sistema operativo y base de datos; cada capa usa a la de abajo")
    t = [("Interfaz de usuario",), ("Gestión de la interfaz", "autenticación y autorización"),
         ("Lógica de la aplicación", "funciones del negocio"), ("Soporte del sistema", "sistema operativo, base de datos")]
    for i, l in enumerate(t):
        y = i * 72
        d.rect(0, y, 300, 50, SUAVE if i % 2 else "#ffffff")
        d.texto(150, y + (30 if len(l) == 1 else 22), l[0], 14, "middle", negrita=True)
        if len(l) > 1:
            d.texto(150, y + 40, l[1], 12, "middle", color=GRIS)
        if i:
            d.relacion([(150, y - 22), (150, y)], fin="abierta", guion=True)
    d.relacion([(330, 10), (330, 256)], fin="abierta")
    rotulo(d, 342, 128, "depende de")
    rotulo(d, 342, 144, "(nunca hacia arriba)")
    d.guardar(SAL / "arq-capas.svg")


def repositorio():
    d = Dibujo("Repositorio: un entorno de desarrollo cuyas herramientas comparten datos a través de un repositorio central, sin hablarse entre sí")
    r = bd(d, 250, 100, "Repositorio", w=150, h=66)
    ps = [("Editor de UML", 0, 0), ("Editor de código", 175, 0), ("Generador", 370, 0),
          ("Analizador", 0, 215), ("Traductor", 185, 215), ("Informes", 370, 215)]
    for n, x, y in ps:
        w = 130 if n != "Editor de código" else 150
        c = caja(d, x, y, w, 40, n)
        p = c.abajo() if y == 0 else c.arriba()
        dx = {0: -52, 175: 0, 185: 0, 370: 52}[x]
        q = (250 + dx, 104 if y == 0 else 162)
        if dx == 0:
            q = (250, 100 if y == 0 else 166)
            p = (250, p[1])
        d.relacion([p, q], fin="abierta", inicio="abierta")
    d.guardar(SAL / "arq-repositorio.svg")


def tuberias():
    d = Dibujo("Tuberías y filtros en facturación: leer facturas, identificar pagos y, según el caso, emitir recibos o emitir recordatorios")
    a = caja(d, 0, 40, 120, 46, "Leer facturas", "emitidas", relleno=SUAVE, radio=16)
    b = caja(d, 170, 40, 120, 46, "Identificar", "pagos", relleno=SUAVE, radio=16)
    c = caja(d, 350, 0, 130, 46, "Emitir recibos", relleno=SUAVE, radio=16)
    e = caja(d, 350, 84, 130, 46, "Buscar pagos", "vencidos", relleno=SUAVE, radio=16)
    f = caja(d, 540, 84, 130, 46, "Emitir", "recordatorios", relleno=SUAVE, radio=16)
    d.relacion([a.der(), b.izq()], fin="llena")
    d.relacion([b.der(0.35), (320, 56), (320, 23), c.izq()], fin="llena")
    d.relacion([b.der(0.65), (320, 70), (320, 107), e.izq()], fin="llena")
    d.relacion([e.der(), f.izq()], fin="llena")
    rotulo(d, 230, 22, "filtro: transforma", "middle")
    rotulo(d, 145, 108, "tubería: lleva los datos", "middle")
    d.linea([(145, 96), (145, 68)], guion=True, color="#b8c2cc")
    d.guardar(SAL / "arq-tuberias.svg")


def microkernel():
    d = Dibujo("Microkernel: un sistema central mínimo con plug-ins independientes que se conectan por una interfaz común")
    n = d.rect(150, 78, 180, 84, SUAVE, radio=4)
    d.texto(240, 114, "Sistema central", 14, "middle", negrita=True)
    d.texto(240, 133, "lo mínimo para funcionar", 12, "middle", color=GRIS)
    for i, (x, y) in enumerate([(0, 0), (180, 0), (360, 0), (0, 200), (180, 200), (360, 200)]):
        c = caja(d, x, y, 120, 40, f"plug-in {'ABCDEF'[i]}")
        p = c.abajo() if y == 0 else c.arriba()
        px = {0: 180, 180: 240, 360: 300}[x]
        q = (px, 78 if y == 0 else 162)
        d.linea([p, q])
        d.crudo(f'<circle cx="{q[0]}" cy="{q[1]}" r="6" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (q[0] - 6, q[1] - 6), (q[0] + 6, q[1] + 6))
    rotulo(d, 345, 116, "○ interfaz que los")
    rotulo(d, 345, 132, "plug-ins implementan")
    d.guardar(SAL / "arq-microkernel.svg")


def maestro_esclavo():
    d = Dibujo("Maestro-esclavo en el control de semáforos: el maestro de la sala de control coordina a un esclavo que lee sensores y a otro que maneja los semáforos")
    m = d.rect(150, 0, 220, 62, SUAVE, radio=4)
    d.texto(260, 25, "Maestro: sala de control", 14, "middle", negrita=True)
    d.texto(260, 45, "calcula, coordina y comunica", 12, "middle", color=GRIS)
    a = caja(d, 0, 130, 210, 46, "Esclavo: control de sensores")
    b = caja(d, 310, 130, 220, 46, "Esclavo: control de semáforos")
    d.relacion([(200, 62), (105, 130)], fin="abierta", inicio="abierta")
    d.relacion([(320, 62), (420, 130)], fin="abierta", inicio="abierta")
    s = caja(d, 25, 220, 160, 36, "sensores de tránsito", tam=12)
    q = caja(d, 340, 220, 160, 36, "semáforos", tam=12)
    d.relacion([s.arriba(), (105, 176)], fin="abierta")
    d.relacion([(420, 176), q.arriba()], fin="abierta")
    rotulo(d, 110, 98, "datos", "end")
    rotulo(d, 412, 98, "órdenes")
    d.guardar(SAL / "arq-maestro-esclavo.svg")


def cliente_servidor():
    d = Dibujo("Reparto de las cuatro capas en cliente ligero de dos niveles, cliente pesado de dos niveles y cliente-servidor de tres niveles")
    capa = ["Presentación", "Gestión de datos", "Procesamiento", "Base de datos"]

    def col(x, titulo, sub, bloques):
        d.texto(x + 75, 0, titulo, 14, "middle", negrita=True)
        rotulo(d, x + 75, 17, sub, "middle")
        y = 32
        prev = None
        for nombre, cs in bloques:
            h = 26 + 27 * len(cs)
            d.rect(x, y, 150, h, SUAVE)
            d.texto(x + 75, y + 17, nombre, 12, "middle", negrita=True)
            for i, c in enumerate(cs):
                d.rect(x + 8, y + 24 + 27 * i, 134, 23)
                d.texto(x + 75, y + 40 + 27 * i, c, 12, "middle")
            if prev is not None:
                d.linea([(x + 75, prev), (x + 75, y)])
            prev = y + h
            y = prev + 24

    col(0, "Dos niveles", "cliente ligero", [("Cliente", capa[:1]), ("Servidor", capa[1:])])
    col(190, "Dos niveles", "cliente pesado", [("Cliente", ["Presentación", "Procesamiento"]), ("Servidor", ["Gestión de datos", "Base de datos"])])
    col(380, "Tres niveles", "multinivel", [("Cliente", capa[:1]), ("Servidor web", ["Gestión de datos", "Procesamiento"]), ("Servidor de datos", capa[3:])])
    d.guardar(SAL / "arq-cliente-servidor.svg")


def componentes_distribuidos():
    d = Dibujo("Componentes distribuidos: varios componentes, cada uno con su interfaz, se comunican mediante un middleware común")
    d.rect(0, 92, 520, 34, SUAVE)
    d.texto(260, 114, "Middleware de comunicación", 14, "middle", negrita=True)
    arriba = [("Integrador", "tendencias"), ("Integrador", "relaciones"), ("Visualizador", "gráficos")]
    abajo = [("Ventas", "alimentos"), ("Ventas", "libros"), ("Clientes", "")]
    for i in range(3):
        x = 10 + i * 180
        for (a, b), y, s in ((arriba[i], 0, 1), (abajo[i], 168, -1)):
            c = caja(d, x, y, 140, 48, *(q for q in (a, b) if q))
            py = c.y + c.h if s == 1 else c.y
            d.linea([(c.cx, py), (c.cx, py + s * 14)])
            d.crudo(f'<circle cx="{c.cx}" cy="{py + s * 19}" r="5" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>',
                    (c.cx - 5, py + s * 14), (c.cx + 5, py + s * 24))
            d.linea([(c.cx, py + s * 24), (c.cx, 92 if s == 1 else 126)])
    d.guardar(SAL / "arq-componentes-distribuidos.svg")


def p2p():
    d = Dibujo("Peer-to-peer: a la izquierda, red descentralizada pura; a la derecha, semicentralizada con un superpar que ayuda a los nodos a descubrirse")

    def nodo(x, y, n, r=17, relleno="#ffffff"):
        d.crudo(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{relleno}" stroke="{TINTA}" stroke-width="1.4"/>', (x - r, y - r), (x + r, y + r))
        d.texto(x, y + 5, n, 12, "middle")

    pos = [(30, 50), (110, 30), (190, 62), (62, 130), (150, 142), (222, 150), (108, 215), (196, 226)]
    un = [(0, 1), (1, 2), (0, 3), (1, 4), (3, 4), (2, 5), (4, 5), (3, 6), (6, 7), (5, 7), (2, 4)]
    d.texto(125, -10, "Pura", 14, "middle", negrita=True)
    for a, b in un:
        d.linea([pos[a], pos[b]])
    for i, (x, y) in enumerate(pos):
        nodo(x, y, f"n{i + 1}")
    ox = 300
    d.texto(ox + 125, -10, "Semicentralizada", 14, "middle", negrita=True)
    sp = (ox + 125, 130)
    pts = [(ox + 125 + 100 * math.cos(a), 130 + 92 * math.sin(a)) for a in [math.radians(-90 + 60 * k) for k in range(6)]]
    for p in pts:
        d.linea([sp, p], guion=True)
    for a, b in ((0, 1), (3, 4), (1, 2)):
        d.linea([pts[a], pts[b]], grosor=1.8)
    for i, (x, y) in enumerate(pts):
        nodo(x, y, f"n{i + 1}")
    nodo(*sp, "superpar", r=31, relleno=SUAVE)
    rotulo(d, ox + 125, 262, "punteada: descubrimiento · llena: intercambio directo", "middle", 11)
    d.guardar(SAL / "arq-p2p.svg")


def soa():
    d = Dibujo("Triángulo de SOA: el proveedor publica el servicio en el registro, el solicitante lo busca y después se enlaza directamente con el proveedor")
    r = caja(d, 170, 0, 160, 46, "Registro de servicios", relleno=SUAVE, negrita=True, tam=13)
    s = caja(d, 0, 150, 160, 46, "Solicitante", negrita=True)
    p = caja(d, 340, 150, 160, 46, "Proveedor", negrita=True)
    d.relacion([(80, 150), (210, 46)], fin="abierta")
    d.relacion([(420, 150), (290, 46)], fin="abierta")
    d.relacion([s.der(), p.izq()], fin="abierta", inicio="abierta")
    d.texto(128, 92, "2. busca", 13, "end")
    d.texto(372, 92, "1. publica (WSDL)", 13)
    d.texto(250, 166, "3. se enlaza y usa (SOAP)", 13, "middle")
    d.guardar(SAL / "arq-soa.svg")


def microservicios():
    d = Dibujo("Del monolito a los microservicios: a la izquierda, una aplicación única con una base de datos; a la derecha, servicios independientes "
               "detrás de un API Gateway, cada uno con su propia base")
    d.texto(75, -10, "Monolito", 14, "middle", negrita=True)
    a = caja(d, 15, 6, 120, 34, "aplicación web", tam=12)
    d.rect(0, 70, 150, 104, SUAVE)
    for i, t in enumerate(["usuarios", "pedidos", "pagos"]):
        caja(d, 15, 80 + i * 30, 120, 24, t, tam=12)
    d.linea([(75, 40), (75, 70)])
    b = bd(d, 75, 204, "una sola base", w=110)
    d.linea([(75, 174), (75, 204)])
    ox = 220
    d.texto(ox + 170, -10, "Microservicios", 14, "middle", negrita=True)
    caja(d, ox + 110, 6, 120, 34, "aplicación web", tam=12)
    caja(d, ox + 80, 70, 180, 32, "API Gateway", relleno=SUAVE, negrita=True)
    d.linea([(ox + 170, 40), (ox + 170, 70)])
    for i, t in enumerate(["usuarios", "pedidos", "pagos"]):
        x = ox + i * 120
        c = caja(d, x, 134, 100, 40, t)
        d.linea([(ox + 120 + i * 50, 102), (x + 50, 134)])
        bd(d, x + 50, 204, "base propia", w=88)
        d.linea([(x + 50, 174), (x + 50, 204)])
    d.guardar(SAL / "arq-microservicios.svg")


if __name__ == "__main__":
    for f in (tres_estructuras, cuatro_mas_uno, capas, repositorio, tuberias, microkernel, maestro_esclavo,
              cliente_servidor, componentes_distribuidos, p2p, soa, microservicios):
        f()
