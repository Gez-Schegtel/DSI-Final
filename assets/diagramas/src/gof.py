"""Patrones GoF que quedan mejor con posiciones a mano: Composite, Abstract Factory, Facade."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def composite():
    d = Dibujo("Estructura de Composite: Cliente usa Componente; Hoja y Compuesto heredan de Componente; "
               "Compuesto agrega muchos Componentes y delega en ellos")
    cli = d.clase(0, 24, "Cliente")
    com = d.clase(170, 0, "Componente", [], ["/+ operacion(): void", "+ agregar(c: Componente): void",
                                              "+ quitar(c: Componente): void", "+ getHijo(i: int): Componente"],
                  abstracta=True)
    hoja = d.clase(120, 190, "Hoja", [], ["+ operacion(): void"])
    comp = d.clase(310, 190, "Compuesto", [], ["+ operacion(): void", "+ agregar(c: Componente): void",
                                               "+ quitar(c: Componente): void", "+ getHijo(i: int): Componente"])
    d.relacion([cli.der(), (com.x, cli.cy)], fin="abierta")
    x = com.x + com.w * 0.32
    d.relacion([(hoja.cx, hoja.y), (hoja.cx, 158), (x, 158), (x, com.y + com.h)], fin="triangulo")
    x2 = com.x + com.w * 0.72
    d.relacion([(comp.x + 40, comp.y), (comp.x + 40, 158), (x2, 158), (x2, com.y + com.h)], fin="triangulo")
    xr = comp.x + comp.w + 60
    d.relacion([(comp.x + comp.w, comp.y + 40), (xr, comp.y + 40), (xr, com.y + 40), (com.x + com.w, com.y + 40)],
               fin="abierta", inicio="rombo")
    d.texto(com.x + com.w + 16, com.y + 32, "0..*", 13)
    d.texto(xr - 8, com.y + 60, "- hijos", 13, "end")
    d.texto(comp.x + comp.w + 22, comp.y + 58, "1", 13)
    d.nota(96, comp.y + 88, ["para cada hijo en hijos:", "    hijo.operacion();"],
           hacia=(comp.x, comp.y + 54))
    d.guardar(SAL / "gof-composite.svg")


def abstract_factory():
    d = Dibujo("Estructura de Abstract Factory: el cliente conoce la fábrica abstracta y los productos abstractos; "
               "cada fábrica concreta crea los productos de una familia")
    cli = d.clase(330, 0, "Cliente")
    fab = d.clase(0, 70, "FabricaAbstracta", [], ["/+ crearProductoA(): ProductoA", "/+ crearProductoB(): ProductoB"],
                  abstracta=True)
    f1 = d.clase(-125, 235, "Fabrica1", [], ["+ crearProductoA(): ProductoA", "+ crearProductoB(): ProductoB"])
    f2 = d.clase(125, 235, "Fabrica2", [], ["+ crearProductoA(): ProductoA", "+ crearProductoB(): ProductoB"])
    pa = d.clase(520, 70, "ProductoA", abstracta=True, w=100)
    a1 = d.clase(450, 175, "ProductoA1", w=100)
    a2 = d.clase(590, 175, "ProductoA2", w=100)
    pb = d.clase(520, 290, "ProductoB", abstracta=True, w=100)
    b1 = d.clase(450, 395, "ProductoB1", w=100)
    b2 = d.clase(590, 395, "ProductoB2", w=100)
    # cliente
    d.relacion([cli.izq(), (fab.cx, cli.cy), (fab.cx, fab.y)], fin="abierta")
    d.relacion([cli.der(), (pa.cx, cli.cy), (pa.cx, pa.y)], fin="abierta")
    d.relacion([(cli.cx, cli.y + cli.h), (cli.cx, pb.cy), pb.izq()], fin="abierta")
    # herencias
    for hijo, t in ((f1, 0.35), (f2, 0.65)):
        x = fab.x + fab.w * t
        d.relacion([(hijo.cx, hijo.y), (hijo.cx, 195), (x, 195), (x, fab.y + fab.h)], fin="triangulo")
    for padre, h1, h2, ym in ((pa, a1, a2, 140), (pb, b1, b2, 360)):
        for h, t in ((h1, 0.3), (h2, 0.7)):
            x = padre.x + padre.w * t
            d.relacion([(h.cx, h.y), (h.cx, ym), (x, ym), (x, padre.y + padre.h)], fin="triangulo")
    # dependencias de creación
    d.relacion([(f1.x + 60, f1.y + f1.h), (f1.x + 60, 455), (b1.cx, 455), b1.abajo()], fin="abierta", guion=True)
    d.relacion([(f1.x + 140, f1.y + f1.h), (f1.x + 140, 338), (a1.x - 26, 338), (a1.x - 26, a1.cy), a1.izq()],
               fin="abierta", guion=True)
    d.relacion([(f2.x + 60, f2.y + f2.h), (f2.x + 60, 480), (b2.cx, 480), b2.abajo()], fin="abierta", guion=True)
    d.relacion([(f2.x + f2.w, f2.y + 20), (a2.cx, f2.y + 20), a2.abajo()], fin="abierta", guion=True)
    d.texto(f2.x + 72, 474, "«create»", 12)
    d.texto(f1.x + 72, 449, "«create»", 12)
    d.guardar(SAL / "gof-abstract-factory.svg")


def facade():
    d = Dibujo("Estructura de Facade: los clientes usan la fachada, que delega en las clases del subsistema")
    d.rect(0, 175, 470, 150, "#f7f9fb")
    d.rect(0, 153, 110, 22, "#f7f9fb")
    d.texto(12, 169, "Subsistema", 13, negrita=True)
    c1 = d.clase(120, 0, "Cliente1")
    c2 = d.clase(270, 0, "Cliente2")
    f = d.clase(150, 75, "Fachada", [], ["+ operacionSencilla(): void"])
    a = d.clase(20, 215, "ClaseA", w=90)
    b = d.clase(133, 215, "ClaseB", w=90)
    c = d.clase(246, 215, "ClaseC", w=90)
    e = d.clase(360, 215, "ClaseD", w=90)
    d.relacion([c1.abajo(), (c1.cx, 52), (f.cx - 25, 52), (f.cx - 25, f.y)], fin="abierta")
    d.relacion([c2.abajo(), (c2.cx, 52), (f.cx + 25, 52), (f.cx + 25, f.y)], fin="abierta")
    for k, t in ((a, 0.2), (b, 0.4), (c, 0.6), (e, 0.8)):
        x = f.x + f.w * t
        ym = 186 if k in (a, e) else 200
        d.relacion([(x, f.y + f.h), (x, ym), (k.cx, ym), k.arriba()], fin="abierta")
    d.relacion([a.abajo(), (a.cx, 285), (b.cx, 285), b.abajo()], fin="abierta")
    d.relacion([c.abajo(), (c.cx, 285), (e.cx, 285), e.abajo()], fin="abierta")
    d.guardar(SAL / "gof-facade.svg")


if __name__ == "__main__":
    composite()
    abstract_factory()
    facade()
