"""Expensas de las torres CIEL (guía 2, ejercicio 7): diagrama de clases."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

d = Dibujo("Expensas de las torres CIEL: departamentos y cocheras son unidades funcionales, "
           "y cada unidad genera una expensa por mes")
ciel = d.clase(330, 0, "CIEL", ["- nombre: string"],
               ["+ agregarUnidad(u: UnidadFuncional): void", "+ liquidar(periodo: Date): void",
                "+ registrarPago(e: Expensa, fecha: Date): void"], w=300)
torre = d.clase(20, 30, "Torre", ["- letra: char"], w=110)
uni = d.clase(365, 190, "UnidadFuncional", ["- numero: int", "- dimension: decimal"],
              ["/+ getCoeficiente(): decimal", "+ liquidar(periodo: Date): Expensa", "+ getPropietario(): Propietario"], w=230, abstracta=True)
exp = d.clase(730, 50, "Expensa", ["- periodo: Date", "- expensaPura: Money", "- agua: Money", "- gas: Money",
                                   "- fondoReserva: Money", "- fechaVencimiento: Date", "- fechaPago: Date [0..1]", "_- tasasRecargo: decimal[*]"],
              ["+ getIntereses(fecha: Date): Money", "+ getTotal(fecha: Date): Money", "+ pagar(fecha: Date): void"], w=240)
dep = d.clase(0, 400, "Departamento", ["- piso: int", "- numeroDepto: int", "- tieneBalcon: bool", "- tieneBaulera: bool"],
              ["+ getCoeficiente(): decimal"], w=190)
coc = d.clase(215, 400, "Cochera", ["- numeroCochera: int", "- ubicacion: Ubicacion", "- cubierta: bool"],
              ["+ getCoeficiente(): decimal"], w=190)
ubi = d.clase(250, 580, "Ubicacion", ["DELANTERA", "MEDIO", "TRASERA"], w=120, estereotipo="enumeration")
tit = d.clase(450, 400, "Titularidad", ["- fechaAdquisicion: Date"], w=180)
alq = d.clase(680, 400, "Alquiler", ["- fechaInicio: Date", "- asisteAReuniones: bool"], w=175)
pro = d.clase(485, 540, "Propietario", w=110)
inq = d.clase(712, 540, "Inquilino", w=110)
per = d.clase(560, 640, "Persona", ["- nombre: string", "- apellido: string", "- telefonoFijo: string", "- celular: string"],
              w=180, abstracta=True)


def ex(x, y, s, ancla="start"):
    d.texto(x, y, s, 13, ancla)


d.relacion([(ciel.x, torre.cy), (torre.x + torre.w, torre.cy)], inicio="rombo-negro", fin="abierta")
ex(ciel.x - 22, torre.cy - 7, "1", "end"); ex(torre.x + torre.w + 14, torre.cy - 7, "3")
d.relacion([ciel.abajo(), (ciel.cx, uni.y)], inicio="rombo-negro", fin="abierta")
ex(ciel.cx + 9, ciel.y + ciel.h + 16, "1"); ex(ciel.cx + 9, uni.y - 13, "*")
d.relacion([(dep.x + 60, dep.y), (dep.x + 60, torre.y + torre.h)], fin="abierta")
ex(dep.x + 68, dep.y - 8, "*"); ex(dep.x + 68, torre.y + torre.h + 24, "1"); ex(dep.x + 68, 230, "está en")
# generalización
for c in (dep, coc):
    x = c.cx + (30 if c is dep else 0)
    d.linea([(x, c.y), (x, 350), (430, 350)])
d.relacion([(430, 350), (430, uni.y + uni.h)], fin="triangulo")
# partes de la unidad
d.relacion([(uni.x + uni.w, 250), (exp.x, 250)], inicio="rombo-negro", fin="abierta")
ex(uni.x + uni.w + 22, 243, "1"); ex(exp.x - 14, 243, "*", "end"); d.texto((uni.x + uni.w + exp.x) / 2, 268, "genera", 13, "middle")
d.relacion([(540, uni.y + uni.h), (540, tit.y)], inicio="rombo-negro", fin="abierta")
ex(548, uni.y + uni.h + 17, "1"); ex(548, tit.y - 13, "1")
d.relacion([(575, uni.y + uni.h), (575, 350), (alq.cx, 350), (alq.cx, alq.y)], inicio="rombo-negro", fin="abierta")
ex(583, uni.y + uni.h + 17, "1"); ex(alq.cx + 8, alq.y - 13, "0..1")
for a, b in ((tit, pro), (alq, inq)):
    d.relacion([(b.cx, a.y + a.h), b.arriba()], fin="abierta")
    ex(b.cx + 8, a.y + a.h + 16, "*"); ex(b.cx + 8, b.y - 13, "1")
for h, x in ((pro, 610), (inq, 690)):
    d.relacion([h.abajo(), (h.cx, 604), (x, 604), (x, per.y)], fin="triangulo")
d.relacion([coc.abajo(), (coc.cx, ubi.y)], fin="abierta", guion=True)
# la clase principal administra a las personas
d.relacion([(ciel.x + ciel.w, 30), (1000, 30), (1000, per.cy), (per.x + per.w, per.cy)], inicio="rombo-negro", fin="abierta")
ex(ciel.x + ciel.w + 24, 23, "1"); ex(per.x + per.w + 15, per.cy - 7, "*")
d.guardar(AQUI.parent / "g2-ciel.svg")
