"""Figuras de los exámenes de teoría que PlantUML no dibuja como el original."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
import warnier  # noqa: E402
from uml import Dibujo, TINTA, ancho  # noqa: E402
from warnier import hoja  # noqa: E402

SAL = AQUI.parent


def suscripcion():
    d = Dibujo("Subscription y Reservation, con una autoasociación")
    s = d.clase(40, 90, "Subscription", w=120)
    r = d.clase(40, 230, "Reservation", w=120)
    d.linea([(75, s.y), (75, 40), (215, 40), (215, s.cy), s.der()])
    d.texto(108, 31, "◀ Priority", 13, negrita=True)
    d.texto(66, 80, "next", 13, "end")
    d.texto(82, 80, "0..1", 13)
    d.texto(170, s.cy - 6, "0..1", 13)
    d.texto(170, s.cy + 18, "previous", 13)
    d.linea([s.abajo(), r.arriba()])
    d.texto(s.cx - 9, s.y + s.h + 20, "source", 13, "end")
    d.texto(s.cx + 9, s.y + s.h + 22, "*", 16)
    d.texto(r.cx - 9, r.y - 9, "tickets", 13, "end")
    d.texto(r.cx + 9, r.y - 4, "*", 16)
    d.guardar(SAL / "teo-suscripcion.svg")


def registro():
    d = Dibujo("Asociación ternaria Registration")
    e = d.clase(180, 20, "Student", w=100)
    c = d.clase(0, 130, "Course", w=100)
    p = d.clase(370, 130, "Professor", w=110)
    x, y = 230, c.cy
    d.capas.append(f'<polygon points="{x},{y - 20} {x + 26},{y} {x},{y + 20} {x - 26},{y}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>')
    d.linea([e.abajo(), (x, y - 20)])
    d.linea([c.der(), (x - 26, y)])
    d.linea([p.izq(), (x + 26, y)])
    d.texto(x + 8, e.y + e.h + 18, "*", 16)
    d.texto(108, y - 4, "*", 16)
    d.texto(362, y - 7, "0..1", 13, "end")
    d.texto(x, y + 40, "Registration", 13, "middle", negrita=True)
    d.guardar(SAL / "teo-registro.svg")


def elipse(d, cx, cy, rx, ry, lineas, guion=False):
    g = ' stroke-dasharray="7 5"' if guion else ""
    d.crudo(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"{g}/>', (cx - rx, cy - ry), (cx + rx, cy + ry))
    for i, t in enumerate(lineas):
        d.texto(cx, cy + 5 + (i - (len(lineas) - 1) / 2) * 17, t, 14, "middle", negrita=True)


def pedido_cu():
    d = Dibujo("Place Order, con inclusión y extensión")
    elipse(d, 230, 70, 88, 48, [])
    d.linea([(145, 72), (315, 72)])
    d.texto(230, 60, "Place Order", 14, "middle", negrita=True)
    d.texto(230, 92, "more requests", 13, "middle")
    elipse(d, 480, 70, 66, 38, ["Request", "Catalog"])
    d.relacion([(414, 70), (318, 70)], fin="abierta", guion=True)
    d.texto(366, 60, "«extend»", 13, "middle")
    for cx, tx, ls, x0 in ((60, "end", ["Supply", "Customer", "Data"], 175), (230, "start", ["Order", "Product"], 230), (400, "start", ["Arrange", "Payment"], 285)):
        ry = 44 if len(ls) == 3 else 36
        elipse(d, cx, 260, 66, ry, ls)
        y0 = 70 + 48 * (1 - ((x0 - 230) / 88) ** 2) ** .5
        fx = cx + (14 if cx < 230 else -14 if cx > 230 else 0)
        fy = 260 - ry * (1 - ((fx - cx) / 66) ** 2) ** .5
        d.relacion([(x0, y0), (fx, fy)], fin="abierta", guion=True)
        mx = (x0 + fx) / 2
        d.texto(mx + (-12 if tx == "end" else 12), 172, "«include»", 13, tx)
    d.guardar(SAL / "teo-pedido-cu.svg")


def inmueble():
    d = Dibujo("Colaboración RealEstateSale")
    elipse(d, 300, 140, 290, 128, [], guion=True)
    d.texto(300, 45, "RealEstateSale", 15, "middle", negrita=True)
    y = 62
    dx = 290 * (1 - ((y - 140) / 128) ** 2) ** .5
    d.linea([(300 - dx, y), (300 + dx, y)], guion=True)

    def parte(x, y, t, w):
        r = d.rect(x, y, w, 32)
        d.texto(r.cx, r.cy + 5, t, 13, "middle")
        return r
    s, p, b = parte(70, 95, "seller: Person", 110), parte(222, 95, "property: RealEstate", 156), parte(420, 95, "buyer: Person", 110)
    sa, ba = parte(62, 170, "sellerAgent: Realtor", 150), parte(392, 170, "buyerAgent: Realtor", 150)
    d.linea([s.der(), p.izq()])
    d.linea([p.der(), b.izq()])
    d.linea([(s.cx, s.y + s.h), (s.cx, sa.y)])
    d.linea([(b.cx, b.y + b.h), (b.cx, ba.y)])
    d.guardar(SAL / "teo-inmueble.svg")


def atleta():
    d = Dibujo("Atleta, con dos subclases y una restricción sin completar")
    a = d.clase(150, 20, "Atleta", w=110, abstracta=True)
    n, g = d.clase(30, 150, "Nadador", w=110), d.clase(270, 150, "Golfista", w=110)
    d.relacion([n.arriba(), a.abajo(.3)], fin="triangulo")
    d.relacion([g.arriba(), a.abajo(.7)], fin="triangulo")
    d.linea([(100, 104), (312, 104)], guion=True)
    d.texto(320, 109, "{1, 2}", 14, negrita=True)
    d.guardar(SAL / "teo-atleta.svg")


def calificada():
    d = Dibujo("Asociación calificada entre Company y Employee")
    c = d.clase(20, 20, "Company", w=120, vacios=True)
    q = d.rect(c.x + c.w, c.y + 9, 104, 30)
    d.texto(q.cx, q.cy + 5, "SSN: String", 13, "middle")
    e = d.clase(400, 20, "Employee", w=120, vacios=True)
    d.linea([q.der(), (e.x, q.cy)])
    d.texto(e.x - 8, q.cy - 7, "0..1", 13, "end")
    d.guardar(SAL / "teo-calificada.svg")


def acoplamiento():
    d = Dibujo("Dos diagramas de comunicación con distinto acoplamiento")

    def obj(x, y, t, w=110):
        r = d.rect(x, y, w, 36)
        d.texto(r.cx, r.cy + 5, t, 13, "middle", negrita=True)
        return r

    def mensaje(x, y, t, hacia, ancla="start"):
        d.texto(x, y, t, 13, ancla)
        an = ancho(t, 13)
        x0 = {"start": x, "middle": x - an / 2, "end": x - an}[ancla] + an + 8
        pts = {"der": [(x0, y - 4), (x0 + 26, y - 4)], "abajo": [(x0 + 8, y - 13), (x0 + 8, y + 9)], "diag": [(x0, y - 12), (x0 + 20, y + 4)]}[hacia]
        d.relacion(pts, fin="llena")
    for k, (y0, titulo) in enumerate(((40, "Figura 1"), (270, "Figura 2"))):
        d.texto(20, y0 - 14, titulo, 15, negrita=True)
        reg = obj(150, y0 + 14, ":Register")
        venta_y = y0 + 14 if k else y0 + 120
        d.relacion([(20, reg.cy), reg.izq()], fin="")
        mensaje(24, reg.cy - 9, "makePayment()", "der")
        if k:
            v = obj(420, venta_y, ":Sale")
            pago = obj(420, y0 + 120, "p: Payment")
            d.linea([reg.der(), v.izq()])
            mensaje(275, reg.cy - 9, "1: makePayment()", "der")
            d.linea([v.abajo(), pago.arriba()])
            mensaje(v.cx + 12, y0 + 90, "1.1: create()", "abajo")
        else:
            pago = obj(420, y0 + 14, "p: Payment")
            v = obj(420, venta_y, ":Sale")
            d.linea([reg.der(), pago.izq()])
            mensaje(290, reg.cy - 9, "1: create()", "der")
            d.linea([reg.der(.9), v.izq()])
            mensaje(190, y0 + 118, "2: addPayment(p)", "diag")
    d.guardar(SAL / "teo-acoplamiento.svg")


def nodo(d, x, y, w, h, titulo, p=16):
    d.crudo(f'<path d="M{x} {y} L{x + p} {y - p} H{x + w + p} V{y + h - p} L{x + w} {y + h} V{y} Z M{x + w} {y} L{x + w + p} {y - p}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>',
            (x, y - p), (x + w + p, y + h))
    r = d.rect(x, y, w, h)
    d.texto(x + 12, y + 22, titulo, 13, subrayado=True)
    return r


def despliegue():
    d = Dibujo("Diagrama de despliegue con seis referencias")
    s, c = nodo(d, 190, 40, 330, 150, "server: BankServer"), nodo(d, 190, 270, 330, 120, "client: ATMKiosk")
    db = d.rect(390, 60, 110, 44)
    d.texto(db.cx, db.cy + 5, "accountDB", 13, "middle", subrayado=True)
    t = d.rect(230, 112, 120, 40)
    d.texto(t.cx, t.cy + 5, "Transaction.jar", 13, "middle", subrayado=True)
    d.relacion([(300, 112), (388, 86)], fin="abierta", guion=True)
    d.linea([t.der(), (394, t.cy)])
    d.crudo(f'<circle cx="400" cy="{t.cy}" r="6" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (394, t.cy - 6), (406, t.cy + 6))
    d.texto(412, t.cy + 5, "update", 13)
    g = d.rect(390, 325, 110, 40)
    d.texto(g.cx, g.cy + 5, "ATM-GUI.jar", 13, "middle", subrayado=True)
    d.relacion([(440, 325), (402, t.cy + 8)], fin="abierta", guion=True)
    d.linea([(300, 190), (300, 254)])
    co = d.rect(20, 185, 116, 44)
    d.texto(co.x + 12, co.cy + 6, "Transaction", 13, negrita=True)
    d.rect(co.x + 97, co.y + 6, 12, 14, grosor=1.1)
    for yy in (8, 14):
        d.rect(co.x + 93, co.y + yy, 8, 4, grosor=1.1)
    d.relacion([(236, 152), (138, 196)], fin="abierta", guion=True)
    d.texto(178, 170, "«manifest»", 12, "end")
    for n, (x, y), hacia in ((1, (120, 96), (228, 128)), (2, (590, 78), (502, 80)), (3, (590, 134), (462, 132)),
                             (4, (228, 226), (298, 222)), (5, (96, 318), (188, 330)), (6, (270, 352), (388, 346))):
        color = "#a80036"
        d.texto(x, y + 5, f"[{n}]", 13, "middle", negrita=True, color=color)
        sx = 14 if hacia[0] > x else -14
        d.linea([(x + sx, y), hacia], color=color, grosor=1.1)
    d.guardar(SAL / "teo-despliegue.svg")


def modulos():
    d = Dibujo("Dos diagramas de estructura con los mismos módulos y llamadas")
    llamadas = {"A": ("A1", "A2"), "B": ("B1", "B2"), "C": ("A1", "B1")}
    for x0, nombre, medio, abajo in ((0, "Diag. 1", "ABC", ("A1", "A2", "B1", "B2")), (380, "Diag. 2", "ACB", ("A2", "A1", "B1", "B2"))):
        def caja(cx, y, t):
            r = d.rect(cx - 35, y, 70, 38)
            d.texto(cx, y + 24, t, 13, "middle", negrita=True)
            return r
        main = caja(x0 + 160, 20, "MAIN")
        m = {k: caja(x0 + 50 + i * 110, 120, k) for i, k in enumerate(medio)}
        h = {k: caja(x0 + 35 + i * 83, 230, k) for i, k in enumerate(abajo)}
        for k, r in m.items():
            d.relacion([main.abajo(.5 + (list(m).index(k) - 1) * .3), r.arriba()], fin="llena")
        quien = {}
        for k, hijos in llamadas.items():
            for hijo in hijos:
                quien.setdefault(hijo, []).append(k)
        for k, r in m.items():
            hijos = sorted(llamadas[k], key=lambda q: h[q].cx)
            for i, hijo in enumerate(hijos):
                padres = sorted(quien[hijo], key=lambda q: m[q].cx)
                t = .5 if len(padres) == 1 else (.3, .7)[padres.index(k)]
                d.relacion([r.abajo((.3, .7)[i]), h[hijo].arriba(t)], fin="llena")
        d.texto(x0 + 160, 300, nombre, 14, "middle", negrita=True)
    d.guardar(SAL / "teo-modulos.svg")


def alarma():
    d = Dibujo("Máquina de estados del controlador de una alarma")

    def estado(x, y, w, h, t):
        r = d.rect(x, y, w, h, radio=12)
        if t:
            d.texto(r.cx, r.cy + 5, t, 14, "middle")
        return r

    def inicial(x, y):
        d.crudo(f'<circle cx="{x}" cy="{y}" r="8" fill="{TINTA}"/>', (x - 8, y - 8), (x + 8, y + 8))
    inicial(110, 20)
    ini, idle, com = estado(50, 60, 120, 38, "Initializing"), estado(50, 160, 120, 60, "Idle"), estado(50, 330, 120, 42, "Command")
    act = estado(360, 90, 390, 180, "")
    d.texto(act.cx, act.y + 21, "Active", 14, "middle")
    d.linea([(act.x, act.y + 32), (act.x + act.w, act.y + 32)])
    d.texto(act.x + 12, act.y + 51, "entry / setAlarm", 13)
    d.texto(act.x + 12, act.y + 69, "exit / clearAlarm", 13)
    d.linea([(act.x, act.y + 80), (act.x + act.w, act.y + 80)])
    y = act.y + 112
    inicial(act.x + 28, y + 19)
    sub = [estado(act.x + 62 + i * 112, y, 88, 38, t) for i, t in enumerate(("Checking", "Calling", "Waiting"))]
    d.relacion([(act.x + 36, y + 19), sub[0].izq()], fin="abierta")
    for a, b in zip(sub, sub[1:]):
        d.relacion([a.der(), b.izq()], fin="abierta")
    d.relacion([(110, 28), ini.arriba()], fin="abierta")
    d.relacion([ini.abajo(), idle.arriba()], fin="abierta")
    d.relacion([idle.der(.25), (act.x, idle.y + 15)], fin="abierta")
    d.texto(265, idle.y + 8, "alarm (s)", 13, "middle")
    d.relacion([(act.x, idle.y + 45), idle.der(.75)], fin="abierta")
    d.relacion([act.abajo(.3), (act.x + act.w * .3, com.cy), com.der()], fin="abierta")
    d.relacion([idle.abajo(.3), com.arriba(.3)], fin="abierta")
    d.relacion([com.arriba(.75), idle.abajo(.75)], fin="abierta")
    d.texto(78, 282, "attention", 13, "end")
    d.relacion([idle.izq(.25), (10, idle.y + 15), (10, idle.y + 45), idle.izq(.75)], fin="abierta")
    d.texto(0, idle.y + 28, "after (10 seconds)", 13, "end")
    d.texto(0, idle.y + 44, "/ selfTest", 13, "end")
    d.guardar(SAL / "teo-alarma.svg")


def android():
    d = Dibujo("Clases de una aplicación de Android que usa la cámara")
    sh = d.clase(110, 20, "android.view::SurfaceHolder", (), ("+ addCallback(callback: SurfaceHolder.Callback)", "+ removeCallback(callback: SurfaceHolder.Callback)",
                 "+ getSurface(): Surface"), w=330, abstracta=True, estereotipo="interface")
    cb = d.clase(110, 200, "android.view::SurfaceHolder.Callback", (), ("+ surfaceChanged(holder: SurfaceHolder, …)", "+ surfaceCreated(holder: SurfaceHolder)",
                 "+ surfaceDestroyed(holder: SurfaceHolder)"), w=330, abstracta=True, estereotipo="interface")
    sv = d.clase(50, 370, "android.view::SurfaceView", (), ("+ getHolder(): SurfaceHolder",), w=205)
    pr = d.clase(80, 490, "Preview", ("~ mHolder: SurfaceHolder",), ("+ surfaceChanged(holder: SurfaceHolder, …)", "+ surfaceCreated(holder: SurfaceHolder)",
                 "+ surfaceDestroyed(holder: SurfaceHolder)"), w=330)
    ac = d.clase(660, 90, "android.app::Activity", w=170)
    cd = d.clase(660, 230, "CameraDemo", ("~ buttonClick: Button",), w=170)
    ca = d.clase(630, 540, "android.hardware::Camera", (), ("+ setPreviewDisplay(holder: SurfaceHolder)",), w=290)
    d.relacion([(230, sh.y + sh.h), (230, cb.y)], fin="abierta", guion=True)
    d.texto(222, 166, "«use»", 12, "end")
    d.relacion([(330, cb.y), (330, sh.y + sh.h)], fin="abierta", guion=True)
    d.texto(338, 166, "«use»", 12)
    d.relacion([(150, pr.y), (150, sv.y + sv.h)], fin="triangulo")
    d.relacion([(320, pr.y), (320, cb.y + cb.h)], fin="triangulo", guion=True)
    d.relacion([(pr.x, 540), (20, 540), (20, 70), (sh.x, 70)], fin="abierta", guion=True)
    d.texto(28, 300, "«use»", 12)
    d.relacion([cd.arriba(), ac.abajo()], fin="triangulo")
    der = pr.x + pr.w
    d.relacion([(cd.x, 243), (560, 243), (560, 512), (der, 512)], fin="abierta", inicio="rombo")
    d.texto(der + 14, 505, "~ preview", 12)
    d.relacion([(der, 540), (595, 540), (595, 268), (cd.x, 268)], fin="abierta", inicio="rombo")
    d.texto(cd.x - 8, 286, "- context", 12, "end")
    d.relacion([(745, cd.y + cd.h), (745, ca.y)], fin="abierta", inicio="rombo")
    d.texto(753, ca.y - 10, "~ camera", 12)
    d.relacion([(der, 585), (ca.x, 585)], fin="abierta", inicio="rombo")
    d.texto(ca.x - 12, 602, "+ camera", 12, "end")
    d.relacion([(ca.x + ca.w, 570), (950, 570), (950, 50), (sh.x + sh.w, 50)], fin="abierta", guion=True)
    d.texto(942, 300, "«use»", 12, "end")
    d.guardar(SAL / "teo-android.svg")


def resumen():
    """El Warnier del resumen de cuenta, copiado de la clase de reportes de la cátedra."""
    d = Dibujo("Diagrama de Warnier de un resumen de cuenta: cabecera, cuerpo con n páginas de m movimientos, y pie con los totales")
    warnier._dibujar(d, 0, 0, ("Resumen", "", [
        ("Cabecera", "1 vez", [("Línea Título", "1 vez", [hoja("Mes"), hoja("Año")]),
                               ("Línea Cliente", "1 vez", [hoja("Nombre"), hoja("Cliente Nro."), hoja("Dirección"), hoja("Saldo Ant")])]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [
            ("Cabecera", "1 vez", [hoja("Pág. Actual"), hoja("Total pág.")]),
            ("Cuerpo", "1 vez", [("Movimientos", "m veces", [hoja("Fecha"), hoja("Movimiento"), hoja("Débito"), hoja("Crédito")])])])]),
        ("Pie", "1 vez", [hoja("Total Débito"), hoja("Total Crédito"), hoja("Saldo")])]))
    d.guardar(SAL / "teo-resumen.svg")


def empleo():
    d = Dibujo("Asociación entre Empresa y Persona, con multiplicidades y roles")
    e, p = d.clase(20, 20, "Empresa", w=130, vacios=True), d.clase(400, 20, "Persona", w=130, vacios=True)
    d.linea([e.der(), p.izq()])
    d.texto(e.x + e.w + 10, e.cy - 8, "0..*", 13)
    d.texto(e.x + e.w + 10, e.cy + 20, "empleador", 13)
    d.texto(p.x - 10, p.cy - 8, "1..*", 13, "end")
    d.texto(p.x - 10, p.cy + 20, "empleado", 13, "end")
    d.guardar(SAL / "teo-empleo.svg")


def venta():
    d = Dibujo("Diagrama de casos de uso: Cashier participa en Process Sale")
    a = d.actor(70, 50, "Cashier")
    m = d.rect(180, 20, 270, 130)
    d.texto(m.cx, m.y + 22, "NextGen POS", 13, "middle", negrita=True)
    elipse(d, m.cx, 92, 92, 34, ["Process Sale"])
    d.linea([(a.x + a.w + 6, 92), (m.cx - 92, 92)])
    d.guardar(SAL / "teo-venta.svg")


def artefacto(d, x, y, nombre, w=170, estereotipo="artifact"):
    r = d.rect(x, y, w, 46)
    d.texto(r.cx, y + 18, f"«{estereotipo}»", 12, "middle")
    d.texto(r.cx, y + 35, nombre, 13, "middle", negrita=True)
    return r


def componente(d, x, y, nombre, w=170):
    r = d.rect(x, y, w, 46)
    d.texto(r.cx, y + 18, "«component»", 12, "middle")
    d.texto(r.cx, y + 35, nombre, 13, "middle", negrita=True)
    d.rect(x + w - 21, y + 6, 12, 14, grosor=1.1)
    for yy in (8, 14):
        d.rect(x + w - 25, y + yy, 8, 4, grosor=1.1)
    return r


def servidor():
    d = Dibujo("Dos diagramas de despliegue de ShoppingCart.jar y Order.jar en :AppServer1, uno anidado y otro con dependencias deploy")
    nodo(d, 20, 40, 230, 190, ":AppServer1")
    s, o = artefacto(d, 50, 80, "ShoppingCart.jar"), artefacto(d, 50, 168, "Order.jar")
    d.relacion([s.abajo(), o.arriba()], fin="abierta", guion=True)
    n = nodo(d, 400, 40, 250, 70, ":AppServer1")
    s, o = artefacto(d, 320, 200, "ShoppingCart.jar"), artefacto(d, 580, 200, "Order.jar")
    d.relacion([s.arriba(), (n.x + 60, n.y + n.h)], fin="abierta", guion=True)
    d.relacion([o.arriba(), (n.x + 200, n.y + n.h)], fin="abierta", guion=True)
    d.texto(418, 158, "«deploy»", 12, "end")
    d.texto(652, 158, "«deploy»", 12)
    d.relacion([s.der(), o.izq()], fin="abierta", guion=True)
    d.guardar(SAL / "teo-servidor.svg")


def club():
    d = Dibujo("Despliegue de una aplicación web: book_club_app.war manifiesta a OnlineOrders y usa el esquema Orders")
    nodo(d, 20, 40, 270, 190, "«device» Application Server")
    c = d.rect(45, 80, 220, 130)
    d.texto(c.cx, c.y + 18, "«executionEnvironment»", 12, "middle")
    d.texto(c.cx, c.y + 35, "Servlet Container", 13, "middle", negrita=True)
    w = artefacto(d, 60, 145, "book_club_app.war", 190)
    nodo(d, 440, 40, 250, 190, "«device» Database Server")
    b = d.rect(465, 80, 200, 130)
    d.texto(b.cx, b.y + 18, "«executionEnvironment»", 12, "middle")
    d.texto(b.cx, b.y + 35, "DBMS", 13, "middle", negrita=True)
    o = artefacto(d, 485, 145, "Orders", 160)
    d.linea([(306, 62), (440, 62)])
    d.relacion([w.der(), o.izq()], fin="abierta", guion=True)
    k = componente(d, 60, 300, "OnlineOrders", 190)
    d.relacion([w.abajo(), k.arriba()], fin="abierta", guion=True)
    d.texto(w.cx + 10, 268, "«manifest»", 12)
    d.guardar(SAL / "teo-club.svg")


def fragmentos():
    d = Dibujo("Diagrama de secuencia con tres fragmentos combinados cuyo operador está reemplazado por los números 1, 2 y 3")
    xs = {":Cajero": 80, ":Venta": 280, ":Pago": 480}
    for t, x in xs.items():
        r = d.rect(x - 50, 20, 100, 34)
        d.texto(x, r.cy + 5, t, 13, "middle", negrita=True)
        d.linea([(x, 54), (x, 560)], guion=True, grosor=1)
    c, v, p = xs.values()

    def msj(a, b, y, t, vuelta=False):
        d.relacion([(a, y), (b, y)], fin="abierta" if vuelta else "llena", guion=vuelta)
        d.texto((a + b) / 2, y - 6, t, 12, "middle", halo=True)

    def marco(x, y, w, h, n, guardas):
        d.crudo(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{TINTA}" stroke-width="1.3"/>'
                f'<path d="M{x} {y} H{x + 44} V{y + 13} L{x + 34} {y + 23} H{x} Z" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (x, y), (x + w, y + h))
        d.texto(x + 18, y + 17, str(n), 14, "middle", negrita=True, color="#a80036")
        for i, (yy, g) in enumerate(guardas):
            if i:
                d.linea([(x, yy), (x + w, yy)], guion=True)
            d.texto(x + 56, yy + 17, f"[{g}]", 12, halo=True)
    msj(c, v, 84, "finalizar()")
    marco(20, 104, 340, 76, 1, [(104, "tiene tarjeta de socio")])
    msj(c, v, 160, "aplicarDescuento()")
    marco(20, 204, 540, 336, 2, [(204, "paga en efectivo"), (276, "else")])
    msj(c, v, 256, "registrarEfectivo(monto)")
    msj(c, v, 326, "pagarConTarjeta(datos)")
    msj(v, p, 360, "autorizar(monto)")
    marco(50, 384, 490, 136, 3, [(384, "autorizado"), (454, "else")])
    msj(v, c, 436, "comprobante", True)
    msj(v, c, 502, "pago rechazado", True)
    d.guardar(SAL / "teo-fragmentos.svg")


def ordenable():
    d = Dibujo("La clase String realiza la interfaz Sortable")
    i = d.clase(20, 20, "Sortable", w=130, vacios=True, estereotipo="interface")
    s = d.clase(20, 160, "String", w=130, vacios=True)
    d.relacion([s.arriba(), i.abajo()], fin="triangulo", guion=True)
    d.guardar(SAL / "teo-ordenable.svg")


def arreglo():
    d = Dibujo("Diagrama de actividades para corregir un problema: dos flujos en paralelo se sincronizan antes de Release Fix")

    def accion(x, y, t, w=128):
        r = d.rect(x, y, w, 40, radio=14)
        d.texto(r.cx, r.cy + 5, t, 13, "middle")
        return r

    def rombo(x, y):
        d.capas.append(f'<polygon points="{x},{y - 17} {x + 17},{y} {x},{y + 17} {x - 17},{y}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>')

    def barra(x, y0, y1):
        d.crudo(f'<rect x="{x - 3}" y="{y0}" width="6" height="{y1 - y0}" fill="{TINTA}"/>', (x - 3, y0), (x + 3, y1))
    f = lambda *p: d.relacion(p, fin="abierta")
    d.crudo(f'<circle cx="20" cy="130" r="8" fill="{TINTA}"/>', (12, 122), (28, 138))
    reg = accion(56, 110, "Register Problem")
    barra(220, 40, 220)
    eva, rev = accion(262, 45, "Evaluate Impact"), accion(470, 45, "Revise Plan")
    rombo(272, 190)
    fix, tst = accion(318, 170, "Fix Problem", 112), accion(470, 170, "Test Fix", 96)
    rombo(604, 190)
    barra(690, 40, 220)
    rel = accion(726, 110, "Release Fix", 112)
    d.crudo(f'<circle cx="884" cy="130" r="11" fill="#ffffff" stroke="{TINTA}" stroke-width="1.5"/><circle cx="884" cy="130" r="6.5" fill="{TINTA}"/>', (873, 119), (895, 141))
    f((28, 130), reg.izq())
    f(reg.der(), (217, 130))
    f((223, 65), eva.izq())
    f(eva.der(), rev.izq())
    f(rev.der(), (687, 65))
    f((223, 190), (255, 190))
    f((289, 190), fix.izq())
    f(fix.der(), tst.izq())
    f(tst.der(), (587, 190))
    f((621, 190), (687, 190))
    d.texto(626, 181, "[accepted]", 12)
    f((604, 207), (604, 262), (272, 262), (272, 207))
    d.texto(438, 254, "[rejected]", 12, "middle")
    f((693, 130), rel.izq())
    f(rel.der(), (873, 130))
    d.guardar(SAL / "teo-arreglo.svg")


def microservicios():
    d = Dibujo("Pedidos de clientes que llegan a una capa de API y, debajo, servicios que tienen cada uno su propia base de datos")
    xs = [20 + i * 150 for i in range(4)]
    for x in xs:
        r = d.rect(x, 20, 120, 34)
        d.texto(r.cx, r.cy + 5, "Client requests", 13, "middle")
        d.relacion([r.abajo(), (r.cx, 92)], fin="abierta")
    api = d.rect(20, 92, 570, 34, relleno="#e8edf2")
    d.texto(api.cx, api.cy + 5, "API layer", 13, "middle", negrita=True)
    for x in xs:
        s = d.rect(x, 166, 120, 84, guion=True)
        d.relacion([(s.cx, 126), s.arriba()], fin="abierta")
        d.texto(s.cx, 185, "Service", 13, "middle", negrita=True)
        for i in range(2):
            m = d.rect(x + 10 + i * 52, 198, 48, 36)
            d.texto(m.cx, m.cy + 4, "module", 11, "middle")
        d.linea([s.abajo(), (s.cx, 282)])
        d.crudo(f'<path d="M{s.cx - 26} 290 V326 A26 9 0 0 0 {s.cx + 26} 326 V290" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>'
                f'<ellipse cx="{s.cx}" cy="290" rx="26" ry="9" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (s.cx - 26, 281), (s.cx + 26, 335))
    d.guardar(SAL / "teo-microservicios.svg")


def iconos():
    d = Dibujo("Cuatro íconos numerados: 1, un círculo con una flecha; 2, un círculo unido a una raya vertical; 3, un círculo apoyado en una raya; 4, un círculo solo")
    y, r = 40, 26
    xs = [40 + i * 120 for i in range(4)]
    for i, x in enumerate(xs, 1):
        d.crudo(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.6"/>', (x - r, y - r), (x + r, y + r))
        d.texto(x, y + r + 34, str(i), 16, "middle", negrita=True)
    d.linea([(xs[0] + 12, y - r - 9), (xs[0], y - r), (xs[0] + 12, y - r + 9)])
    d.linea([(xs[1] - r - 12, y - 18), (xs[1] - r - 12, y + 18)])
    d.linea([(xs[1] - r - 12, y), (xs[1] - r, y)])
    d.linea([(xs[2] - r, y + r), (xs[2] + r, y + r)])
    d.guardar(SAL / "teo-iconos.svg")


if __name__ == "__main__":
    for f in (android, alarma, suscripcion, registro, pedido_cu, inmueble, atleta, calificada, acoplamiento, despliegue, modulos,
              resumen, empleo, venta, servidor, club, fragmentos, ordenable, arreglo, microservicios, iconos):
        f()
