"""Un caso de uso y su realización: parte estática y parte dinámica."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402
from cu import elipse  # noqa: E402

SAL = AQUI.parent


def realizacion():
    d = Dibujo("Un caso de uso y su realización. La realización es una colaboración, con una parte estática, las tarjetas CRC y el diagrama de clases, "
               "y una parte dinámica, el diagrama de secuencia")
    d.texto(90, 0, "Caso de uso: qué", 14, "middle", negrita=True)
    d.texto(450, 0, "Realización: cómo", 14, "middle", negrita=True)
    a = elipse(d, 90, 48, "Evaluar docente", rx=88, ry=28)
    d.crudo(f'<ellipse cx="450" cy="48" rx="118" ry="30" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3" stroke-dasharray="7 5"/>',
            (332, 18), (568, 78))
    d.texto(450, 44, "Realización", 13, "middle")
    d.texto(450, 60, "Evaluar docente", 13, "middle")
    d.relacion([(332, 48), (a.cx + a.rx, 48)], fin="triangulo", guion=True)
    e = d.rect(262, 136, 176, 92, SUAVE, radio=4)
    f = d.rect(462, 136, 176, 92, SUAVE, radio=4)
    d.texto(e.cx, 158, "Parte estática", 14, "middle", negrita=True)
    d.texto(e.cx, 182, "Tarjetas CRC", 13, "middle")
    d.texto(e.cx, 201, "Diagrama de clases", 13, "middle")
    d.texto(f.cx, 158, "Parte dinámica", 14, "middle", negrita=True)
    d.texto(f.cx, 182, "Diagrama de secuencia", 13, "middle")
    d.texto(f.cx, 201, "(o de comunicación)", 12, "middle")
    d.linea([(450, 78), (450, 106)])
    d.linea([(e.cx, 136), (e.cx, 106), (f.cx, 106), (f.cx, 136)])
    d.guardar(SAL / "realizacion-cu.svg")


if __name__ == "__main__":
    realizacion()
