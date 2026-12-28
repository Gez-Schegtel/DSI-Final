"""Ejercicios de patrones de la guía 7 que quedan mejor en grilla: informes, constructora y museo."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def herencia(d, padre, hijos, y):
    """Los hijos cuelgan de una barra horizontal a la altura `y`, que termina en el costado derecho del padre."""
    for h in hijos[:-1]:
        d.linea([(h.cx, h.y), (h.cx, y)])
    ultimo = hijos[-1]
    d.relacion([(ultimo.cx, ultimo.y), (ultimo.cx, y), (padre.x + padre.w, y)], fin="triangulo")


def informes():
    d = Dibujo("Exportación de informes con Abstract Factory: cada columna es una familia (PDF, HTML, Excel) "
               "y cada fábrica crea solo los elementos de su columna")
    cli = d.clase(0, 0, "GeneradorInforme", [], ["+ generar(datos: Datos): Informe"], w=230, estereotipo="Cliente")
    fab = d.clase(0, 118, "FabricaInforme", [], ["/+ crearEncabezado(): Encabezado", "/+ crearTabla(): Tabla",
                                                 "/+ crearGrafico(): Grafico"], w=230, abstracta=True,
                  estereotipo="Fábrica abstracta")
    d.relacion([cli.abajo(), fab.arriba()], fin="abierta")
    d.texto(cli.cx + 8, 96, "- fabrica", 12)
    d.texto(cli.cx - 8, 112, "1", 12, "end")
    familias = ["PDF", "HTML", "Excel"]
    xs = [300, 480, 660]
    fcs = [d.clase(x, 160, f"Fabrica{f}", w=140, estereotipo="Fábrica concreta") for x, f in zip(xs, familias)]
    herencia(d, fab, fcs, 140)
    filas = []
    for i, p in enumerate(("Encabezado", "Tabla", "Grafico")):
        y = 268 + i * 92
        a = d.clase(60, y, p, [], ["/+ dibujar(): void"], w=170, abstracta=True, estereotipo="Producto abstracto")
        cs = [d.clase(x, y + 28, f"{p}{f}", w=140, estereotipo="Producto") for x, f in zip(xs, familias)]
        herencia(d, a, cs, y + 12)
        filas.append(cs)
    for j, f in enumerate(fcs):
        x = xs[j] - 14
        d.linea([(f.x + 12, f.y + f.h), (f.x + 12, 240), (x, 240), (x, filas[-1][j].cy)], guion=True)
        for cs in filas:
            d.relacion([(x, cs[j].cy), (cs[j].x, cs[j].cy)], fin="abierta")
        d.texto(f.x + 20, 236, "«create»", 12)
    d.guardar(SAL / "pat-informes.svg")


def constructora():
    d = Dibujo("Costo de una obra con Composite: materiales, herramientas y mano de obra son hojas; "
               "el proyecto es el compuesto y puede contener otros proyectos")
    ops = ["+ getCosto(): Money", "+ getDuracion(): int"]
    cli = d.clase(120, 20, "UIPresupuesto", estereotipo="Cliente")
    com = d.clase(340, 0, "ElementoObra", ["- nombre: string"], ["/" + o for o in ops], w=190, abstracta=True,
                  estereotipo="Componente")
    hojas = [d.clase(0, 190, "Material", ["- precioUnitario: Money", "- cantidad: decimal"], ops, w=175, estereotipo="Hoja"),
             d.clase(195, 190, "Herramienta", ["- valorDiario: Money", "- dias: int"], ops, w=175, estereotipo="Hoja"),
             d.clase(390, 190, "ManoDeObra", ["- valorHora: Money", "- horas: decimal"], ops, w=175, estereotipo="Hoja")]
    pro = d.clase(585, 190, "Proyecto", [], ["+ agregar(e: ElementoObra): void", "+ quitar(e: ElementoObra): void", *ops],
                  w=235, estereotipo="Compuesto")
    d.relacion([cli.der(), (com.x, cli.cy)], fin="abierta")
    for h in (*hojas, pro):
        d.linea([(h.cx, h.y), (h.cx, 158), (com.cx, 158)])
    d.relacion([(com.cx, 158), com.abajo()], fin="triangulo")
    xr = pro.x + pro.w + 40
    d.relacion([(pro.x + pro.w, pro.y + 60), (xr, pro.y + 60), (xr, com.y + 40), (com.x + com.w, com.y + 40)],
               fin="abierta", inicio="rombo")
    d.texto(com.x + com.w + 16, com.y + 32, "*", 14)
    d.texto(xr - 8, com.y + 60, "- elementos", 13, "end")
    d.texto(pro.x + pro.w + 6, pro.y + 80, "0..1", 13)
    d.nota(585, pro.y + 146, ["getCosto(): suma el getCosto()", "de cada uno de sus elementos"], hacia=(pro.x + 60, pro.y + pro.h))
    d.guardar(SAL / "pat-constructora.svg")


def museo():
    d = Dibujo("Museo digital con Iterator: cada colección crea su propio iterador y los tres módulos "
               "usan solo las dos interfaces")
    y0 = 78
    col = d.clase(0, y0, "Coleccion", [], ["/+ crearIterador(): IteradorObras"], w=225, abstracta=True, estereotipo="Agregado")
    ite = d.clase(0, y0 + 170, "IteradorObras", [], ["/+ primero(): void", "/+ siguiente(): void", "/+ haTerminado(): bool",
                                                "/+ obraActual(): Obra"], w=225, abstracta=True, estereotipo="Iterador")
    clientes = [d.clase(x, 0, n, w=w, estereotipo="Cliente") for x, n, w in ((0, "Catalogo", 90), (105, "RecorridoVirtual", 130), (250, "Estadisticas", 105))]
    d.relacion([(45, 41), (45, col.y)], fin="abierta")
    d.relacion([(170, 41), (170, col.y)], fin="abierta")
    d.relacion([(302, 41), (302, col.y + 18), (col.x + col.w, col.y + 18)], fin="abierta")
    datos = [("Pinturas", "- lista: List<Obra>"), ("Esculturas", "- arbol: Sala"), ("Fotografias", "- mapa: Map<int, List<Obra>>")]
    xs, ws = [300, 480, 660], [150, 150, 200]
    cs = [d.clase(x, y0 + 72, n, [a], ["+ crearIterador()"], w=w, estereotipo="Agregado concreto") for (n, a), x, w in zip(datos, xs, ws)]
    herencia(d, col, cs, y0 + 48)
    its = [d.clase(x, y0 + 228, f"Iterador{n}", ["- posicion"], w=w, estereotipo="Iterador concreto") for (n, _), x, w in zip(datos, xs, ws)]
    herencia(d, ite, its, y0 + 196)
    for c, i in zip(cs, its):
        d.relacion([(c.x + 24, c.y + c.h), (c.x + 24, i.y)], fin="abierta", guion=True)
        d.texto(c.x + 32, c.y + c.h + 16, "«create»", 12)
    d.guardar(SAL / "pat-museo.svg")


if __name__ == "__main__":
    informes()
    constructora()
    museo()
