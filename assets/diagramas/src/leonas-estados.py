"""Leonas del Sur: máquina de estados de la Inscripción, con un estado compuesto."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, ancho  # noqa: E402

SAL = AQUI.parent


def estado(d, x, y, nombre, interna=None, w=None, h=38):
    """Estado simple: esquinas redondeadas. `interna` agrega el compartimiento de transiciones internas."""
    w = w or max(ancho(nombre, 14, True), ancho(interna or "", 12.5)) + 26
    h = 58 if interna else h
    c = d.rect(x, y, w, h, radio=14)
    d.texto(c.cx, y + (21 if interna else h / 2 + 5), nombre, 14, "middle", negrita=True)
    if interna:
        d.linea([(x, y + 31), (x + w, y + 31)])
        d.texto(x + 13, y + 48, interna, 12.5)
    return c


def inicial(d, x, y):
    d.crudo(f'<circle cx="{x}" cy="{y}" r="8" fill="{TINTA}"/>', (x - 8, y - 8), (x + 8, y + 8))


def final(d, x, y):
    d.crudo(f'<circle cx="{x}" cy="{y}" r="10" fill="#ffffff" stroke="{TINTA}" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="5.5" fill="{TINTA}"/>',
            (x - 10, y - 10), (x + 10, y + 10))


def inscripcion():
    d = Dibujo("Máquina de estados de la Inscripción: En trámite es un estado compuesto con Borrador, En revisión y Observada. "
               "Desde cualquiera se puede desistir. Termina Aprobada, Desistida o Vencida")
    t = d.rect(96, 0, 560, 262, radio=18)
    d.texto(t.cx, 21, "En trámite", 14, "middle", negrita=True)
    d.linea([(t.x, 32), (t.x + t.w, 32)])
    inicial(d, 8, 101)
    d.relacion([(16, 101), (t.x, 101)], fin="abierta")
    d.texto(52, 94, "iniciar", 13, "middle")
    inicial(d, 122, 101)
    b = estado(d, 160, 72, "Borrador", "modificar datos / guardar")
    r = estado(d, 486, 78, "En revisión", h=46, w=130)
    o = estado(d, 456, 186, "Observada", "corregir datos / guardar")
    d.relacion([(130, 101), (b.x, 101)], fin="abierta")
    d.relacion([(b.x + b.w, 101), (r.x, 101)], fin="abierta")
    d.texto((b.x + b.w + r.x) / 2, 94, "enviar [completa]", 13, "middle")
    d.relacion([(r.x + 88, r.y + r.h), (r.x + 88, o.y)], fin="abierta")
    d.texto(r.x + 96, 160, "observar", 13)
    d.relacion([(r.x + 34, o.y), (r.x + 34, r.y + r.h)], fin="abierta")
    d.texto(r.x + 26, 160, "volver a presentar", 13, "end")
    # salidas
    a = estado(d, 868, 78, "Aprobada", h=46)
    d.relacion([(r.x + r.w, 101), (a.x, 101)], fin="abierta")
    d.texto((t.x + t.w + a.x) / 2, 94, "aprobar / habilitar jugadora", 13, "middle")
    v = estado(d, 330, 314, "Vencida", h=46, w=110)
    d.relacion([(b.x + 126, b.y + b.h), (b.x + 126, v.cy), (v.x, v.cy)], fin="abierta")
    d.texto(b.x + 134, 206, "after(plazo)", 13)
    d.relacion([(o.cx, o.y + o.h), (o.cx, v.cy), (v.x + v.w, v.cy)], fin="abierta")
    d.texto(o.cx + 8, 284, "after(plazo)", 13)
    de = estado(d, 110, 314, "Desistida", h=46)
    d.relacion([(de.cx, t.y + t.h), (de.cx, de.y)], fin="abierta")
    d.texto(de.cx + 8, 294, "desistir", 13)
    for c, dx in ((a, 0), (v, 0), (de, 0)):
        final(d, c.cx, c.y + c.h + 44)
        d.relacion([(c.cx, c.y + c.h), (c.cx, c.y + c.h + 34)], fin="abierta")
    d.guardar(SAL / "leonas-estados.svg")


if __name__ == "__main__":
    inscripcion()
