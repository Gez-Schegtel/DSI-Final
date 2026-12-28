"""Ciclo de un proyecto XP (según extremeprogramming.org)."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE  # noqa: E402

SAL = AQUI.parent


def caja(d, x, y, w, *lineas, relleno="#ffffff", h=44):
    c = d.rect(x, y, w, h, relleno, radio=5)
    for i, t in enumerate(lineas):
        d.texto(x + w / 2, y + h / 2 + 5 - 8 * (len(lineas) - 1) + 16 * i, t, 13, "middle", negrita=relleno == SUAVE)
    return c


d = Dibujo("Proyecto XP: las historias de usuario y el spike arquitectónico alimentan la planificación de la entrega; "
           "siguen las iteraciones, las pruebas de aceptación y las entregas pequeñas, con vuelta atrás por errores e historias nuevas")
h = caja(d, 0, 0, 130, "Historias", "de usuario")
s = caja(d, 0, 110, 130, "Spike", "arquitectónico")
p = caja(d, 200, 55, 130, "Planificación", "de la entrega", relleno=SUAVE)
i = caja(d, 390, 55, 100, "Iteración", relleno=SUAVE)
a = caja(d, 550, 55, 120, "Pruebas de", "aceptación", relleno=SUAVE)
e = caja(d, 730, 55, 110, "Entregas", "pequeñas", relleno=SUAVE)
d.relacion([h.der(), (165, 22), (165, 68), (200, 68)], fin="abierta")
d.relacion([s.der(), (165, 132), (165, 88), (200, 88)], fin="abierta")
d.texto(172, 16, "requisitos", 12)
d.texto(172, 148, "metáfora", 12)
d.relacion([p.der(), i.izq()], fin="abierta")
d.texto(360, 70, "plan", 12, "middle")
d.relacion([i.der(), a.izq()], fin="abierta")
d.texto(520, 70, "versión", 12, "middle")
d.relacion([a.der(), e.izq()], fin="abierta")
d.texto(700, 70, "visto", 12, "middle")
d.texto(700, 94, "bueno", 12, "middle")
d.relacion([a.arriba(), (610, 18), (440, 18), i.arriba()], fin="abierta")
d.texto(525, 12, "errores", 12, "middle")
d.relacion([i.abajo(), (440, 132), (285, 132), (285, 99)], fin="abierta")
d.texto(362, 148, "historias nuevas, velocidad", 12, "middle")
d.guardar(SAL / "xp-proyecto.svg")
