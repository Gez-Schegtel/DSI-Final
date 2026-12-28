"""Modelos de proceso: cascada, prototipos, espiral e iterativo-incremental."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def caja(d, x, y, w, *lineas, h=34, relleno="#ffffff"):
    c = d.rect(x, y, w, h, relleno, radio=4)
    for i, t in enumerate(lineas):
        d.texto(x + w / 2, y + h / 2 + 5 - 8 * (len(lineas) - 1) + 16 * i, t, 13, "middle")
    return c


def cascada():
    d = Dibujo("Modelo en cascada: comunicación, planificación, modelado, construcción y despliegue, uno después del otro")
    pasos = ["Comunicación", "Planificación", "Modelado", "Construcción", "Despliegue"]
    ant = None
    for i, t in enumerate(pasos):
        c = caja(d, i * 100, i * 50, 124, t, relleno=SUAVE)
        if ant:
            d.relacion([ant.der(), (c.x + 80, ant.cy), (c.x + 80, c.y)], fin="llena")
        ant = c
    d.guardar(SAL / "proc-cascada.svg")


def prototipos():
    d = Dibujo("Modelo de prototipos: ciclo de comunicación, plan rápido, diseño rápido, construcción del prototipo, y entrega y retroalimentación")
    pasos = [("Comunicación",), ("Plan rápido",), ("Diseño rápido",), ("Construcción", "del prototipo"), ("Entrega y", "retroalimentación")]
    r, cx, cy = 112, 200, 130
    cen = []
    for i, l in enumerate(pasos):
        a = math.radians(-90 + 72 * i)
        cen.append((cx + 1.35 * r * math.cos(a), cy + r * math.sin(a)))
    w, h = 134, 40
    for i, (x, y) in enumerate(cen):
        caja(d, x - w / 2, y - h / 2, w, *pasos[i], h=h, relleno=SUAVE)
    unir = [((67, 0), (0, -20)), ((-10, 20), (12, -20)), ((-67, 0), (67, 0)), ((-12, -20), (10, 20)), ((0, -20), (-67, 0))]
    for i, (s, e) in enumerate(unir):
        a, b = cen[i], cen[(i + 1) % 5]
        p, q = (a[0] + s[0], a[1] + s[1]), (b[0] + e[0], b[1] + e[1])
        if i in (0, 4):
            m = (q[0], p[1]) if i == 0 else (p[0], q[1])
            d.relacion([p, m, q], fin="llena")
        else:
            d.relacion([p, q], fin="llena")
    d.texto(cx, cy + 5, "se repite hasta entender", 12, "middle", cursiva=True, color=GRIS)
    d.texto(cx, cy + 21, "los requisitos", 12, "middle", cursiva=True, color=GRIS)
    d.guardar(SAL / "proc-prototipos.svg")


def espiral():
    d = Dibujo("Modelo en espiral de Boehm: en cada vuelta se determinan objetivos, se evalúan alternativas y riesgos, se desarrolla y verifica, y se planifica la siguiente fase")
    cx, cy, R = 250, 170, 140
    d.linea([(cx - 235, cy), (cx + 235, cy)], color="#9aa5b1")
    d.linea([(cx, cy - 165), (cx, cy + 165)], color="#9aa5b1")
    vueltas, pts = 3, []
    n = 72 * vueltas
    for i in range(n + 1):
        t = i / 72
        ang = math.pi + 2 * math.pi * t  # arranca a la izquierda y gira en sentido horario
        r = 14 + (R - 14) * t / vueltas
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.crudo('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="{TINTA}" stroke-width="2.2"/>', *pts)
    x, y = pts[-1]
    d.crudo(f'<path d="M{x - 6:.1f} {y + 4:.1f} L{x:.1f} {y - 9:.1f} L{x + 6:.1f} {y + 4:.1f} Z" fill="{TINTA}"/>', (x - 6, y - 9), (x + 6, y + 4))
    rot = [((cx - 238, cy - 146), "start", ("Determinar objetivos,", "alternativas y", "restricciones")),
           ((cx + 238, cy - 146), "end", ("Evaluar alternativas;", "identificar y resolver", "riesgos")),
           ((cx + 238, cy + 122), "end", ("Desarrollar", "y verificar",)),
           ((cx - 238, cy + 122), "start", ("Planificar la", "siguiente fase"))]
    for (x, y), anc, ls in rot:
        for i, l in enumerate(ls):
            d.texto(x, y + 16 * i, l, 13, anc, negrita=(l == "riesgos"), halo=True)
    d.guardar(SAL / "proc-espiral.svg")


def iterativo():
    d = Dibujo("Modelo iterativo e incremental: varias iteraciones, cada una con análisis, diseño, código y prueba, que van sumando y mejorando el sistema")
    for k in range(3):
        y = k * 62
        x0 = k * 60
        d.texto(x0, y + 22, f"Iteración {k + 1}", 13, negrita=True)
        ant = None
        for i, t in enumerate(["Análisis", "Diseño", "Código", "Prueba"]):
            c = caja(d, x0 + 86 + i * 82, y, 68, t, relleno=SUAVE)
            if ant:
                d.relacion([ant.der(), c.izq()], fin="llena")
            ant = c
        xf = x0 + 86 + 4 * 82 + 16
        d.relacion([ant.der(), (xf, y + 17)], fin="llena")
        for j in range(k + 1):
            d.rect(xf + 4 + j * 24, y + 5, 22, 24, "#ffffff" if j < k else SUAVE, grosor=1.6)
    d.texto(86, 190, "cada entrega agrega una parte y mejora las anteriores", 12, cursiva=True, color=GRIS)
    d.guardar(SAL / "proc-iterativo.svg")


if __name__ == "__main__":
    cascada()
    prototipos()
    espiral()
    iterativo()
