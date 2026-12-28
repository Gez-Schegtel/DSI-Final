"""Vista estática: notación de clase, relaciones, asociaciones especiales e interfaces."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def notacion():
    d = Dibujo("Notación de clase con nombre, atributos y operaciones, y un objeto con el nombre subrayado")
    c = d.clase(150, 0, "Pedido",
                ["- numero: int", "- fecha: LocalDate", "- /total: double", "_- proximoNumero: int"],
                ["+ agregarLinea(p: Producto, cant: int): void", "+ calcularTotal(): double",
                 "# validar(): boolean", "_+ getProximoNumero(): int"])
    for y, t in ((18, "nombre"), (66, "atributos"), (138, "operaciones")):
        d.texto(135, y, t, 12, "end", color=GRIS, cursiva=True)
    xr = c.x + c.w + 14
    d.texto(xr, 76, "derivado (/)", 12, color=GRIS, cursiva=True)
    d.texto(xr, 93, "estático (subrayado)", 12, color=GRIS, cursiva=True)
    d.texto(xr, 119, "pública (+)", 12, color=GRIS, cursiva=True)
    d.texto(xr, 153, "protegida (#)", 12, color=GRIS, cursiva=True)
    # objeto
    x, y, w = 600, 26, 190
    d.rect(x, y, w, 26)
    d.texto(x + w / 2, y + 18, "pedido1: Pedido", 14, "middle", negrita=True, subrayado=True)
    d.rect(x, y + 26, w, 60)
    d.texto(x + 9, y + 43, "numero = 1024", 13)
    d.texto(x + 9, y + 60, "fecha = 18/02/2026", 13)
    d.texto(x + 9, y + 77, "total = 35000", 13)
    d.texto(x + w / 2, y + 106, "objeto: instancia de Pedido", 12, "middle", color=GRIS, cursiva=True)
    d.guardar(SAL / "clase-notacion.svg")


def relaciones():
    d = Dibujo("Las seis relaciones: asociación, agregación, composición, generalización, realización y dependencia")
    filas = [
        ("Asociación", "conoce a", "Persona", "Empresa", dict(fin="abierta"), ("1..*", "0..*"), "atributo"),
        ("Agregación", "tiene un (débil)", "Equipo", "Jugador", dict(inicio="rombo", fin="abierta"), ("1..*", "0..*"),
         "la parte se puede compartir"),
        ("Composición", "se compone de (fuerte)", "Pedido", "LineaPedido", dict(inicio="rombo-negro", fin="abierta"),
         ("1", "1..*"), "la parte muere con el todo"),
        ("Generalización", "es un tipo de", "Auto", "Vehiculo", dict(fin="triangulo"), None, "herencia y sustitución"),
        ("Realización", "implementa", "Pato", "Volador", dict(fin="triangulo", guion=True), None, "cumple un contrato"),
        ("Dependencia", "usa por un momento", "Pedido", "Impresora", dict(fin="abierta", guion=True), None,
         "parámetro, variable local, new"),
    ]
    for i, (nom, lee, a, b, kw, mult, nota) in enumerate(filas):
        y = i * 62
        d.texto(0, y + 14, nom, 14, negrita=True)
        d.texto(0, y + 31, lee, 12, color=GRIS, cursiva=True)
        ca = d.clase(165, y, a, w=110)
        if nom == "Realización":
            cb = d.clase(430, y - 8, b, w=110, estereotipo="interface", abstracta=True)
        else:
            cb = d.clase(430, y, b, w=110)
        yy = ca.cy
        d.relacion([(ca.x + ca.w, yy), (cb.x, yy)], **kw)
        if mult:
            d.texto(ca.x + ca.w + (24 if "inicio" in kw else 6), yy - 6, mult[0], 12)
            d.texto(cb.x - 14, yy - 7, mult[1], 12, "end")
        d.texto(556, y + 18, nota, 12, color=GRIS)
    d.guardar(SAL / "relaciones.svg")


def especiales():
    d = Dibujo("Clase asociación, asociación calificada, asociación con restricción xor y asociación ordenada")
    # clase asociación
    d.texto(0, -14, "Clase asociación", 13, negrita=True)
    o = d.clase(0, 0, "Obra")
    t = d.clase(260, 0, "Teatro")
    d.relacion([o.der(), t.izq()])
    d.texto(o.x + o.w + 6, o.cy - 6, "0..*", 12)
    d.texto(t.x - 6, t.cy - 6, "0..*", 12, "end")
    p = d.clase(112, 70, "Presentacion", ["- fecha: LocalDate", "- hora: LocalTime"])
    xm = (o.x + o.w + t.x) / 2
    d.linea([(xm, o.cy), (xm, p.y)], guion=True)
    # calificada
    x0 = 450
    d.texto(x0, -14, "Asociación calificada", 13, negrita=True)
    pr = d.clase(x0, 0, "Presentacion", w=110)
    q = d.rect(x0 + 110, 2, 78, 22, SUAVE)
    d.texto(q.cx, q.cy + 4, "nroButaca", 12, "middle")
    en = d.clase(x0 + 290, 0, "Entrada")
    d.relacion([q.der(), en.izq()])
    d.texto(q.x + q.w + 6, q.cy - 6, "1", 12)
    d.texto(en.x - 6, en.cy - 6, "0..1", 12, "end")
    d.texto(x0, 48, "Con una presentación y un número de butaca", 12, color=GRIS, cursiva=True)
    d.texto(x0, 63, "se llega a una sola entrada.", 12, color=GRIS, cursiva=True)
    # xor
    y1 = 195
    d.texto(0, y1 - 14, "Restricción {xor}", 13, negrita=True)
    cu = d.clase(0, y1 + 28, "Cuenta")
    pe = d.clase(260, y1, "Persona")
    em = d.clase(260, y1 + 60, "Empresa")
    d.relacion([(cu.x + cu.w, cu.cy - 6), (pe.x, pe.cy)])
    d.relacion([(cu.x + cu.w, cu.cy + 6), (em.x, em.cy)])
    d.linea([(172, y1 + 26), (172, y1 + 60)], guion=True)
    d.texto(178, y1 + 47, "{xor}", 12)
    d.texto(pe.x - 6, pe.cy - 8, "1..*", 12, "end")
    d.texto(em.x - 6, em.cy + 18, "0..1", 12, "end")
    # ordenada
    d.texto(x0, y1 - 14, "Asociación ordenada", 13, negrita=True)
    a = d.clase(x0, y1 + 28, "Exposicion")
    b = d.clase(x0 + 290, y1 + 28, "Diapositiva")
    d.relacion([a.der(), b.izq()], fin="abierta", inicio="rombo-negro")
    d.texto(b.x - 14, b.cy - 7, "1..*  {ordered}", 12, "end")
    d.texto(a.x + a.w + 24, a.cy - 7, "1", 12)
    d.guardar(SAL / "asociaciones-especiales.svg")


def interfaz():
    d = Dibujo("Interfaz provista (círculo) y requerida (semicírculo), y la misma relación en forma expandida")
    d.texto(0, -14, "Forma de círculo y semicírculo", 13, negrita=True)
    a = d.clase(0, 10, "LibroMayor", w=110)
    y = a.cy
    d.linea([(110, y), (150, y)])
    d.crudo(f'<circle cx="159" cy="{y}" r="9" fill="#ffffff" stroke="{TINTA}" stroke-width="1.4"/>', (150, y - 9), (168, y + 9))
    d.texto(159, y - 16, "IReportes", 12, "middle")
    d.texto(159, y + 28, "provista", 12, "middle", color=GRIS, cursiva=True)
    d.linea([(0, y), (-34, y)])
    d.crudo(f'<path d="M-46 {y - 13} A 13 13 0 0 1 -46 {y + 13}" fill="none" stroke="{TINTA}" stroke-width="1.6"/>', (-60, y - 13), (-33, y + 13))
    d.texto(-52, y - 20, "ITransaccion", 12, "middle")
    d.texto(-52, y + 32, "requerida", 12, "middle", color=GRIS, cursiva=True)
    x0 = 300
    d.texto(x0, -14, "Forma expandida", 13, negrita=True)
    i1 = d.clase(x0, 0, "ITransaccion", [], ["+ registrar(): void"], estereotipo="interface", abstracta=True, w=140)
    b = d.clase(x0 + 215, 14, "LibroMayor", w=110)
    i2 = d.clase(x0 + 400, 0, "IReportes", [], ["+ emitirBalance(): void"], estereotipo="interface", abstracta=True, w=160)
    yy = b.cy
    d.relacion([(b.x, yy), (i1.x + i1.w, yy)], fin="abierta", guion=True)
    d.relacion([(b.x + b.w, yy), (i2.x, yy)], fin="triangulo", guion=True)
    d.texto((b.x + i1.x + i1.w) / 2, yy - 8, "«use»", 12, "middle")
    d.guardar(SAL / "interfaz-notacion.svg")


def posesion():
    d = Dibujo("Cuatro asociaciones entre Pedido y Cliente: navegable, no navegable, con el extremo poseído por la clase y con visibilidad privada en el rol")
    filas = [
        ("flecha", "Navegable", "desde el pedido se llega al cliente"),
        ("equis", "No navegable", "desde el pedido no se llega al cliente"),
        ("punto", "Con posesión", "el extremo cliente es un atributo de Pedido"),
        ("rol", "Extremo privado", "solo Usuario llega a su clave"),
    ]
    for i, (que, nom, nota) in enumerate(filas):
        y = i * 64
        d.texto(0, y + 18, nom, 13, negrita=True)
        a = d.clase(125, y, "Usuario" if que == "rol" else "Pedido", w=100)
        b = d.clase(385, y, "Clave" if que == "rol" else "Cliente", w=100)
        yy = a.cy
        if que == "equis":
            d.linea([(a.x + a.w, yy), (b.x, yy)])
            x = b.x - 14
            d.linea([(x - 5, yy - 5), (x + 5, yy + 5)], grosor=1.8)
            d.linea([(x - 5, yy + 5), (x + 5, yy - 5)], grosor=1.8)
        elif que == "punto":
            d.relacion([(a.x + a.w, yy), (b.x - 9, yy)], fin="abierta")
            d.crudo(f'<circle cx="{b.x - 5}" cy="{yy}" r="4.6" fill="{TINTA}"/>', (b.x - 10, yy - 5), (b.x, yy + 5))
        else:
            d.relacion([(a.x + a.w, yy), (b.x, yy)], fin="abierta")
        d.texto(b.x - 18, yy - 8, "- clave" if que == "rol" else "cliente", 12, "end")
        d.texto(b.x - 18, yy + 17, "1..*" if que == "rol" else "1", 12, "end")
        d.texto(505, y + 18, nota, 12, color=GRIS)
    d.guardar(SAL / "asociacion-posesion.svg")


def herencia():
    d = Dibujo("Tres casos: dos padres sin parentesco con la misma operación (conflicto), el rombo con un ancestro común (sin conflicto) y la delegación como alternativa")
    # conflicto
    d.texto(0, -16, "Conflicto", 13, negrita=True)
    a = d.clase(0, 0, "Impresora", [], ["+ iniciar(): void"], w=128)
    b = d.clase(150, 0, "Escaner", [], ["+ iniciar(): void"], w=128)
    c = d.clase(75, 118, "Multifuncion", [], ["+ iniciar(): void"], w=128)
    d.relacion([(c.x + 40, c.y), (c.x + 40, 90), (a.cx, 90), a.abajo()], fin="triangulo")
    d.relacion([(c.x + c.w - 40, c.y), (c.x + c.w - 40, 90), (b.cx, 90), b.abajo()], fin="triangulo")
    d.texto(139, c.y + c.h + 19, "¿Cuál hereda? La hija lo redefine.", 12, "middle", color=GRIS, cursiva=True)
    # rombo
    x = 330
    d.texto(x, -16, "Rombo: no es conflicto", 13, negrita=True)
    t = d.clase(x + 60, 0, "Persona", ["- nombre: string"], [], w=120)
    e = d.clase(x, 86, "Estudiante", w=104)
    f = d.clase(x + 136, 86, "Empleada", w=104)
    g = d.clase(x + 68, 146, "Becaria", w=104)
    d.relacion([e.arriba(), (e.cx, 70), (t.cx - 26, 70), (t.cx - 26, t.y + t.h)], fin="triangulo")
    d.relacion([f.arriba(), (f.cx, 70), (t.cx + 26, 70), (t.cx + 26, t.y + t.h)], fin="triangulo")
    d.relacion([(g.x + 10, g.cy), (e.x + 30, g.cy), (e.x + 30, e.y + e.h)], fin="triangulo")
    d.relacion([(g.x + g.w, g.cy), (f.x + f.w - 30, g.cy), (f.x + f.w - 30, f.y + f.h)], fin="triangulo")
    d.rect(g.x, g.y, g.w, g.h)
    d.texto(g.cx, g.cy + 5, "Becaria", 14, "middle", negrita=True)
    d.texto(x + 120, 200, "Un solo nombre, aunque llega dos veces.", 12, "middle", color=GRIS, cursiva=True)
    # delegación
    x = 640
    d.texto(x, -16, "Alternativa: delegar", 13, negrita=True)
    v = d.clase(x, 0, "Vehiculo", w=110)
    ac = d.clase(x, 86, "Lancha", w=110)
    m = d.clase(x + 170, 0, "MedioDePropulsion", w=150, abstracta=True)
    k = d.clase(x + 170, 86, "Motor", w=68)
    l = d.clase(x + 252, 86, "Vela", w=68)
    d.relacion([ac.arriba(), v.abajo()], fin="triangulo")
    d.relacion([v.der(), m.izq()], inicio="rombo", fin="abierta")
    d.relacion([k.arriba(), (k.cx, 66), (m.cx - 14, 66), (m.cx - 14, m.y + m.h)], fin="triangulo")
    d.relacion([l.arriba(), (l.cx, 66), (m.cx + 14, 66), (m.cx + 14, m.y + m.h)], fin="triangulo")
    d.texto(x + 160, 142, "Un padre, y lo otro como parte.", 12, "middle", color=GRIS, cursiva=True)
    d.guardar(SAL / "herencia-conflictos.svg")


if __name__ == "__main__":
    notacion()
    relaciones()
    especiales()
    interfaz()
    posesion()
    herencia()
