"""Tarjetas CRC."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE, ancho  # noqa: E402

SAL = AQUI.parent


def partir(texto, maximo, tam=13):
    lineas, actual = [], ""
    for p in texto.split():
        prueba = (actual + " " + p).strip()
        if ancho(prueba, tam) > maximo and actual:
            lineas.append(actual)
            actual = p
        else:
            actual = prueba
    return lineas + [actual]


def tarjeta(d, x, y, clase, filas, proposito=None, estereotipo=None, w=460, izq=280):
    """Dibuja una tarjeta CRC y devuelve su alto."""
    cab = 34 + (17 * len(partir("Propósito: " + proposito, w - 24, 12)) + 4 if proposito else 0)
    preparadas = []
    for r, c in filas:
        a, b = partir(r, izq - 24), partir(c or "—", w - izq - 24)
        preparadas.append((a, b, 17 * max(len(a), len(b)) + 9))
    alto = cab + 26 + sum(q[2] for q in preparadas) + 6
    d.rect(x, y, w, alto, radio=5)
    d.rect(x, y, w, cab, SUAVE, radio=5)
    d.texto(x + 12, y + 23, clase, 15, negrita=True)
    if estereotipo:
        d.texto(x + w - 12, y + 23, estereotipo, 12, "end", cursiva=True)
    if proposito:
        for i, l in enumerate(partir("Propósito: " + proposito, w - 24, 12)):
            d.texto(x + 12, y + 41 + 17 * i, l, 12)
    yy = y + cab
    d.linea([(x, yy), (x + w, yy)])
    d.texto(x + 12, yy + 18, "Responsabilidades", 12, negrita=True)
    d.texto(x + izq + 12, yy + 18, "Colaboraciones", 12, negrita=True)
    d.linea([(x, yy + 26), (x + w, yy + 26)])
    d.linea([(x + izq, yy), (x + izq, y + alto)])
    yy += 26
    for n, (a, b, h) in enumerate(preparadas):
        for i, l in enumerate(a):
            d.texto(x + 12, yy + 18 + 17 * i, l, 13)
        for i, l in enumerate(b):
            d.texto(x + izq + 12, yy + 18 + 17 * i, l, 13)
        yy += h
        if n < len(preparadas) - 1:
            d.linea([(x, yy), (x + w, yy)], color="#c9d2da")
    return alto


if __name__ == "__main__":
    d = Dibujo("Tarjeta CRC de la clase Préstamo, con su propósito, cuatro responsabilidades y las clases con las que colabora")
    tarjeta(d, 0, 0, "Préstamo", [
        ("Conocer la fecha en que se retiró y la fecha en que vence", ""),
        ("Calcular la fecha de vencimiento", "Ejemplar"),
        ("Saber si está vencido", ""),
        ("Registrar cada renovación", "Renovación"),
    ], proposito="representa el retiro de un ejemplar por parte de un estudiante", estereotipo="information holder")
    d.guardar(SAL / "crc.svg")
