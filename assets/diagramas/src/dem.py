"""Guías 8, 9 y 10 (hasta 2023): diagramas de estructura modular, diagramas de flujo de datos y niveles de cohesión."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE, ancho  # noqa: E402

SAL = AQUI.parent
ALTO = 42


def _caja(d, x, y, w, texto, relleno="#ffffff", negrita=False, preexistente=False):
    c = d.rect(x, y, w, ALTO, relleno=relleno)
    if preexistente:
        d.linea([(x + 6, y), (x + 6, y + ALTO)])
        d.linea([(x + w - 6, y), (x + w - 6, y + ALTO)])
    ls = texto.split("\n")
    for i, l in enumerate(ls):
        d.texto(x + w / 2, y + ALTO / 2 + 4.5 - 7.5 * (len(ls) - 1) + 15 * i, l, 13, "middle", negrita=negrita)
    return c


def _cupla(d, a, b, pos, lado, texto, sube=False, control=False, largo=24):
    """Cupla paralela a la línea a-b, a la altura pos (0 = padre), del lado -1 (izquierda) o 1 (derecha)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    nx, ny = (uy, -ux) if lado * uy > 0 else (-uy, ux)
    cx, cy = a[0] + dx * pos + nx * 13, a[1] + dy * pos + ny * 13
    s = -1 if sube else 1
    x0, y0 = cx - s * ux * largo / 2, cy - s * uy * largo / 2
    x1, y1 = cx + s * ux * largo / 2, cy + s * uy * largo / 2
    d.relacion([(x0, y0), (x1, y1)], fin="abierta")
    d.crudo(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4" fill="{TINTA if control else "#ffffff"}" stroke="{TINTA}" stroke-width="1.2"/>', (x0 - 4, y0 - 4), (x0 + 4, y0 + 4))
    ls = texto.split("\n")
    for i, l in enumerate(ls):
        d.texto(cx + nx * 11, cy + ny * 13 + 4 - 6.5 * (len(ls) - 1) + 13 * i, l, 12, "start" if nx > 0 else "end")


def dem(archivo, alt, modulos, lineas, cuplas=(), ciclos=(), rombos=(), leyenda=()):
    """modulos: {id: (x, nivel, ancho, texto[, 'pre'])}; lineas: [(padre, hijo, t)] con t = lugar de salida en el borde de abajo;
    cuplas: {(padre, hijo): [(pos, lado, texto, 'sube'/'baja'[, True si es de control])]}; ciclos: [(padre, t0, t1)]; rombos: [(padre, t)]."""
    d = Dibujo(alt)
    paso = 142
    cajas = {}
    for k, m in modulos.items():
        cajas[k] = _caja(d, m[0], m[1] * paso, m[2], m[3], relleno=SUAVE if m[1] == 0 else "#ffffff", negrita=m[1] == 0, preexistente=len(m) > 4)
    puntas = {}
    for p, h, t in lineas:
        a, b = cajas[p].abajo(t), cajas[h].arriba()
        if (p, t) in rombos:
            a = (a[0], a[1] + 8)
        puntas[p, h] = (a, b)
        d.relacion([a, b], fin="abierta")
    for p, t in rombos:
        x, y = cajas[p].abajo(t)
        d.crudo(f'<path d="M{x - 12} {y} L{x} {y - 8} L{x + 12} {y} L{x} {y + 8} Z" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (x - 12, y - 8), (x + 12, y + 8))
    for p, t0, t1 in ciclos:
        (x0, y), (x1, _) = cajas[p].abajo(t0), cajas[p].abajo(t1)
        prof = 30
        d.crudo(f'<path d="M{x0} {y} C{x0} {y + prof} {x1} {y + prof} {x1} {y + 3}" fill="none" stroke="{TINTA}" stroke-width="1.3"/>', (x0, y), (x1, y + prof))
        d.crudo(f'<path d="M{x1 - 5} {y + 10} L{x1} {y + 1} L{x1 + 5} {y + 10}" fill="none" stroke="{TINTA}" stroke-width="1.3"/>', (x1 - 5, y), (x1 + 5, y + 10))
    for k, cs in dict(cuplas).items():
        a, b = puntas[k]
        for c in cs:
            _cupla(d, a, b, c[0], c[1], c[2], c[3] == "sube", len(c) > 4 and c[4])
    y = max(c.y + c.h for c in cajas.values()) + 34
    x = min(c.x for c in cajas.values())
    if leyenda:
        for l in leyenda:
            xx = x
            for it in l:
                d.texto(xx, y, it, 12)
                xx += ancho(it, 12) + 24
            y += 18
        y += 8
    for control, t in ((False, "dato"), (True, "control (bandera)")):
        d.relacion([(x, y), (x + 24, y)], fin="abierta")
        d.crudo(f'<circle cx="{x}" cy="{y}" r="4" fill="{TINTA if control else "#ffffff"}" stroke="{TINTA}" stroke-width="1.2"/>', (x - 4, y - 4), (x + 4, y + 4))
        d.texto(x + 32, y + 4, t, 12)
        x += 40 + ancho(t, 12) + 22
    d.guardar(SAL / archivo)


def niveles():
    d = Dibujo("Los siete niveles de cohesión, de peor a mejor: en casual, lógica, temporal y de procedimiento los elementos se juntan por el código; "
               "en comunicación, secuencial y funcional, por los datos y por la función")
    filas = [("1. Casual", "Nada los une."), ("2. Lógica", "Hacen algo parecido. Una bandera elige cuál."), ("3. Temporal", "Se ejecutan en el mismo momento."),
             ("4. De procedimiento", "Son pasos seguidos de un algoritmo."), ("5. De comunicación", "Usan los mismos datos."),
             ("6. Secuencial", "La salida de uno entra en el otro."), ("7. Funcional", "Todos hacen falta para una sola cosa.")]
    alto, x0 = 66, 150

    def b(x, y, t="", w=34, rel="#ffffff"):
        d.rect(x, y - 13, w, 26, relleno=rel, radio=4)
        if t:
            d.texto(x + w / 2, y + 4, t, 12, "middle")

    def dato(x, y, t):
        w = ancho(t, 12) + 16
        d.crudo(f'<rect x="{x}" y="{y - 11}" width="{w}" height="22" rx="11" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1"/>', (x, y - 11), (x + w, y + 11))
        d.texto(x + w / 2, y + 4, t, 12, "middle")
        return x + w

    def fl(*p, **k):
        d.relacion(list(p), fin="abierta", **k)

    for i, (n, t) in enumerate(filas):
        y = i * alto + (16 if i >= 4 else 0)
        c = y + 24
        d.texto(0, c + 5, n, 14, negrita=True)
        d.texto(420, c + 5, t, 13)
        if i == 0:
            b(x0 + 14, c - 5, "A"); b(x0 + 104, c + 7, "B"); b(x0 + 190, c - 7, "C")
        elif i == 1:
            d.texto(x0 + 2, c + 4, "bandera", 12)
            for j, l in enumerate("ABC"):
                b(x0 + 100 + 46 * j, c, l, rel=SUAVE if j == 1 else "#ffffff")
            d.crudo(f'<circle cx="{x0 + 56}" cy="{c}" r="4" fill="{TINTA}"/>', (x0 + 52, c - 4), (x0 + 60, c + 4))
            fl((x0 + 60, c), (x0 + 96, c))
        elif i == 2:
            d.rect(x0 + 60, c - 22, 150, 44, relleno="#ffffff", guion=True, radio=6)
            d.texto(x0 + 4, c + 4, "al abrir", 12)
            for j, l in enumerate("ABC"):
                b(x0 + 70 + 48 * j, c, l)
        elif i == 3:
            for j, l in enumerate("ABC"):
                b(x0 + 14 + 88 * j, c, l)
                if j:
                    fl((x0 + 14 + 88 * j - 54, c), (x0 + 14 + 88 * j - 2, c), guion=True)
        elif i == 4:
            f = dato(x0 + 4, c, "transacción")
            for j, l in enumerate(("Imprimir", "Grabar")):
                b(x0 + 150, c - 16 + 32 * j, l, 72)
                fl((f, c), (x0 + 148, c - 16 + 32 * j))
        elif i == 5:
            b(x0 - 4, c, "Leer", 44)
            fl((x0 + 40, c), (x0 + 96, c)); d.texto(x0 + 67, c - 6, "registro", 11, "middle")
            b(x0 + 98, c, "Validar", 58)
            fl((x0 + 156, c), (x0 + 212, c)); d.texto(x0 + 183, c - 6, "válido", 11, "middle")
            b(x0 + 214, c, "Sumar", 48) 
        else:
            for j, l in enumerate("ABC"):
                b(x0 + 4 + 40 * j, c, l)
            fl((x0 + 120, c), (x0 + 158, c))
            dato(x0 + 160, c, "raíz cuadrada")
    y = 4 * alto + 2
    d.linea([(0, y), (690, y)], guion=True)
    d.texto(690, y - 7, "arriba los une el código", 12, "end", cursiva=True)
    d.texto(690, y + 17, "abajo los une el problema", 12, "end", cursiva=True)
    d.guardar(SAL / "coh-niveles.svg")


def productos():
    ley = [["A: producto, cantidad, cliente", "B: código, nombre", "C: cliente", "D: zona de venta"],
           ["E: zona, producto, cantidad", "F: tabla", "G: producto, código, nombre"]]
    dem("aco-productos.svg", "Primera estructura: Consulta llama a Leo Productos, Leo Facturas, Trato Zona, Comparación, Imp. Estadística e Imp. Listado. Trato Zona llama a "
        "Busco Cliente y Sumo Zona/Pro. Comparación llama, según una decisión, a Prod. No Vend. y devuelve una marca de control",
        {"c": (372, 0, 150, "CONSULTA"), "p": (0, 1, 118, "Leo Productos"), "f": (140, 1, 118, "Leo Facturas"), "z": (312, 1, 110, "Trato Zona"),
         "m": (470, 1, 112, "Comparación"), "e": (640, 1, 122, "Imp. Estadística"), "l": (786, 1, 104, "Imp. Listado"),
         "b": (212, 2, 118, "Busco Cliente"), "s": (356, 2, 118, "Sumo Zona/Pro"), "n": (520, 2, 122, "Prod. No Vend.")},
        [("c", "p", .08), ("c", "f", .25), ("c", "z", .42), ("c", "m", .6), ("c", "e", .8), ("c", "l", .95), ("z", "b", .25), ("z", "s", .75), ("m", "n", .5)],
        {("c", "p"): [(.55, -1, "B", "sube")], ("c", "f"): [(.62, -1, "A", "sube")], ("c", "z"): [(.5, -1, "A", "baja"), (.72, 1, "F", "sube")],
         ("c", "m"): [(.72, -1, "G", "baja"), (.5, 1, "marca", "sube", True)], ("c", "e"): [(.7, 1, "F", "baja")],
         ("z", "b"): [(.4, -1, "C", "baja"), (.62, 1, "D", "sube")], ("z", "s"): [(.45, -1, "E", "baja"), (.5, 1, "F", "sube")], ("m", "n"): [(.5, 1, "B", "baja")]},
        ciclos=[("c", .02, .68)], rombos=[("m", .5)], leyenda=ley)
    dem("aco-productos-2.svg", "Segunda estructura: Consulta llama a Leo Productos2, Leo Facturas2, Acumulo, Comparación2, Prod No Vend 2 e Imp. Estadística. Acumulo llama a Busco Cliente2 y Sumo. "
        "Comparación2 devuelve dos banderas, marca y señal, y Consulta decide con ellas si llama a Prod No Vend 2",
        {"c": (372, 0, 150, "CONSULTA"), "p": (0, 1, 122, "Leo Productos2"), "f": (146, 1, 118, "Leo Facturas2"), "z": (322, 1, 100, "Acumulo"),
         "m": (480, 1, 116, "Comparación2"), "n": (660, 1, 122, "Prod No Vend 2"), "e": (800, 1, 122, "Imp. Estadística"),
         "b": (218, 2, 122, "Busco Cliente2"), "s": (390, 2, 90, "Sumo")},
        [("c", "p", .08), ("c", "f", .25), ("c", "z", .42), ("c", "m", .6), ("c", "n", .8), ("c", "e", .95), ("z", "b", .25), ("z", "s", .75)],
        {("c", "p"): [(.55, -1, "B", "sube")], ("c", "f"): [(.62, -1, "A", "sube")], ("c", "z"): [(.5, -1, "A", "baja"), (.72, 1, "F", "sube")],
         ("c", "m"): [(.44, -1, "marca,\nseñal", "sube", True), (.78, -1, "G", "baja"), (.72, 1, "G", "sube")], ("c", "n"): [(.74, 1, "B", "baja")], ("c", "e"): [(.55, 1, "F", "baja")],
         ("z", "b"): [(.4, -1, "C", "baja"), (.62, 1, "D", "sube")], ("z", "s"): [(.45, -1, "E", "baja"), (.5, 1, "F", "sube")]},
        ciclos=[("c", .02, .68)], rombos=[("c", .8)], leyenda=[ley[0], ley[1][:2] + ["G: producto, código"]])


def deudores():
    dem("dem-deudores.svg", "Solución: Inicio llama a Comienzo y, en un ciclo, a Proceso. Los dos llaman a Leer Deudores, que devuelve el deudor y la marca de fin, y a Imprimir. Proceso llama además a ConvLetras",
        {"i": (250, 0, 120, "Inicio"), "c": (0, 1, 130, "Comienzo"), "p": (430, 1, 130, "Proceso"),
         "m": (0, 2, 130, "Imprimir", "pre"), "l": (260, 2, 130, "Leer Deudores", "pre"), "v": (520, 2, 130, "ConvLetras")},
        [("i", "c", .25), ("i", "p", .75), ("c", "m", .3), ("c", "l", .8), ("p", "m", .06), ("p", "l", .4), ("p", "v", .8)],
        {("c", "m"): [(.5, -1, "título", "baja")], ("c", "l"): [(.16, 1, "deudor", "sube"), (.36, 1, "marca", "sube", True)],
         ("p", "m"): [(.1, -1, "línea", "baja")], ("p", "l"): [(.38, 1, "deudor", "sube"), (.7, 1, "marca", "sube", True)],
         ("p", "v"): [(.35, 1, "monto", "baja"), (.72, 1, "letras", "sube")]},
        ciclos=[("i", .62, .9)])


def periodo():
    dem("dem-periodo.svg", "Principal llama a Obtener período, que devuelve el período y puede llamar a Mostrar error; en un ciclo, a Leer Transacciones, que devuelve la transacción y EOF, y a Armar línea; "
        "y a Armar encabezado. Armar línea y Armar encabezado llaman a Imprimir",
        {"r": (286, 0, 130, "Principal"), "o": (0, 1, 130, "Obtener período"), "l": (186, 1, 120, "Leer\nTransacciones"), "a": (372, 1, 116, "Armar línea"),
         "e": (560, 1, 126, "Armar\nencabezado"), "m": (0, 2, 130, "Mostrar error"), "i": (466, 2, 116, "Imprimir")},
        [("r", "o", .1), ("r", "l", .36), ("r", "a", .66), ("r", "e", .9), ("o", "m", .5), ("a", "i", .5), ("e", "i", .5)],
        {("r", "o"): [(.5, -1, "período", "sube")], ("r", "l"): [(.62, -1, "EOF", "sube", True), (.66, 1, "transacción", "sube")],
         ("r", "a"): [(.62, 1, "concepto\n+ monto", "baja")], ("r", "e"): [(.5, 1, "período", "baja")],
         ("o", "m"): [(.5, 1, "error", "baja", True)], ("a", "i"): [(.5, -1, "línea", "baja")], ("e", "i"): [(.5, 1, "encabezado", "baja")]},
        ciclos=[("r", .26, .76)], rombos=[("o", .5)])


def _dfd(archivo, alt, grupos=()):
    """Informe de promedios de un colegio. grupos: [(x, y, ancho, alto, número)] sombreados detrás de las burbujas."""
    d = Dibujo(alt)
    r = 41
    nodos = {"ing": (160, 70, "Ingresar\nCurso"), "bus": (310, 70, "Buscar\nCurso"), "val": (310, 210, "Validar\nCurso"), "err": (160, 210, "Mostrar\nError"),
             "bal": (560, 70, "Busleer\nAlumno"), "alu": (560, 210, "Buscar\nAlumno"), "cal": (760, 350, "Busleer\nCalificac."), "pma": (600, 350, "Calcular\nPromedio\nMateria"),
             "apr": (600, 490, "Acumular\nPromedios"), "aca": (760, 490, "Acumular\nCantidad\nMaterias"), "pfi": (600, 630, "Calcular\nPromedio\nFinal"),
             "arm": (330, 630, "Armar\nInforme"), "imp": (170, 630, "Imprimir\nInforme")}
    for x, y, w, h, n in grupos:
        d.rect(x, y, w, h, relleno="#fff7d6", borde="#8a7a3a", radio=18, guion=True)
        d.texto(x + 12, y + 22, str(n), 16, negrita=True, color="#8a7a3a")

    def almacen(cx, cy, t):
        w = ancho(t, 12) + 18
        for dy in (-14, 14):
            d.linea([(cx - w / 2, cy + dy), (cx + w / 2, cy + dy)])
        d.texto(cx, cy + 4, t, 12, "middle")
        return w / 2

    def borde(a, b, ra=r):
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        return (a[0] + (b[0] - a[0]) / n * ra, a[1] + (b[1] - a[1]) / n * ra)

    def flujo(a, b, t="", tx=0, ty=0, ancla="middle", pos=.5):
        pa = borde(nodos[a][:2], nodos[b][:2] if isinstance(b, str) else b) if isinstance(a, str) else a
        pb = borde(nodos[b][:2], nodos[a][:2] if isinstance(a, str) else a) if isinstance(b, str) else b
        d.relacion([pa, pb], fin="abierta")
        for i, l in enumerate(t.split("\n") if t else []):
            d.texto(pa[0] + (pb[0] - pa[0]) * pos + tx, pa[1] + (pb[1] - pa[1]) * pos + ty + 13 * i, l, 11.5, ancla, halo=True)

    d.rect(-40, 115, 92, 50)
    d.texto(6, 144, "Director", 13, "middle")
    flujo((40, 115), "ing", "curso", 0, -6, pos=.45)
    flujo("err", (44, 165), "error", 0, 16, pos=.55)
    flujo("ing", "bus", "código", 0, -6)
    almacen(310, -40, "CURSOS")
    flujo((310, -26), "bus", "curso", 6, 4, "start")
    flujo("bus", "val", "curso", 6, 4, "start")
    flujo("val", "err", "no existe", 0, -6)
    flujo("val", "bal", "código de curso", 0, -8)
    almacen(560, -40, "ALUMNOSXCURSOS")
    flujo((560, -26), "bal", "legajo", 6, 4, "start")
    flujo("bal", "alu", "legajo", 6, 4, "start")
    w = almacen(440, 210, "ALUMNOS")
    flujo((440 + w, 210), "alu")
    d.texto(488, 236, "alumno", 11.5, "middle")
    flujo("bal", "cal", "curso + legajo", 10, 0, "start")
    w = almacen(900, 350, "CALIFICACIONES")
    flujo((900 - w, 350), "cal")
    d.texto(828, 372, "notas", 11.5, "middle")
    flujo("cal", "pma", "3 notas", 0, -6)
    flujo("cal", "aca", "materia", 6, 4, "start")
    flujo("pma", "apr", "promedio de\nla materia", 6, 0, "start")
    flujo("apr", "pfi", "total", 6, 4, "start")
    flujo("aca", "pfi", "cantidad", 10, 8, "start")
    flujo("pfi", "arm", "promedio final", 0, -6)
    flujo("alu", "arm", "legajo + nombre", -8, -4, "end", .42)
    flujo("val", "arm", "curso", -6, 0, "end")
    flujo("arm", "imp", "informe", 0, -6)
    d.crudo(f'<path d="M-40 608 H50 V652 C28 640 -14 668 -40 654 Z" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (-40, 608), (50, 660))
    d.texto(5, 626, "Promedio por", 11.5, "middle")
    d.texto(5, 640, "alumno", 11.5, "middle")
    flujo("imp", (52, 630))
    for x, y, t in nodos.values():
        d.crudo(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (x - r, y - r), (x + r, y + r))
        ls = t.split("\n")
        for i, l in enumerate(ls):
            d.texto(x, y + 4 - 7 * (len(ls) - 1) + 14 * i, l, 12, "middle")
    d.guardar(SAL / archivo)


def colegio():
    alt = ("DFD del informe de promedios: Ingresar, Buscar y Validar Curso, con Mostrar Error si no existe; Busleer Alumno y Buscar Alumno; Busleer Calificaciones, Calcular Promedio Materia, "
           "Acumular Promedios, Acumular Cantidad Materias y Calcular Promedio Final; Armar Informe e Imprimir Informe")
    _dfd("coh-colegio.svg", alt)
    _dfd("coh-colegio-grupos.svg", "El mismo DFD con cuatro grupos: 1, obtener el curso válido; 2, obtener el alumno; 3, calcular el promedio del alumno; 4, emitir el informe",
         [(90, 14, 276, 250, 1), (502, 14, 116, 250, 2), (540, 294, 278, 392, 3), (112, 574, 276, 112, 4)])


if __name__ == "__main__":
    niveles()
    productos()
    deudores()
    periodo()
    colegio()
