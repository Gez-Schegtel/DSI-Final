"""Las dos formas de partir un sistema en subsistemas: capas (corte horizontal) y particiones (corte vertical)."""
from pathlib import Path

from arquitectura import caja, rotulo
from uml import Dibujo, TINTA, SUAVE

SAL = Path(__file__).resolve().parent.parent
CAPAS = ("Presentación", "Lógica", "Datos")
PARTES = ("Préstamos", "Catálogo", "Compras")
MARCADO = "#c9dcef"


def cortes():
    d = Dibujo("Tres paneles con el mismo sistema de una biblioteca. Corte horizontal: tres capas apiladas, presentación, lógica y datos, "
               "y cada una usa a la de abajo. Corte vertical: tres particiones, préstamos, catálogo y compras, y cada una atraviesa las capas. "
               "Los dos cortes juntos: una grilla de nueve celdas, donde está marcada la lógica de préstamos")
    w, h, sep = 212, 156, 40
    # Horizontal: capas
    x = 0
    d.texto(x + w / 2, 0, "Horizontal: capas", 14, "middle", negrita=True)
    rotulo(d, x + w / 2, 18, "cada una usa a la de abajo", "middle")
    alto = 40
    cajas = [caja(d, x, 34 + i * (alto + 18), w, alto, c, relleno=SUAVE) for i, c in enumerate(CAPAS)]
    for a, b in zip(cajas, cajas[1:]):
        d.relacion([a.abajo(), b.arriba()], fin="abierta", guion=True)
    # Vertical: particiones
    x = w + sep
    d.texto(x + w / 2, 0, "Vertical: particiones", 14, "middle", negrita=True)
    rotulo(d, x + w / 2, 18, "cada una atraviesa las capas", "middle")
    ancho = (w - 2 * 9) / 3
    for i, p in enumerate(PARTES):
        cx = x + i * (ancho + 9)
        d.rect(cx, 34, ancho, h, SUAVE, radio=4)
        d.texto(cx + ancho / 2, 34 + h / 2 + 4, p, 11, "middle")
    for k in (1, 2):
        d.linea([(x, 34 + h * k / 3), (x + w, 34 + h * k / 3)], guion=True, color="#8896a3", grosor=1)
    # Los dos: la grilla
    x = 2 * (w + sep) + 78
    d.texto(x + w / 2, 0, "Los dos juntos", 14, "middle", negrita=True)
    for j, p in enumerate(PARTES):
        d.texto(x + w * (j + 0.5) / 3, 26, p, 11, "middle")
    for i, c in enumerate(CAPAS):
        d.texto(x - 8, 34 + h * (i + 0.5) / 3 + 4, c, 11, "end")
        for j in range(3):
            d.rect(x + w * j / 3, 34 + h * i / 3, w / 3, h / 3, MARCADO if (i, j) == (1, 0) else "#ffffff")
    d.texto(x + w / 6, 34 + h / 2 - 2, "lógica de", 10.5, "middle")
    d.texto(x + w / 6, 34 + h / 2 + 11, "préstamos", 10.5, "middle")
    d.guardar(SAL / "subsistemas.svg")


if __name__ == "__main__":
    cortes()
