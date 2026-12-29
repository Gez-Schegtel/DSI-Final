"""Figuras del segundo parcial 2024, su recuperatorio, el primer parcial 2025 y los cuestionarios de 2025."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from arquitectura import caja  # noqa: E402
from estructurado import cupla  # noqa: E402
from uml import Dibujo, TINTA, SUAVE, ancho  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"
ROJO = "#a80036"


# --- Flujos de trabajo del Proceso Unificado, para completar --------------------

def flujo(titulo, archivo, carriles, actividades, flechas, w=760, alto=74):
    """carriles: textos de la izquierda. actividades: {clave: (x, carril, texto)}. Los «[n]» van en rojo."""
    d = Dibujo(titulo)
    for i, t in enumerate(carriles):
        y = i * alto
        if i:
            d.linea([(0, y), (w, y)], guion=True, color="#9aa5b1")
        d.texto(6, y + alto / 2 + 5, t, 13, negrita=True, color=ROJO if t.startswith("[") else TINTA)
    cajas = {}
    for k, (x, c, t) in actividades.items():
        n = t.startswith("[")
        ls = t.split("\n")
        r = d.rect(x, c * alto + 16, 128, alto - 32, SUAVE, radio=4)
        for j, l in enumerate(ls):
            d.texto(r.cx, r.cy + 5 + (j - (len(ls) - 1) / 2) * 15, l, 13, "middle", negrita=n, color=ROJO if n else TINTA)
        cajas[k] = r
    for a, b, *codo in flechas:
        p, q = cajas[a], cajas[b]
        if codo == ["sube"]:
            d.relacion([(p.x + p.w * .8, p.y), (q.cx, p.y - 12), (q.cx, q.y + q.h)] if p.cx != q.cx else [p.arriba(), q.abajo()], fin="abierta")
        elif codo == ["lado"]:
            d.relacion([p.der(), q.izq()], fin="abierta")
        elif q.y > p.y:
            d.relacion([p.der(), (q.cx, p.cy), q.arriba()] if q.cx > p.x + p.w else [p.abajo(), q.arriba()], fin="abierta")
        else:
            d.relacion([p.der(), (q.cx, p.cy), q.abajo()], fin="abierta")
    d.guardar(SAL / archivo)


def requisitos():
    flujo("Flujo de trabajo de requisitos con siete lugares para completar: tres trabajadores y cuatro actividades", "teo-flujo-requisitos.svg",
          ["[1]", "[2]", "Especificador de casos de uso", "[3]"],
          {"a": (200, 0, "[4]"), "e": (630, 0, "Estructurar el\nmodelo de CU"), "b": (300, 1, "[5]"), "c": (430, 2, "[6]"), "d": (540, 3, "[7]")},
          [("a", "b"), ("b", "c"), ("c", "d"), ("c", "e")])


def diseno():
    d = Dibujo("Flujo de trabajo de diseño con cinco lugares para completar: dos trabajadores y tres actividades")
    alto, w = 80, 760
    for i, t in enumerate(("Arquitecto", "[1]", "[2]")):
        if i:
            d.linea([(0, i * alto), (w, i * alto)], guion=True, color="#9aa5b1")
        d.texto(6, i * alto + alto / 2 + 5, t, 13, negrita=True, color=ROJO if t.startswith("[") else TINTA)

    def act(x, c, t):
        n = t.startswith("[")
        r = d.rect(x, c * alto + 18, 128, alto - 36, SUAVE, radio=4)
        ls = t.split("\n")
        for j, l in enumerate(ls):
            d.texto(r.cx, r.cy + 5 + (j - (len(ls) - 1) / 2) * 15, l, 13, "middle", negrita=n, color=ROJO if n else TINTA)
        return r
    a, cu, cl, sub = act(170, 0, "[3]"), act(470, 1, "Diseñar un\ncaso de uso"), act(330, 2, "[4]"), act(630, 2, "[5]")
    d.relacion([a.der(), (cu.cx, a.cy), cu.arriba()], fin="abierta")
    d.relacion([a.abajo(), (a.cx, cl.cy), cl.izq()], fin="abierta")
    d.relacion([(cl.cx, cl.y), (cl.cx, cu.cy), cu.izq()], fin="abierta")
    d.relacion([cu.der(), (sub.cx, cu.cy), sub.arriba()], fin="abierta")
    d.relacion([cl.der(), sub.izq()], fin="abierta")
    d.guardar(SAL / "teo-flujo-diseno.svg")


# --- Salidas y diseño estructurado ----------------------------------------------

def factura():
    d = Dibujo("Factura: datos de la empresa y del cliente arriba, tres renglones en el medio y los totales abajo")
    w = 620
    d.rect(0, 0, w, 372)
    d.texto(w / 2, 24, "FACTURA", 14, "middle", negrita=True)
    d.texto(w / 2, 44, "Fecha: 06/01/2016     Número: 1/2016", 12, "middle")
    d.linea([(16, 54), (w - 16, 54)])
    r = d.rect(24, 70, 100, 54, SUAVE)
    d.texto(r.cx, r.cy + 6, "LOGO", 17, "middle", negrita=True)
    for x, ls in ((140, ("Encarna Vales García", "Calle Río de Janeiro", "50000 - Zaragoza")), (380, ("CLIENTE", "Flor de Loto Servicios SL", "Calle Kyoto 34", "08021 - Barcelona"))):
        for i, l in enumerate(ls):
            d.texto(x, 82 + i * 17, l, 12, negrita=l.startswith(("Enc", "Flor")))
    xs = (24, 100, 370, 450, 530)
    d.rect(16, 152, w - 32, 22, TINTA)
    for x, t in zip(xs, ("CANTIDAD", "CONCEPTO", "PRECIO", "NETO", "IVA")):
        d.texto(x, 167, t, 11, negrita=True, color="#ffffff")
    for i, f in enumerate((("1,00", "Diseño visual de landing web", "975,00 €", "975,00 €", "21 %"), ("1,00", "Material gráfico y recursos", "100,00 €", "100,00 €", "21 %"),
                           ("1,00", "Formación al equipo de marketing", "940,00 €", "940,00 €", "21 %"))):
        for x, t in zip(xs, f):
            d.texto(x, 193 + i * 21, t, 12)
        d.linea([(16, 200 + i * 21), (w - 16, 200 + i * 21)], color="#c9d2da")
    for i, (a, b) in enumerate((("TOTAL IVA:", "213,15 €"), ("TOTAL RETENCIÓN:", "152,25 €"), ("TOTAL FACTURA:", "1.075,90 €"))):
        d.texto(400, 272 + i * 21, a, 12, negrita=True)
        d.texto(w - 24, 272 + i * 21, b, 12, "end", negrita=i == 2)
    d.linea([(16, 334), (w - 16, 334)])
    d.texto(w / 2, 354, "Muchas gracias por la confianza depositada en nosotros     Página 1 de 1", 11, "middle", color=GRIS)
    d.guardar(SAL / "teo-factura.svg")


def editar():
    d = Dibujo("Diagrama de estructura: Actualizar Archivo llama a Ingresar línea de pantalla, Obtener Campo Editado y Actualizar Registro. "
               "Obtener Campo Editado llama a Formatear Campo y a Editar Campo")
    raiz = caja(d, 300, 0, 150, 44, "Actualizar Archivo")
    a, b, c = caja(d, 20, 170, 130, 44, "Ingresar línea", "de pantalla"), caja(d, 305, 170, 140, 44, "Obtener", "Campo Editado"), caja(d, 620, 170, 140, 44, "Actualizar", "Registro")
    b1, b2 = caja(d, 215, 340, 110, 44, "Formatear", "Campo"), caja(d, 425, 340, 110, 44, "Editar", "Campo")
    c1, c2, c3 = caja(d, 570, 340, 90, 44, "Leer Reg.", "anterior"), caja(d, 678, 340, 90, 44, "Actualizar", "Registro"), caja(d, 786, 340, 90, 44, "Grabar", "Registro")
    for p, hs in ((raiz, (a, b, c)), (b, (b1, b2)), (c, (c1, c2, c3))):
        for i, h in enumerate(hs):
            d.linea([(p.x + p.w * (i + 1) / (len(hs) + 1), p.y + p.h), (h.cx, h.y)])
    cupla(d, 176, 122, 36, -21, "línea", "end", tx=-8, ty=-6)
    cupla(d, 357, 74, 0, 34, "línea", "end", tx=-8, ty=22)
    cupla(d, 392, 108, 0, -34, "campo editado", tx=9, ty=-24)
    cupla(d, 392, 152, 0, -30, "otra línea", tx=9, ty=-8, control=True)
    cupla(d, 520, 74, 40, 22, "campo editado", tx=22, ty=-6)
    cupla(d, 560, 98, 40, 22, "último campo", tx=22, ty=-6, control=True)
    cupla(d, 292, 262, -10, 30, "línea", "end", tx=-14, ty=2)
    cupla(d, 316, 300, 10, -30, "otra línea", tx=-2, ty=26, control=True)
    cupla(d, 434, 252, 18, 32, "campo", tx=16, ty=4)
    cupla(d, 440, 312, -18, -32, "campo correcto", "end", tx=-14, ty=-2, control=True)
    cupla(d, 648, 262, -10, 34, "clave", "end", tx=-12, ty=14)
    cupla(d, 738, 262, 18, 34, "registro", tx=26, ty=12)
    cupla(d, 20, 420, 26, 0, "dato", tx=34, ty=4)
    cupla(d, 110, 420, 26, 0, "control", tx=34, ty=4, control=True)
    d.guardar(SAL / "teo-editar-campo.svg")


# --- UML --------------------------------------------------------------------------

def paquete(d, x, y, w, h, nombre, tam=13, modelo=False):
    tw = ancho(nombre, tam, True) + (38 if modelo else 20)
    d.rect(x, y - 20, tw, 20)
    d.texto(x + 9, y - 5, nombre, tam, negrita=True)
    if modelo:
        d.crudo(f'<path d="M{x + tw - 20} {y - 5} l6 -10 l6 10 Z" fill="none" stroke="{TINTA}" stroke-width="1.2"/>')
    return d.rect(x, y, w, h)


def chico(d, x, y, l1, l2, w=96):
    d.rect(x, y - 10, 34, 10)
    r = d.rect(x, y, w, 40)
    for i, l in enumerate((l1, l2) if l2 else (l1,)):
        d.texto(r.cx, r.cy + 4 + (i - (.5 if l2 else 0)) * 14, l, 12, "middle")
    return r


def capas():
    d = Dibujo("Paquetes con el triángulo de modelo: Presentation Layer y Services Layer importan Business Layer, "
               "que importa Cross Cutting y depende de Data Layer")
    p = paquete(d, 0, 20, 250, 80, "Presentation Layer", modelo=True)
    chico(d, 18, 46, "User", "Interface"), chico(d, 134, 46, "Presentation", "Logic")
    s = paquete(d, 300, 20, 250, 80, "Services Layer", modelo=True)
    chico(d, 318, 46, "Service", "Interfaces"), chico(d, 434, 46, "Message", "Types")
    b = paquete(d, 60, 175, 430, 160, "Business Layer", modelo=True)
    f = chico(d, 227, 198, "Application", "Facade")
    hs = [chico(d, x, 280, "Business", t) for x, t in ((80, "Workflow"), (227, "Components"), (374, "Entities"))]
    da = paquete(d, 150, 400, 250, 80, "Data Layer", modelo=True)
    chico(d, 168, 426, "Data", "Access"), chico(d, 284, 426, "Service", "Agents")
    c = paquete(d, 640, 60, 140, 330, "Cross Cutting", modelo=True)
    chico(d, 662, 100, "Security", None), chico(d, 662, 200, "Operational", "Management"), chico(d, 662, 300, "Communication", None)
    for h in hs:
        d.relacion([f.abajo(.5 if h.cx == f.cx else .2 if h.cx < f.cx else .8), h.arriba()], fin="abierta", guion=True)
    d.relacion([p.abajo(.75), (230, 175)], fin="abierta", guion=True)
    d.relacion([s.abajo(.3), (330, 175)], fin="abierta", guion=True)
    d.texto(280, 142, "«import»", 12, "middle")
    d.relacion([b.der(), (640, b.cy)], fin="abierta", guion=True)
    d.texto(566, b.cy - 9, "«import»", 12, "middle")
    d.relacion([(275, 335), (275, 400)], fin="abierta", guion=True)
    d.guardar(SAL / "teo-capas-paquetes.svg")


def nodo(d, x, y, w, h, titulo, p=14):
    d.crudo(f'<path d="M{x} {y} L{x + p} {y - p} H{x + w + p} V{y + h - p} L{x + w} {y + h} V{y} Z M{x + w} {y} L{x + w + p} {y - p}" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>',
            (x, y - p), (x + w + p, y + h))
    r = d.rect(x, y, w, h)
    d.texto(r.cx, y + 20, titulo, 13, "middle", subrayado=True, negrita=True)
    return r


def artefacto(d, x, y, w, *lineas):
    r = d.rect(x, y, w, 40)
    d.crudo(f'<path d="M{x + w - 15} {y + 5} h6 l4 4 v9 h-10 Z" fill="none" stroke="{TINTA}" stroke-width="1"/>')
    for i, l in enumerate(lineas):
        d.texto(r.cx - 4, r.cy + 5 + (i - (len(lineas) - 1) / 2) * 14, l, 12, "middle", subrayado=True)
    return r


def producto():
    d = Dibujo("Despliegue: Product Server, conectado a Workstation, Database Server y Document Server")
    n = nodo(d, 160, 0, 340, 150, ":Product Server")
    nodo(d, 176, 52, 140, 84, ":Application Server"), nodo(d, 344, 52, 130, 84, ":Rules Engine")
    artefacto(d, 184, 84, 124, ":ProductServer.jar"), artefacto(d, 352, 84, 114, ":Product Rules")
    w = nodo(d, 620, 40, 160, 90, ":Workstation")
    artefacto(d, 630, 74, 140, ":PorductServerUI.exe")
    b = nodo(d, 60, 240, 250, 150, ":Database Server")
    nodo(d, 78, 292, 206, 84, ":RDBMS")
    artefacto(d, 86, 324, 92, ":Product", "Schema"), artefacto(d, 184, 324, 92, ":Policy", "Schema")
    s = nodo(d, 440, 240, 190, 100, ":Document Server")
    artefacto(d, 452, 280, 166, ":Document Management", "System")
    d.linea([(514, 75), (620, 75)])
    d.linea([(240, 150), (190, 226)])
    d.linea([(430, 150), (530, 226)])
    d.guardar(SAL / "teo-despliegue-producto.svg")


def navegabilidad():
    d = Dibujo("Seis asociaciones con distintas marcas de navegabilidad")
    for i, (a, b) in enumerate((("", ""), ("", ">"), ("x", ">"), ("x", ""), ("<", ">"), ("x", "x"))):
        y = 20 + i * 38
        d.texto(0, y + 5, f"({i + 1})", 13, negrita=True)
        x1, x2 = 60, 320
        d.relacion([(x1, y), (x2, y)], fin="abierta" if b == ">" else "", inicio="abierta" if a == "<" else "")
        for m, x in ((a, x1 + 12), (b, x2 - 12)):
            if m == "x":
                d.linea([(x - 7, y - 7), (x + 7, y + 7)], grosor=1.8)
                d.linea([(x - 7, y + 7), (x + 7, y - 7)], grosor=1.8)
    d.guardar(SAL / "teo-navegabilidad.svg")


def pieza():
    d = Dibujo("Tres diagramas: Conjunto compone a Elemento, Conjunto compone a Pieza y Conjunto agrega a Elemento")
    for i, (n, tipo) in enumerate((("Diagrama 1", "rombo-negro"), ("Diagrama 2", "pieza"), ("Diagrama 3", "rombo"))):
        x = i * 300
        e = d.clase(x + 70, 30, "Elemento", w=100, abstracta=True, vacios=True)
        p, c = d.clase(x, 150, "Pieza", w=90, vacios=True), d.clase(x + 150, 150, "Conjunto", w=90, vacios=True)
        d.relacion([p.arriba(), e.abajo(.25)], fin="triangulo")
        d.relacion([c.arriba(.3), e.abajo(.75)], fin="triangulo")
        if tipo == "pieza":
            d.relacion([p.der(), c.izq()], fin="rombo-negro")
        else:
            d.relacion([e.der(), (c.x + c.w - 16, e.cy), (c.x + c.w - 16, c.y)], fin=tipo)
        d.texto(x + 120, 14, n, 13, "middle", negrita=True)
    d.guardar(SAL / "teo-pieza.svg")


def banco():
    d = Dibujo("Asociación calificada entre Bank y Person, con el calificador account #")
    b = d.clase(0, 20, "Bank", w=110, vacios=True)
    q = d.rect(b.x + b.w, b.y + 9, 90, 30)
    d.texto(q.cx, q.cy + 5, "account #", 13, "middle")
    p = d.clase(380, 20, "Person", w=110, vacios=True)
    d.linea([q.der(), (p.x, q.cy)])
    d.texto(q.x + q.w + 9, q.cy - 5, "*", 17)
    d.texto(p.x - 8, q.cy - 7, "0..1", 13, "end")
    d.guardar(SAL / "teo-banco.svg")


def accion():
    d = Dibujo("Asociación de muchos a muchos entre Empresa y Persona, con la clase asociación Acción, que tiene el atributo cantidad")
    e, p = d.clase(0, 0, "Empresa", w=100), d.clase(340, 0, "Persona", w=100)
    a = d.clase(170, 90, "Acción", ["cantidad"], w=100)
    d.linea([e.der(), p.izq()])
    d.linea([(220, e.cy), a.arriba()], guion=True)
    d.texto(108, e.cy - 2, "*", 17)
    d.texto(332, e.cy - 2, "*", 17, "end")
    d.texto(106, e.cy + 17, "participación", 12)
    d.texto(334, e.cy + 17, "propietario", 12, "end")
    d.guardar(SAL / "teo-accion.svg")


def traza():
    d = Dibujo("Clases de diseño, abajo, con flechas de dependencia hacia las clases de análisis de las que salieron, arriba")
    d.texto(-130, 50, "Modelo de análisis", 13, negrita=True)
    d.texto(-130, 256, "Modelo de diseño", 13, negrita=True)
    d.linea([(-130, 148), (900, 148)], color="#9aa5b1", grosor=2)
    ana = {}
    for k, cx, t, tipo in (("i", 160, "Cashier Interface", "b"), ("d", 400, "Dispenser", "b"), ("w", 620, "Withdrawal", "c"), ("a", 810, "Account", "e")):
        d.crudo(f'<circle cx="{cx}" cy="46" r="17" fill="#ffffff" stroke="{TINTA}" stroke-width="1.5"/>', (cx - 17, 29), (cx + 17, 63))
        if tipo == "b":
            d.linea([(cx - 17, 46), (cx - 30, 46)]), d.linea([(cx - 30, 34), (cx - 30, 58)])
        elif tipo == "c":
            d.linea([(cx + 6, 23), (cx - 2, 29), (cx + 6, 35)])
        else:
            d.linea([(cx - 17, 64), (cx + 17, 64)])
        d.texto(cx, 82, t, 13, "middle")
        ana[k] = (cx, 90)
    dis = (("Display", 0, 190, "i", -45), ("Key Pad", 50, 250, "i", -18), ("Card Reader", 120, 310, "i", 8),
           ("Dispenser Sensor", 290, 190, "d", -40), ("Dispenser Feeder", 330, 250, "d", -14), ("Cash Counter", 400, 310, "d", 10),
           ("Withdrawal ", 560, 190, "w", -10), ("Transaction Manager", 600, 310, "w", 14),
           ("Account ", 740, 190, "a", -24), ("Persistent Class", 780, 250, "a", 0), ("Account Manager", 770, 310, "a", 26))
    for t, x, y, k, dx in dis:
        w = ancho(t.strip(), 12) + 22
        cx = x + w / 2
        d.relacion([(cx, y), (ana[k][0] + dx, 92)], fin="abierta", guion=True)
    c = ancho("Client Manager", 12) + 22
    d.relacion([(500, 250), (185, 92)], fin="abierta", guion=True)
    d.relacion([(510, 250), (430, 92)], fin="abierta", guion=True)
    for t, x, y, *_ in (*dis, ("Client Manager", 470, 250)):
        w = ancho(t.strip(), 12) + 22
        r = d.rect(x, y, w, 32)
        d.texto(r.cx, r.cy + 4, t.strip(), 12, "middle")
    d.guardar(SAL / "teo-traza.svg")


def importa():
    d = Dibujo("El paquete P importa al paquete Q. P tiene K público y L privado; Q tiene M público y N privado")
    for x, n, a, b in ((0, "P", "+ K", "– L"), (330, "Q", "+ M", "– N")):
        paquete(d, x, 20, 190, 130, n)
        for y, t in ((40, a), (96, b)):
            r = d.rect(x + 55, y, 80, 32)
            d.texto(r.cx, r.cy + 5, t, 14, "middle", negrita=True)
    d.relacion([(190, 85), (330, 85)], fin="abierta", guion=True)
    d.texto(260, 76, "«import»", 13, "middle")
    d.guardar(SAL / "teo-importa.svg")


if __name__ == "__main__":
    for f in (requisitos, diseno, factura, editar, capas, producto, navegabilidad, pieza, banco, accion, traza, importa):
        f()
