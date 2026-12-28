"""Facetas de la experiencia de usuario (Morville) y fases de Design Thinking (NN/g)."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def hexagono(d, cx, cy, r, texto, relleno="#ffffff", negrita=False):
    pts = [(cx + r * math.cos(math.radians(60 * i - 90)), cy + r * math.sin(math.radians(60 * i - 90))) for i in range(6)]
    d.crudo('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{relleno}" stroke="{TINTA}" stroke-width="1.6"/>', *pts)
    d.texto(cx, cy + 5, texto, 14, "middle", negrita=negrita)


def morville():
    d = Dibujo("Las siete facetas de la experiencia de usuario según Morville: valioso en el centro; alrededor útil, usable, encontrable, creíble, accesible y deseable")
    r = 56
    dx, dy = r * math.sqrt(3) + 5, r * 1.5 + 4
    for fila, celdas in enumerate([["Útil", "Usable"], ["Deseable", "Valioso", "Encontrable"], ["Accesible", "Creíble"]]):
        x0 = -(len(celdas) - 1) * dx / 2
        for i, t in enumerate(celdas):
            hexagono(d, x0 + i * dx, fila * dy, r, t, SUAVE if t == "Valioso" else "#ffffff", t == "Valioso")
    d.guardar(SAL / "ux-morville.svg")


def design_thinking():
    d = Dibujo("Las seis fases de Design Thinking según NN/g: empatizar y definir (entender), idear y prototipar (explorar), testear e implementar (materializar)")
    fases = ["Empatizar", "Definir", "Idear", "Prototipar", "Testear", "Implementar"]
    grupos = ["Entender", "Explorar", "Materializar"]
    w, h, sep = 100, 42, 16
    cajas = []
    for i, f in enumerate(fases):
        x = i * (w + sep)
        cajas.append(d.rect(x, 40, w, h, SUAVE, radio=6))
        d.texto(x + w / 2, 66, f, 14, "middle", negrita=True)
        if i:
            d.relacion([cajas[i - 1].der(), cajas[i].izq()], fin="llena")
    for g, t in enumerate(grupos):
        a, b = cajas[2 * g], cajas[2 * g + 1]
        d.crudo(f'<path d="M{a.x} 32 V26 H{b.x + b.w} V32" fill="none" stroke="{GRIS}" stroke-width="1.3"/>', (a.x, 26), (b.x + b.w, 32))
        d.texto((a.x + b.x + b.w) / 2, 18, t, 13, "middle", color=GRIS)
    # vuelta atrás: el proceso no es lineal
    a, b = cajas[4], cajas[0]
    d.relacion([a.abajo(), (a.cx, 118), (b.cx, 118), b.abajo()], fin="abierta", guion=True)
    d.relacion([(cajas[2].cx, 118), cajas[2].abajo()], fin="abierta", guion=True)
    d.texto(cajas[2].cx, 136, "no es lineal: se vuelve atrás cuando hace falta", 12, "middle", cursiva=True, color=GRIS)
    d.guardar(SAL / "design-thinking.svg")


if __name__ == "__main__":
    morville()
    design_thinking()
