"""Diagramas del Proceso Unificado: fases x flujos, modelos y clases de análisis."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent


def fases():
    d = Dibujo("Fases del PUDS (inicio, elaboración, construcción, transición) contra los cinco flujos de trabajo, "
               "con el énfasis de cada flujo en cada fase y el hito al final de cada fase")
    x0, y0 = 150, 58
    fases_ = [("Inicio", 95), ("Elaboración", 175), ("Construcción", 235), ("Transición", 115)]
    total = sum(w for _, w in fases_)
    flujos = ["Requisitos", "Análisis", "Diseño", "Implementación", "Prueba"]
    alto = 58
    x = x0
    bordes = [x0]
    for nombre, w in fases_:
        d.rect(x, y0 - 32, w, 32, SUAVE)
        d.texto(x + w / 2, y0 - 11, nombre, 14, "middle", negrita=True)
        x += w
        bordes.append(x)
    d.texto(x0 + total / 2, y0 - 44, "Fases (tiempo →)", 13, "middle")
    d.texto(0, y0 - 11, "Flujos de trabajo", 13, negrita=True)
    fin = y0 + alto * len(flujos)
    for i, f in enumerate(flujos):
        yb = y0 + alto * (i + 1)
        d.linea([(0, yb), (x0 + total, yb)], color="#b8c2cc", grosor=1)
        d.texto(0, yb - 14, f, 14)
    # iteraciones
    cortes = {0: [], 1: [0.5], 2: [0.25, 0.5, 0.75], 3: [0.5]}
    for k, (n, w) in enumerate(fases_):
        for t in cortes[k]:
            xx = bordes[k] + w * t
            d.linea([(xx, y0), (xx, fin)], guion=True, color="#c9d1d9", grosor=1)
    for b in bordes[1:-1]:
        d.linea([(b, y0), (b, fin)], color=TINTA, grosor=1.2)

    # jorobas: (centro, sigma, alto) en coordenadas de x
    def joroba(i, comps, color):
        yb = y0 + alto * (i + 1)
        pts = []
        n = 160
        for j in range(n + 1):
            xx = x0 + total * j / n
            v = sum(h * math.exp(-((xx - x0 - c) ** 2) / (2 * s * s)) for c, s, h in comps)
            borde = min(1, (xx - x0) / 40, (x0 + total - xx) / 40)
            borde = borde * borde * (3 - 2 * borde)
            pts.append((xx, yb - max(0, v * borde)))
        dd = f"M{x0} {yb} " + " ".join(f"L{a:.1f} {b:.1f}" for a, b in pts) + f" L{x0 + total} {yb} Z"
        d.crudo(f'<path d="{dd}" fill="{color}" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>',
                (x0, yb - alto), (x0 + total, yb))
    joroba(0, [(105, 62, 44), (330, 90, 10)], "#c9dcef")
    joroba(1, [(175, 58, 40), (360, 80, 9)], "#c9dcef")
    joroba(2, [(255, 66, 42), (420, 90, 12)], "#c9dcef")
    joroba(3, [(395, 72, 44), (210, 50, 12), (560, 40, 9)], "#c9dcef")
    joroba(4, [(430, 95, 28), (225, 40, 16), (560, 30, 10)], "#c9dcef")
    # hitos
    hitos = [["Objetivos del", "ciclo de vida"], ["Arquitectura del", "ciclo de vida"],
             ["Funcionalidad", "operativa inicial"], ["Versión del", "producto"]]
    for b, h in zip(bordes[1:], hitos):
        d.crudo(f'<path d="M{b} {fin + 4} l8 9 l-8 9 l-8 -9 Z" fill="{TINTA}"/>', (b - 8, fin + 4), (b + 8, fin + 22))
        for j, l in enumerate(h):
            d.texto(b, fin + 39 + j * 15, l, 12, "middle")
    d.texto(0, fin + 39, "Hitos", 13, negrita=True)
    d.guardar(SAL / "puds-fases.svg")


def modelos():
    d = Dibujo("El modelo de casos de uso es especificado por el análisis, realizado por el diseño, distribuido por el "
               "despliegue, implementado por la implementación y verificado por la prueba")
    cu = d.rect(0, 150, 150, 50, SUAVE)
    d.texto(75, 172, "Modelo de", 13, "middle", negrita=True)
    d.texto(75, 189, "casos de uso", 13, "middle", negrita=True)
    filas = [("Modelo de análisis", "especificado por"), ("Modelo de diseño", "realizado por"),
             ("Modelo de despliegue", "distribuido por"), ("Modelo de implementación", "implementado por"),
             ("Modelo de prueba", "verificado por")]
    xs = 330
    for i, (m, rot) in enumerate(filas):
        y = i * 78
        c = d.rect(xs, y, 200, 38)
        d.texto(xs + 100, y + 24, m, 13, "middle", negrita=True)
        yc = c.cy
        xm = 190
        d.relacion([(xm, cu.cy), (xm, yc), (xs, yc)], fin="abierta", guion=True)
        d.texto(xm + 10, yc - 6, rot, 12, "start", halo=True)
    d.linea([(cu.x + cu.w, cu.cy), (190, cu.cy)], guion=True)
    d.guardar(SAL / "puds-modelos.svg")


def iconos():
    d = Dibujo("Íconos de las clases de análisis: frontera, control y entidad")

    def rot(x, a, b):
        d.texto(x, 92, a, 14, "middle", negrita=True)
        for j, l in enumerate(b):
            d.texto(x, 111 + j * 16, l, 12, "middle")
    g = f'fill="#ffffff" stroke="{TINTA}" stroke-width="1.8"'
    d.crudo(f'<circle cx="60" cy="42" r="24" {g}/><path d="M36 42 H12 M12 20 V64" {g}/>', (12, 18), (84, 66))
    rot(52, "Frontera", ["«boundary»", "habla con los actores"])
    d.crudo(f'<circle cx="250" cy="42" r="24" {g}/><path d="M258 10 L248 18 L258 26" fill="none" stroke="{TINTA}" stroke-width="1.8"/>',
            (226, 10), (274, 66))
    rot(250, "Control", ["«control»", "coordina y secuencia"])
    d.crudo(f'<circle cx="445" cy="42" r="24" {g}/><path d="M421 66 H469" {g}/>', (421, 18), (469, 66))
    rot(445, "Entidad", ["«entity»", "información de larga vida"])
    d.guardar(SAL / "clases-analisis.svg")


def analisis_diseno():
    d = Dibujo("Solicitud como clase de análisis (responsabilidades en texto) y como clase de diseño (atributos con tipo, "
               "visibilidad y operaciones con firma), unidas por una traza")
    d.texto(95, -14, "Análisis", 14, "middle", cursiva=True)
    d.texto(465, -14, "Diseño", 14, "middle", cursiva=True)
    a = d.clase(0, 0, "Solicitud", ["fecha del evento", "cantidad de personas"],
                ["Conocer su estado", "Verificar si puede", "confirmarse"], estereotipo="entity", w=190)
    b = d.clase(330, 0, "Solicitud", ["- fechaEvento: LocalDate", "- cantidadPersonas: int", "- estado: EstadoSolicitud"],
                ["+ cambiarEstado(e: EstadoSolicitud): void", "+ puedeConfirmarse(): boolean", "+ getEstado(): EstadoSolicitud"])
    d.relacion([(b.x, 60), (a.x + a.w, 60)], fin="abierta", guion=True)
    d.texto((b.x + a.x + a.w) / 2, 50, "«trace»", 12, "middle")
    d.guardar(SAL / "analisis-vs-diseno.svg")


if __name__ == "__main__":
    fases()
    modelos()
    iconos()
    analisis_diseno()
