"""Los cinco flujos de trabajo del PUDS, con quién responde de cada artefacto y en qué orden se hacen las actividades.

Las actividades y las flechas son las de las figuras 7.10, 8.18, 9.16, 10.16 y 11.8 del libro de Jacobson.
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE, ancho  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"
IZQ, PASO, W, H, RENGLON = 206, 154, 130, 44, 84


def flujo(archivo, alt, trabajadores, actividades, flechas):
    """trabajadores: (nombre, de qué responde, renglones); actividades: clave → (líneas, renglón, columna)."""
    d = Dibujo(alt)
    fin = IZQ + 4 * PASO - (PASO - W)
    d.texto(0, -12, "Quién, y de qué responde", 13, negrita=True)
    d.texto(IZQ, -12, "Qué hace y en qué orden", 13, negrita=True)
    d.linea([(0, 0), (fin, 0)], grosor=1.3)
    y = 0
    for nombre, responde, renglones in trabajadores:
        alto = RENGLON * renglones
        lineas = [(t, True) for t in nombre] + [(t, False) for t in responde]
        yt = y + alto / 2 - 16 * (len(lineas) - 1) / 2 + 4
        for t, negrita in lineas:
            assert ancho(t, 13 if negrita else 12, negrita) < IZQ - 14, t
            d.texto(0, yt, t, 13 if negrita else 12, negrita=negrita, color="#1f2933" if negrita else GRIS)
            yt += 16
        y += alto
        d.linea([(0, y), (fin, y)], color="#b8c2cc", grosor=1)
    c = {}
    for k, (lineas, renglon, col) in actividades.items():
        r = d.rect(IZQ + col * PASO, renglon * RENGLON + (RENGLON - H) / 2, W, H, SUAVE, radio=5)
        for i, t in enumerate(lineas):
            assert ancho(t, 13) < W - 6, t
            d.texto(r.cx, r.cy + 4.5 + 16 * (i - (len(lineas) - 1) / 2), t, 13, "middle")
        c[k] = r
    for a, b, *como in flechas:
        p, q = c[a], c[b]
        ida = como and como[0] == "ida y vuelta"
        if p.cy == q.cy:
            pts = [p.der(), q.izq()]
        elif p.cx == q.cx:
            pts = [p.abajo(), q.arriba()] if p.cy < q.cy else [p.arriba(), q.abajo()]
        elif como and como[0] in ("vertical", "ida y vuelta"):  # sale para arriba o para abajo y entra de costado
            pts = [p.abajo() if p.cy < q.cy else p.arriba(), (p.cx, q.cy), q.izq()]
        else:  # sale de costado y entra por arriba o por abajo
            pts = [p.der(), (q.cx, p.cy), q.arriba() if p.cy < q.cy else q.abajo()]
        d.relacion(pts, fin="abierta", inicio="abierta" if ida else "")
    d.guardar(SAL / f"{archivo}.svg")


def ciclo():
    d = Dibujo("El ciclo de vida se organiza en fases. Cada fase se divide en iteraciones, donde se ejecutan las disciplinas, "
               "y termina en un hito, que implica artefactos")

    def caja(x, y, *lineas):
        c = d.rect(x, y, 150, 46, SUAVE, radio=5)
        for i, t in enumerate(lineas):
            d.texto(c.cx, c.cy + 5 + 16 * (i - (len(lineas) - 1) / 2), t, 14 if i == 0 else 12, "middle", negrita=i == 0)
        return c
    vida, fases, iteraciones = caja(0, 0, "Ciclo de vida"), caja(270, 0, "Fases"), caja(540, 0, "Iteraciones")
    artefactos, hito = caja(0, 120, "Artefactos"), caja(270, 120, "Hito")
    disciplinas = caja(540, 120, "Disciplinas", "(flujos de trabajo)")
    for a, b, t in ((vida, fases, "se organiza en"), (fases, iteraciones, "se dividen en"), (hito, artefactos, "implica")):
        ida = a.x < b.x
        d.relacion([a.der(), b.izq()] if ida else [a.izq(), b.der()], fin="abierta")
        d.texto((a.x + b.x + 150) / 2, a.cy - 8, t, 13, "middle")
    for a, b, t in ((fases, hito, "cada una termina en"), (iteraciones, disciplinas, "ejecutan")):
        d.relacion([a.abajo(), b.arriba()], fin="abierta")
        d.texto(a.cx + 10, 88, t, 13)
    d.guardar(SAL / "puds-ciclo.svg")


if __name__ == "__main__":
    ciclo()
    flujo("puds-flujo-requisitos",
          "Flujo de requisitos. El analista de sistemas encuentra actores y casos de uso; el arquitecto los prioriza; el especificador "
          "detalla cada caso de uso; con eso, el diseñador de interfaz hace el prototipo y el analista estructura el modelo",
          [(["Analista de sistemas"], ["modelo de casos de uso,", "actores y glosario"], 1),
           (["Arquitecto"], ["descripción de la arquitectura"], 1),
           (["Especificador", "de casos de uso"], ["cada caso de uso"], 1),
           (["Diseñador de interfaz", "de usuario"], ["prototipo de interfaz"], 1)],
          {"enc": (["Encontrar actores", "y casos de uso"], 0, 0), "pri": (["Priorizar", "los casos de uso"], 1, 1),
           "det": (["Detallar", "un caso de uso"], 2, 2), "pro": (["Prototipar", "la interfaz"], 3, 3),
           "est": (["Estructurar", "el modelo"], 0, 3)},
          [("enc", "pri"), ("pri", "det"), ("det", "pro"), ("det", "est")])
    flujo("puds-flujo-analisis",
          "Flujo de análisis. El arquitecto analiza la arquitectura; el ingeniero de casos de uso analiza cada caso de uso; el ingeniero "
          "de componentes analiza cada clase y después cada paquete",
          [(["Arquitecto"], ["modelo de análisis,", "descripción de la arquitectura"], 1),
           (["Ingeniero de casos de uso"], ["realizaciones de caso", "de uso-análisis"], 1),
           (["Ingeniero de componentes"], ["clases y paquetes de análisis"], 1)],
          {"arq": (["Análisis de", "la arquitectura"], 0, 0), "cu": (["Analizar", "un caso de uso"], 1, 1),
           "cla": (["Analizar", "una clase"], 2, 2), "paq": (["Analizar", "un paquete"], 2, 3)},
          [("arq", "cu"), ("cu", "cla"), ("cla", "paq")])
    flujo("puds-flujo-diseno",
          "Flujo de diseño. El arquitecto diseña la arquitectura; de ahí se pasa a diseñar los casos de uso y las clases, que se alimentan "
          "entre sí; con los dos, el ingeniero de componentes diseña los subsistemas",
          [(["Arquitecto"], ["modelos de diseño y despliegue,", "descripción de la arquitectura"], 1),
           (["Ingeniero de casos de uso"], ["realizaciones de caso", "de uso-diseño"], 1),
           (["Ingeniero de componentes"], ["clases de diseño,", "subsistemas e interfaces"], 1)],
          {"arq": (["Diseño de", "la arquitectura"], 0, 0), "cu": (["Diseñar", "un caso de uso"], 1, 2),
           "cla": (["Diseñar", "una clase"], 2, 1), "sub": (["Diseñar", "un subsistema"], 2, 3)},
          [("arq", "cu"), ("arq", "cla", "vertical"), ("cla", "cu", "ida y vuelta"), ("cla", "sub"), ("cu", "sub")])
    flujo("puds-flujo-implementacion",
          "Flujo de implementación. El arquitecto implementa la arquitectura; el integrador planifica las construcciones; el ingeniero de "
          "componentes implementa subsistemas y clases, y les hace la prueba de unidad",
          [(["Arquitecto"], ["modelos de implementación", "y despliegue, descripción", "de la arquitectura"], 1),
           (["Integrador de sistemas"], ["plan de integración", "de construcciones"], 1),
           (["Ingeniero de componentes"], ["componentes, subsistemas", "de implementación e interfaces"], 2)],
          {"arq": (["Implementación de", "la arquitectura"], 0, 0), "int": (["Integrar", "el sistema"], 1, 1),
           "cla": (["Implementar", "una clase"], 2, 2), "sub": (["Implementar", "un subsistema"], 3, 1),
           "uni": (["Realizar prueba", "de unidad"], 3, 3)},
          [("arq", "int"), ("int", "cla"), ("int", "sub"), ("sub", "cla"), ("sub", "uni"), ("cla", "uni")])
    flujo("puds-flujo-prueba",
          "Flujo de prueba. El diseñador de pruebas planifica y diseña; el ingeniero de componentes automatiza; los ingenieros de pruebas "
          "de integración y de sistema ejecutan; el diseñador de pruebas evalúa los resultados",
          [(["Diseñador de pruebas"], ["modelo, casos, procedimientos,", "plan y evaluación de prueba"], 1),
           (["Ingeniero de pruebas", "de integración"], ["defectos que encuentra"], 1),
           (["Ingeniero de pruebas", "de sistema"], ["defectos que encuentra"], 1),
           (["Ingeniero de componentes"], ["componentes de prueba"], 1)],
          {"pla": (["Planificar", "la prueba"], 0, 0), "dis": (["Diseñar", "la prueba"], 0, 1),
           "imp": (["Implementar", "la prueba"], 3, 1), "int": (["Realizar pruebas", "de integración"], 1, 2),
           "sis": (["Realizar prueba", "de sistema"], 2, 3), "eva": (["Evaluar", "la prueba"], 0, 3)},
          [("pla", "dis"), ("dis", "imp"), ("imp", "int"), ("imp", "sis"), ("int", "eva"), ("sis", "eva")])
