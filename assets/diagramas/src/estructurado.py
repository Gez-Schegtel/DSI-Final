"""Diseño estructurado: diagrama de estructura centrado en la transformación."""
import math
from pathlib import Path

from arquitectura import caja
from uml import Dibujo, TINTA, SUAVE

SAL = Path(__file__).resolve().parent.parent


def cupla(d, x, y, dx, dy, texto, ancla="start", control=False, tx=0, ty=0):
    """Flecha chica con un círculo en la cola: vacío = dato, lleno = control."""
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    d.crudo(f'<circle cx="{x}" cy="{y}" r="4" fill="{TINTA if control else "#ffffff"}" stroke="{TINTA}" stroke-width="1.2"/>', (x - 4, y - 4), (x + 4, y + 4))
    d.relacion([(x + ux * 4, y + uy * 4), (x + dx, y + dy)], fin="abierta")
    d.texto(x + tx, y + ty, texto, 12, ancla)


def estructura():
    d = Dibujo("Diagrama de estructura de «Liquidar sueldos»: rama aferente para obtener las horas, módulo de transformación que calcula el sueldo "
               "y rama eferente que emite el recibo")
    raiz = caja(d, 270, 0, 160, 42, "Liquidar sueldos", relleno=SUAVE, negrita=True)
    a = caja(d, 40, 130, 170, 42, "Obtener horas válidas")
    t = caja(d, 270, 130, 160, 42, "Calcular sueldo")
    e = caja(d, 490, 130, 170, 42, "Emitir recibo")
    a1 = caja(d, 0, 260, 110, 42, "Leer horas")
    a2 = caja(d, 140, 260, 110, 42, "Validar horas")
    e1 = caja(d, 450, 260, 120, 42, "Armar recibo")
    e2 = caja(d, 600, 260, 120, 42, "Imprimir recibo")
    for p, hijos in ((raiz, (a, t, e)), (a, (a1, a2)), (e, (e1, e2))):
        n = len(hijos)
        for i, h in enumerate(hijos):
            d.linea([(p.x + p.w * (i + 1) / (n + 1), p.y + p.h), (h.cx, h.y)])
    cupla(d, 172, 92, 44, -20, "horas válidas", "end", tx=-8, ty=-4)
    cupla(d, 340, 66, 0, 34, "horas", "end", tx=-8, ty=20)
    cupla(d, 362, 100, 0, -34, "sueldo", tx=8, ty=-12)
    cupla(d, 478, 66, 44, 20, "sueldo", tx=20, ty=-4)
    cupla(d, 50, 234, 16, -34, "horas", "end", tx=-4, ty=-16)
    cupla(d, 206, 234, -13, -36, "es válida", tx=10, ty=-14, control=True)
    cupla(d, 516, 202, -10, 32, "sueldo", "end", tx=-10, ty=14)
    cupla(d, 652, 198, 17, 32, "recibo", tx=18, ty=12)
    d.texto(125, 330, "rama aferente (entradas)", 13, "middle", negrita=True)
    d.texto(350, 330, "transformación", 13, "middle", negrita=True)
    d.texto(585, 330, "rama eferente (salidas)", 13, "middle", negrita=True)
    cupla(d, 0, 362, 26, 0, "dato", tx=34, ty=4)
    cupla(d, 90, 362, 26, 0, "control (bandera)", tx=34, ty=4, control=True)
    d.guardar(SAL / "de-estructura.svg")


def modelos():
    """Los modelos del sistema: del esencial, que se hace en análisis, al de programas."""
    d = Dibujo("Árbol de los modelos del sistema. El modelo esencial se hace en análisis y tiene el del ambiente y el de comportamiento. "
               "El modelo de implementación se hace en diseño y tiene el del usuario, el de distribución, que se divide en procesadores y tareas, "
               "y el de programas. Por cada tarea sale un programa")
    raiz = caja(d, 262, 0, 170, 36, "Modelos del sistema", negrita=True)
    ese = caja(d, 48, 84, 176, 52, "Modelo esencial", "análisis: qué hace", relleno=SUAVE)
    imp = caja(d, 400, 84, 206, 52, "Modelo de implementación", "diseño: cómo se hace", relleno=SUAVE)
    amb = caja(d, 0, 190, 118, 40, "Del ambiente")
    com = caja(d, 134, 190, 150, 40, "De comportamiento")
    usu = caja(d, 312, 190, 110, 40, "Del usuario")
    dis = caja(d, 438, 190, 130, 40, "De distribución")
    pro = caja(d, 602, 190, 130, 40, "De programas", negrita=True)
    cpu = caja(d, 372, 284, 126, 40, "Procesadores")
    tar = caja(d, 514, 284, 90, 40, "Tareas", negrita=True)
    for p, hijos, y in ((raiz, (ese, imp), 60), (ese, (amb, com), 163), (imp, (usu, dis, pro), 163), (dis, (cpu, tar), 257)):
        d.linea([p.abajo(), (p.cx, y)])
        d.linea([(hijos[0].cx, y), (hijos[-1].cx, y)])
        for h in hijos:
            d.linea([(h.cx, y), h.arriba()])
    d.relacion([tar.der(), (pro.cx, tar.cy), pro.abajo()], fin="llena")
    d.texto(pro.cx + 8, 262, "un programa", 12)
    d.texto(pro.cx + 8, 277, "por tarea", 12)
    d.guardar(SAL / "de-modelos.svg")


if __name__ == "__main__":
    estructura()
    modelos()
