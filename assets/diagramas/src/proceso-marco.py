"""El marco de trabajo del proceso según Pressman: actividades, acciones y conjuntos de tareas."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, SUAVE  # noqa: E402

SAL = AQUI.parent


def marco():
    d = Dibujo("Marco de trabajo del proceso: las actividades paraguas acompañan a las cinco actividades; cada actividad tiene acciones, y cada acción, un conjunto de tareas")
    d.rect(0, 0, 700, 352, "#ffffff", radio=6)
    d.texto(16, 24, "Proceso de software", 14, negrita=True)
    d.rect(16, 38, 668, 298, "#ffffff", radio=6)
    d.texto(32, 62, "Marco de trabajo del proceso", 14, negrita=True)
    d.rect(32, 76, 636, 36, SUAVE, radio=4)
    d.texto(350, 99, "Actividades paraguas: riesgos, calidad, revisiones, configuración, seguimiento…", 13, "middle")
    for i, t in enumerate(("Comunicación", "Planificación", "Modelado", "Construcción", "Despliegue")):
        c = d.rect(32 + i * 129, 126, 120, 34, SUAVE, radio=4)
        d.texto(c.cx, c.cy + 5, t, 13, "middle")
    # el detalle de una actividad: modelado
    m = d.rect(32, 192, 636, 130, "#ffffff", radio=4)
    d.linea([(290, 160), (32, 192)], guion=True)
    d.linea([(410, 160), (668, 192)], guion=True)
    d.texto(m.x + 14, m.y + 22, "Adentro de una actividad, por ejemplo Modelado", 13, cursiva=True)
    a = d.rect(46, 226, 196, 82, SUAVE, radio=4)
    d.texto(a.cx, a.y + 28, "Acciones", 13, "middle", negrita=True)
    d.texto(a.cx, a.y + 48, "Por ejemplo, el", 13, "middle")
    d.texto(a.cx, a.y + 65, "diseño arquitectónico", 13, "middle")
    b = d.rect(272, 226, 382, 82, SUAVE, radio=4)
    d.texto(b.cx, b.y + 20, "Conjunto de tareas de cada acción", 13, "middle", negrita=True)
    d.texto(b.x + 14, b.y + 44, "Tareas por hacer", 13)
    d.texto(b.x + 14, b.y + 66, "Productos de trabajo", 13)
    d.texto(b.x + 170, b.y + 44, "Puntos de control de calidad", 13)
    d.texto(b.x + 170, b.y + 66, "Hitos", 13)
    d.relacion([a.der(), b.izq()], fin="llena")
    d.guardar(SAL / "proc-marco.svg")


if __name__ == "__main__":
    marco()
