"""Mapa de relaciones entre temas: lo que más se pregunta en el oral."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE  # noqa: E402
from arquitectura import caja  # noqa: E402

SAL = AQUI.parent


def mapa():
    d = Dibujo("Mapa de relaciones entre los temas: casos de uso, PUDS, arquitectura, calidad, usabilidad, máquina de estados, vista estática, "
               "patrones GoF, GRASP, SOLID, principios de objetos, cohesión y acoplamiento, y XP")
    w, h = 150, 40
    xs, ys = (0, 236, 472, 708), (0, 122, 244, 366)

    def n(c, f, *t, fuerte=False):
        return caja(d, xs[c], ys[f], w, h, *t, relleno=SUAVE if fuerte else "#ffffff", negrita=True)
    cu, pu, ar, ca = n(0, 0, "Casos de uso"), n(1, 0, "PUDS", fuerte=True), n(2, 0, "Arquitectura", fuerte=True), n(3, 0, "Calidad")
    es, xp, us = n(0, 1, "Máquina de estados", fuerte=True), n(1, 1, "Agilidad y XP"), n(3, 1, "Usabilidad", fuerte=True)
    ve, go, gr, co = n(0, 2, "Vista estática"), n(1, 2, "Patrones GoF", fuerte=True), n(2, 2, "GRASP", fuerte=True), n(3, 2, "Cohesión y", "acoplamiento")
    po, so = n(1, 3, "Principios de POO"), n(2, 3, "SOLID", fuerte=True)

    def h_(a, b, t, abajo=None):
        d.relacion([(a.x + a.w, a.cy), (b.x, b.cy)], fin="abierta")
        d.texto((a.x + a.w + b.x) / 2, a.cy - 8, t, 12, "middle")
        if abajo:
            d.texto((a.x + a.w + b.x) / 2, a.cy + 17, abajo, 12, "middle")

    def v_(a, b, *t):
        """De a hacia b, en vertical."""
        baja = b.y > a.y
        d.relacion([(a.cx, a.y + a.h if baja else a.y), (b.cx, b.y if baja else b.y + b.h)], fin="abierta")
        m = (a.cy + b.cy) / 2
        for i, l in enumerate(t):
            d.texto(a.cx + 9, m + 4 + (i - (len(t) - 1) / 2) * 15, l, 12)
    h_(cu, pu, "lo dirigen")
    h_(pu, ar, "se centra", "en ella")
    h_(ar, ca, "la hace", "posible")
    v_(us, ca, "es uno de", "sus atributos")
    v_(xp, pu, "otra forma", "de proceso")
    v_(xp, go, "refactoriza", "hacia patrones")
    d.relacion([(es.x + es.w, es.cy + 10), (go.x + 26, go.y)], fin="abierta")
    d.texto(168, 206, "se implementa", 12, "end")
    d.texto(168, 221, "con State", 12, "end")
    h_(ve, go, "los dibuja")
    d.relacion([(gr.x, gr.cy), (go.x + go.w, go.cy)], fin="abierta")
    d.texto((go.x + go.w + gr.x) / 2, gr.cy - 8, "dicen por qué", 12, "middle")
    d.texto((go.x + go.w + gr.x) / 2, gr.cy + 17, "funcionan", 12, "middle")
    h_(gr, co, "buscan", "su equilibrio")
    v_(so, gr, "misma idea,", "otro nivel")
    h_(po, so, "son la base")
    v_(po, go, "herencia,", "polimorfismo")
    d.guardar(SAL / "mapa-relaciones.svg")


if __name__ == "__main__":
    mapa()
