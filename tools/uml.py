"""Mini biblioteca para dibujar diagramas UML en SVG con posiciones exactas.

PlantUML alcanza para la mayoría de los diagramas. Esto se usa cuando hace falta
controlar el trazo (líneas rectas, calificadores, jorobas del PUDS, Warnier, etc.).
"""
from __future__ import annotations
import math
from xml.sax.saxutils import escape

try:
    from PIL import ImageFont
except ImportError:  # sin Pillow se estima el ancho
    ImageFont = None

TINTA = "#1f2933"
NOTA = "#fff7d6"
NOTA_BORDE = "#8a7a3a"
SUAVE = "#e8edf2"
FUENTE = "'Liberation Sans', Arial, Helvetica, sans-serif"
_RUTAS = {
    (False, False): "LiberationSans-Regular.ttf",
    (True, False): "LiberationSans-Bold.ttf",
    (False, True): "LiberationSans-Italic.ttf",
    (True, True): "LiberationSans-BoldItalic.ttf",
}
_cache: dict = {}


def ancho(texto: str, tam: float = 13, negrita=False, cursiva=False) -> float:
    if ImageFont is not None:
        clave = (negrita, cursiva, tam)
        if clave not in _cache:
            for base in ("/usr/share/fonts/truetype/liberation/", "/usr/share/fonts/truetype/liberation2/", ""):
                try:
                    _cache[clave] = ImageFont.truetype(base + _RUTAS[(negrita, cursiva)], 100)
                    break
                except OSError:
                    continue
        fuente = _cache.get(clave)
        if fuente is not None:
            return fuente.getlength(texto) * tam / 100
    return len(texto) * tam * (0.58 if negrita else 0.52)


class Caja:
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    def arriba(self, t=0.5):
        return (self.x + self.w * t, self.y)

    def abajo(self, t=0.5):
        return (self.x + self.w * t, self.y + self.h)

    def izq(self, t=0.5):
        return (self.x, self.y + self.h * t)

    def der(self, t=0.5):
        return (self.x + self.w, self.y + self.h * t)

    @property
    def cx(self):
        return self.x + self.w / 2

    @property
    def cy(self):
        return self.y + self.h / 2


class Dibujo:
    def __init__(self, titulo: str, margen=14):
        self.titulo = titulo
        self.margen = margen
        self.fondo: list[str] = []
        self.capas: list[str] = []
        self.x0 = self.y0 = math.inf
        self.x1 = self.y1 = -math.inf

    # --- utilidades -----------------------------------------------------
    def _abarca(self, *puntos):
        for x, y in puntos:
            self.x0, self.y0 = min(self.x0, x), min(self.y0, y)
            self.x1, self.y1 = max(self.x1, x), max(self.y1, y)

    def crudo(self, svg: str, *puntos):
        self.capas.append(svg)
        self._abarca(*puntos)

    def texto(self, x, y, s, tam=13, ancla="start", negrita=False, cursiva=False,
              color=TINTA, subrayado=False, halo=False):
        w = ancho(s, tam, negrita, cursiva)
        dx = {"start": 0, "middle": -w / 2, "end": -w}[ancla]
        self._abarca((x + dx, y - tam), (x + dx + w, y + tam * 0.3))
        est = ""
        if negrita:
            est += ' font-weight="bold"'
        if cursiva:
            est += ' font-style="italic"'
        if subrayado:
            est += ' text-decoration="underline"'
        if halo:
            est += ' paint-order="stroke" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"'
        self.capas.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" text-anchor="{ancla}" fill="{color}"{est}>{escape(s)}</text>')

    def rect(self, x, y, w, h, relleno="#ffffff", borde=TINTA, grosor=1.3, radio=0, guion=False):
        self._abarca((x, y), (x + w, y + h))
        g = ' stroke-dasharray="6 4"' if guion else ""
        self.capas.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{radio}" fill="{relleno}" stroke="{borde}" stroke-width="{grosor}"{g}/>')
        return Caja(x, y, w, h)

    def linea(self, puntos, guion=False, color=TINTA, grosor=1.3):
        self._abarca(*puntos)
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in puntos)
        g = ' stroke-dasharray="7 5"' if guion else ""
        self.capas.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{grosor}" stroke-linejoin="round"{g}/>')

    # --- clases ---------------------------------------------------------
    def clase(self, x, y, nombre, atributos=(), operaciones=(), w=None, abstracta=False,
              estereotipo=None, vacios=False, tam=13, relleno="#ffffff", pie=None):
        """Dibuja una clase y devuelve su Caja. `_` delante de un miembro = estático; `/` = abstracto."""
        def limpio(m):
            return m[1:] if m[:1] in "_/" else m
        alto = 17
        anchos = [ancho(nombre, tam + 1, True, abstracta)]
        if estereotipo:
            anchos.append(ancho(f"«{estereotipo}»", tam - 1))
        anchos += [ancho(limpio(m), tam, cursiva=m.startswith("/")) for m in (*atributos, *operaciones)]
        w = w or max(max(anchos) + 20, 84)
        hn = 26 + (15 if estereotipo else 0)
        ha = (len(atributos) * alto + 9) if atributos else (12 if vacios or operaciones else 0)
        ho = (len(operaciones) * alto + 9) if operaciones else (12 if vacios else 0)
        self.rect(x, y, w, hn + ha + ho, relleno)
        yy = y
        if estereotipo:
            self.texto(x + w / 2, y + 16, f"«{estereotipo}»", tam - 1, "middle")
            yy += 15
        self.texto(x + w / 2, yy + 18, nombre, tam + 1, "middle", negrita=True, cursiva=abstracta)
        yy = y + hn
        for grupo, h in ((atributos, ha), (operaciones, ho)):
            if h:
                self.linea([(x, yy), (x + w, yy)])
                for i, m in enumerate(grupo):
                    self.texto(x + 9, yy + 16 + i * alto, limpio(m), tam,
                               cursiva=m.startswith("/"), subrayado=m.startswith("_"))
                yy += h
        return Caja(x, y, w, hn + ha + ho)

    # --- relaciones -----------------------------------------------------
    def _marca(self, tipo, punta, desde):
        """Dibuja la terminación en `punta`, viniendo de `desde`. Devuelve dónde debe cortar la línea."""
        ang = math.atan2(punta[1] - desde[1], punta[0] - desde[0])
        c, s = math.cos(ang), math.sin(ang)

        def rot(px, py):
            return (punta[0] + px * c - py * s, punta[1] + px * s + py * c)
        if tipo == "triangulo":
            a, b = rot(-15, -8.5), rot(-15, 8.5)
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (punta, a, b))
            self.capas.append(f'<polygon points="{pts}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>')
            self._abarca(a, b)
            return rot(-15, 0)
        if tipo == "abierta":
            a, b = rot(-11, -6), rot(-11, 6)
            self.capas.append(
                f'<path d="M{a[0]:.1f} {a[1]:.1f} L{punta[0]:.1f} {punta[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{TINTA}" stroke-width="1.5" stroke-linejoin="round"/>')
            self._abarca(a, b)
            return punta
        if tipo == "llena":
            a, b = rot(-12, -5.5), rot(-12, 5.5)
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (punta, a, b))
            self.capas.append(f'<polygon points="{pts}" fill="{TINTA}"/>')
            self._abarca(a, b)
            return rot(-11, 0)
        if tipo in ("rombo", "rombo-negro"):
            a, b, d = rot(-9, -5.5), rot(-9, 5.5), rot(-18, 0)
            rell = TINTA if tipo == "rombo-negro" else "#ffffff"
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (punta, a, d, b))
            self.capas.append(f'<polygon points="{pts}" fill="{rell}" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>')
            self._abarca(a, b)
            return d
        return punta

    def relacion(self, puntos, fin="", inicio="", guion=False):
        """Une una lista de puntos. fin/inicio: triangulo, abierta, llena, rombo, rombo-negro."""
        pts = list(puntos)
        marca = len(self.capas)
        if fin:
            pts[-1] = self._marca(fin, puntos[-1], puntos[-2])
        if inicio:
            pts[0] = self._marca(inicio, puntos[0], puntos[1])
        cabezas = self.capas[marca:]
        del self.capas[marca:]
        self.linea(pts, guion)
        self.capas += cabezas

    def nota(self, x, y, lineas, hacia=None, tam=12):
        w = max(ancho(l, tam) for l in lineas) + 26
        h = len(lineas) * 16 + 12
        if hacia:
            cx, cy = x + w / 2, y + h / 2
            borde = (min(max(hacia[0], x), x + w), min(max(hacia[1], y), y + h))
            if borde == hacia:
                borde = (cx, cy)
            self.linea([borde, hacia], guion=True, color=NOTA_BORDE)
        self._abarca((x, y), (x + w, y + h))
        self.capas.append(
            f'<path d="M{x} {y} H{x + w - 10:.1f} L{x + w:.1f} {y + 10} V{y + h} H{x} Z M{x + w - 10:.1f} {y} V{y + 10} H{x + w:.1f}" fill="{NOTA}" stroke="{NOTA_BORDE}" stroke-width="1"/>')
        for i, l in enumerate(lineas):
            self.texto(x + 9, y + 18 + i * 16, l, tam)
        return Caja(x, y, w, h)

    def actor(self, x, y, nombre):
        """Muñeco de palitos con la cabeza en (x, y)."""
        self.crudo(
            f'<g fill="none" stroke="{TINTA}" stroke-width="1.6"><circle cx="{x}" cy="{y + 8}" r="8" fill="#ffffff"/>'
            f'<path d="M{x} {y + 16} V{y + 40} M{x - 14} {y + 24} H{x + 14} M{x} {y + 40} L{x - 12} {y + 58} M{x} {y + 40} L{x + 12} {y + 58}"/></g>',
            (x - 14, y), (x + 14, y + 58))
        self.texto(x, y + 75, nombre, 13, "middle")
        return Caja(x - 14, y, 28, 58)

    # --- salida ---------------------------------------------------------
    def guardar(self, ruta):
        m = self.margen
        w, h = self.x1 - self.x0 + 2 * m, self.y1 - self.y0 + 2 * m
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
               f'viewBox="{self.x0 - m:.1f} {self.y0 - m:.1f} {w:.1f} {h:.1f}" font-family="{FUENTE}" role="img">'
               f"<title>{escape(self.titulo)}</title>"
               f'<rect x="{self.x0 - m:.1f}" y="{self.y0 - m:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#ffffff"/>'
               + "\n".join(self.capas) + "</svg>\n")
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(svg)
