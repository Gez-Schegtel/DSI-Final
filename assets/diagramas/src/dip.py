"""Inversión de dependencias: antes y después, con el interruptor y la bombilla."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def dip():
    d = Dibujo("Inversión de dependencias. Antes, Interruptor depende de Bombilla. Después, Interruptor depende de la interfaz Encendible, "
               "que implementan Bombilla y Motor")
    d.texto(0, 0, "Antes", 15, negrita=True)
    d.texto(0, 19, "El alto nivel depende del detalle", 12)
    a = d.clase(20, 38, "Interruptor", ("- bombilla: Bombilla",), ("+ presionar()",), w=170)
    b = d.clase(20, 206, "Bombilla", (), ("+ encender()", "+ apagar()"), w=170)
    d.relacion([(a.cx, a.y + a.h), (b.cx, b.y)], fin="abierta")
    ox = 300
    d.linea([(ox - 48, -10), (ox - 48, 290)], color="#c3ccd4")
    d.texto(ox, 0, "Después", 15, negrita=True)
    d.texto(ox, 19, "Los dos dependen de una abstracción", 12)
    i = d.clase(ox, 38, "Interruptor", ("- dispositivo: Encendible",), ("+ presionar()",), w=190)
    e = d.clase(ox + 270, 38, "Encendible", (), ("+ encender()", "+ apagar()"), estereotipo="interface", w=170)
    d.relacion([(i.x + i.w, i.y + 46), (e.x, i.y + 46)], fin="abierta")
    c1 = d.clase(ox + 190, 220, "Bombilla", (), ("+ encender()", "+ apagar()"), w=140)
    c2 = d.clase(ox + 380, 220, "Motor", (), ("+ encender()", "+ apagar()"), w=140)
    yb = 184
    d.relacion([(e.cx, yb), (e.cx, e.y + e.h)], fin="triangulo", guion=True)
    d.linea([(c1.cx, c1.y), (c1.cx, yb), (c2.cx, yb), (c2.cx, c2.y)], guion=True)
    d.guardar(SAL / "dip.svg")


if __name__ == "__main__":
    dip()
