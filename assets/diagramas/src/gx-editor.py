"""Diagrama de clases del editor gráfico: un grupo es un objeto representable y contiene objetos representables (Composite)."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402


def editor():
    d = Dibujo("Editor gráfico: un documento tiene hojas y cada hoja, objetos representables. Texto, objeto geométrico y grupo heredan de objeto representable, "
               "y el grupo contiene dos o más objetos representables")
    doc = d.clase(0, 0, "Documento", ["- nombre: string", "- ubicacion: string"], ["+ agregarHoja(h)", "+ quitarHoja(h)"], w=140)
    hoja = d.clase(220, 0, "Hoja", ["- tamanio: Tamanio"], ["+ agregar(o)", "+ quitar(o)", "+ dibujar()"], w=140)
    obj = d.clase(440, 0, "ObjetoRepresentable", ["# posicion: Punto", "# tamanio: Tamanio"], ["+ mover(p: Punto)", "/+ dibujar()"], w=170, abstracta=True)
    y = 200
    tex = d.clase(220, y, "Texto", ["- contenido: string", "- formato: Formato"], ["+ dibujar()"], w=150)
    geo = d.clase(440, y, "ObjetoGeometrico", ["# color: Color"], ["+ cambiarColor(c)"], w=170, abstracta=True)
    gru = d.clase(680, y, "Grupo", [], ["+ agregar(o)", "+ desagrupar()", "+ mover(p: Punto)", "+ dibujar()"], w=150)

    def compone(a, b, uno, muchos):
        yy = 46
        d.relacion([(a.x + a.w, yy), (b.x, yy)], inicio="rombo-negro")
        d.texto(a.x + a.w + 22, yy - 6, uno, 12)
        d.texto(b.x - 5, yy - 6, muchos, 12, "end")

    compone(doc, hoja, "1", "1..*")
    compone(hoja, obj, "1", "*")
    # herencia: un solo triángulo y un peine
    codo = y - 30
    d.relacion([(obj.cx, codo), obj.abajo()], fin="triangulo")
    d.linea([(tex.cx, codo), (gru.cx, codo)])
    for c in (tex, geo, gru):
        d.linea([(c.cx, codo), (c.cx, c.y)])
    # agregación: sale del grupo por la derecha y vuelve al objeto representable
    dx, ya = gru.x + gru.w + 46, 46
    yg = gru.y + 60
    d.relacion([(gru.x + gru.w, yg), (dx, yg), (dx, ya), (obj.x + obj.w, ya)], inicio="rombo", fin="abierta")
    d.texto(gru.x + gru.w + 20, yg - 7, "0..1", 12)
    d.texto(obj.x + obj.w + 12, ya - 7, "2..*", 12)
    d.texto((obj.x + obj.w + dx) / 2 + 10, ya - 7, "contiene", 12, "middle")
    # figuras
    y3 = gru.y + gru.h + 52  # abajo de todo, para que el peine no cruce al grupo
    nombres, w, sep = ("Circulo", "Elipse", "Rectangulo", "Linea", "Cuadrado"), 92, 16
    x0 = geo.cx - (len(nombres) * w + (len(nombres) - 1) * sep) / 2
    cajas = [d.clase(x0 + i * (w + sep), y3, n, w=w) for i, n in enumerate(nombres)]
    codo = y3 - 26
    d.relacion([(geo.cx, codo), geo.abajo()], fin="triangulo")
    d.linea([(cajas[0].cx, codo), (cajas[-1].cx, codo)])
    for c in cajas:
        d.linea([(c.cx, codo), (c.cx, c.y)])
    d.guardar(AQUI.parent / "gx-editor.svg")


if __name__ == "__main__":
    editor()
