"""Layout de un informe y su diagrama de Warnier-Orr, con la notación de la cátedra."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, ancho  # noqa: E402

SAL = AQUI.parent
RENGLON = 21


def _alto(n):
    return max(1.7 if n[1] and n[2] else 1, sum(_alto(h) for h in n[2])) if n[2] else 1


def _dibujar(d, x, y, n):
    """n = (texto, multiplicidad, hijos). Devuelve el centro vertical del nodo."""
    texto, mult, hijos = n
    alto = _alto(n) * RENGLON
    cy = y + alto / 2
    if not hijos:
        d.texto(x, cy + 4, f"{texto} ({mult})" if mult else texto, 12)
        return cy
    w = max(ancho(t, 12, True) for t in texto.split("\n"))
    ls = texto.split("\n") + ([f"({mult})"] if mult else [])
    for i, l in enumerate(ls):
        d.texto(x, cy + 4 - 7.5 * (len(ls) - 1) + 15 * i, l, 12, negrita=not l.startswith("("))
    bx = x + max(w, ancho(f"({mult})", 12) if mult else 0) + 12
    d.crudo(f'<path d="M{bx + 8} {y + 3} H{bx + 3} V{y + alto - 3} H{bx + 8} M{bx + 3} {cy} H{bx - 3}" fill="none" stroke="{TINTA}" stroke-width="1.5"/>',
            (bx - 3, y + 3), (bx + 8, y + alto - 3))
    yy = y
    for h in hijos:
        _dibujar(d, bx + 14, yy, h)
        yy += _alto(h) * RENGLON
    return cy


def hoja(t, m="1 vez"):
    return (t, m, [])


def warnier():
    d = Dibujo("Warnier-Orr del informe de préstamos vencidos: cabecera, cuerpo y pie; el cuerpo tiene páginas, cada página repite carreras "
               "y cada carrera tiene cabecera de corte, préstamos y pie de corte con subtotal")
    prestamos = ("Préstamo", "k veces", [hoja("Legajo"), hoja("Apellido y nombre"), hoja("Título"), hoja("Días de atraso")])
    carrera = ("Carrera", "m veces", [
        ("Cabecera", "1 vez", [hoja("Nombre de la carrera")]),
        ("Cuerpo", "1 vez", [prestamos]),
        ("Pie", "1 vez", [hoja("Subtotal")]),
    ])
    pagina = ("Página", "n veces", [
        ("Cabecera", "1 vez", [hoja("Nro. de página"), hoja("Total de páginas")]),
        ("Cuerpo", "1 vez", [carrera]),
    ])
    raiz = ("Informe de\npréstamos\nvencidos", "", [
        ("Cabecera", "1 vez", [hoja("Mes"), hoja("Año"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [pagina]),
        ("Pie", "1 vez", [hoja("Total general")]),
    ])
    _dibujar(d, 0, 0, raiz)
    d.guardar(SAL / "warnier.svg")


def cubeta(d, x, y, w, etiqueta=None):
    d.crudo(f'<path d="M{x} {y - 9} V{y} H{x + w} V{y - 9}" fill="none" stroke="{TINTA}" stroke-width="1.2"/>', (x, y - 9), (x + w, y))
    if etiqueta:
        d.texto(x + w / 2, y - 3, etiqueta, 11, "middle")


def layout():
    d = Dibujo("Layout del informe de préstamos vencidos: título con mes y año, número de página, columnas legajo, apellido y nombre, título y días de atraso, "
               "con corte de control por carrera, subtotal y total general")
    d.rect(0, 0, 520, 400)
    d.rect(16, 14, 76, 36)
    d.texto(54, 30, "Logo de la", 11, "middle")
    d.texto(54, 43, "biblioteca", 11, "middle")
    d.texto(362, 30, "Página", 11)
    cubeta(d, 402, 32, 34)
    d.texto(441, 30, "de", 11)
    cubeta(d, 460, 32, 34)
    d.texto(144, 78, "Préstamos vencidos de", 13, negrita=True)
    cubeta(d, 296, 80, 50, "mes")
    d.texto(352, 78, "de", 13, negrita=True)
    cubeta(d, 374, 80, 50, "año")
    d.texto(362, 52, "Emitido el", 11)
    cubeta(d, 420, 54, 74)
    d.linea([(12, 94), (508, 94)], grosor=2)
    col = [(16, 74, "Legajo"), (96, 152, "Apellido y nombre"), (254, 150, "Título"), (410, 90, "Días de atraso")]

    def bloque(y):
        d.texto(16, y, "Carrera:", 12, negrita=True)
        cubeta(d, 70, y + 3, 190)
        for x, w, t in col:
            d.texto(x + w / 2, y + 22, t, 11, "middle", negrita=True)
            cubeta(d, x, y + 42, w)
            d.texto(x + w / 2, y + 58, "…", 12, "middle")
            cubeta(d, x, y + 78, w)
        d.texto(402, y + 100, "Subtotal", 11, "end", negrita=True)
        cubeta(d, 410, y + 102, 90)

    bloque(114)
    d.linea([(12, 226), (508, 226)], guion=True)
    bloque(246)
    d.linea([(12, 360), (508, 360)], grosor=2)
    d.texto(402, 384, "Total general", 12, "end", negrita=True)
    cubeta(d, 410, 387, 90)
    d.guardar(SAL / "layout.svg")


def leonas():
    d = Dibujo("Warnier-Orr del listado de jugadoras por categoría: el corte de control es la categoría, con cabecera, una línea por jugadora y un total")
    linea = ("Línea jugadora", "L veces", [hoja("Nombre y apellido"), hoja("Fecha de nacimiento"), hoja("Nombre y apellido del tutor")])
    corte = ("Corte por\ncategoría", "c veces", [
        ("Cabecera", "1 vez", [hoja("Categoría")]),
        ("Cuerpo", "1 vez", [linea]),
        ("Pie", "1 vez", [hoja("Total de la categoría")]),
    ])
    pagina = ("Página", "p veces", [("Cuerpo", "1 vez", [corte]), ("Pie", "1 vez", [hoja("Nro. de página"), hoja("Total de páginas")])])
    raiz = ("Jugadoras\ndel año", "", [
        ("Cabecera", "1 vez", [hoja("Fecha de impresión"), hoja("Año")]),
        ("Cuerpo", "1 vez", [pagina]),
        ("Pie", "1 vez", [hoja("Total de jugadoras")]),
    ])
    _dibujar(d, 0, 0, raiz)
    d.guardar(SAL / "leonas-warnier.svg")


if __name__ == "__main__":
    warnier()
    layout()
    leonas()
