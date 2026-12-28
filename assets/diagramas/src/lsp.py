"""Sustitución de Liskov: la herencia que la viola y la que la cumple."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def lsp():
    d = Dibujo("Sustitución de Liskov. A la izquierda, Cuadrado hereda de Rectangulo y cambia los dos lados a la vez: viola el principio. "
               "A la derecha, las dos heredan de la clase abstracta Figura y lo cumplen")
    d.texto(0, 0, "Lo viola", 15, negrita=True)
    d.texto(0, 19, "El hijo no se comporta como el padre", 12)
    r = d.clase(20, 38, "Rectangulo", ("- ancho: int", "- alto: int"), ("+ setAncho(a)", "+ setAlto(b)", "+ area(): int"), w=170)
    c = d.clase(20, 232, "Cuadrado", (), ("+ setAncho(a)", "+ setAlto(b)"), w=170)
    d.relacion([(c.cx, c.y), (r.cx, r.y + r.h)], fin="triangulo")
    d.nota(20, 338, ("setAncho(5); setAlto(4);", "area() da 20 con Rectangulo", "y 16 con Cuadrado"))
    ox = 330
    d.linea([(ox - 54, -10), (ox - 54, 404)], color="#c3ccd4")
    d.texto(ox, 0, "Lo cumple", 15, negrita=True)
    d.texto(ox, 19, "Las dos son hijas de una abstracción", 12)
    f = d.clase(ox + 100, 38, "Figura", (), ("/+ area(): int",), w=160, abstracta=True)
    a = d.clase(ox, 192, "Rectangulo", ("- ancho: int", "- alto: int"), ("+ area(): int",), w=160)
    b = d.clase(ox + 200, 192, "Cuadrado", ("- lado: int",), ("+ area(): int",), w=160)
    yb = 150
    d.relacion([(f.cx, yb), (f.cx, f.y + f.h)], fin="triangulo")
    d.linea([(a.cx, a.y), (a.cx, yb), (b.cx, yb), (b.cx, b.y)])
    d.nota(ox, 338, ("Figura f = new Cuadrado(4);", "f.area() da 16, y con cualquier figura", "el resultado es el que se espera"))
    d.guardar(SAL / "lsp.svg")


if __name__ == "__main__":
    lsp()
