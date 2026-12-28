"""BiblioUTN: clases de los tres casos de uso y solución con Observer del ejercicio 5."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def clases():
    d = Dibujo("BiblioUTN: clases que realizan «Registrar préstamo»")
    ui = d.clase(0, 0, "UIRegistrarPrestamo", (), (
        "+ create()", "+ pedirLegajo()", "+ pedirEjemplares(LTP)", "+ mostrarResumen(resumen)",
        "+ mostrarConfirmacion(p)"), w=205)
    ct = d.clase(262, 0, "CTRLRegistrarPrestamo", (), (
        "+ create()", "+ ingresarLegajo(legajo)", "+ ingresarEjemplares(tp, LC)", "+ confirmar()"), w=230)
    bi = d.clase(566, 0, "BiblioUTN", ("- direccion: string", "- telefono: string"), (
        "+ getEstudiante(legajo)", "+ getTiposPrestamo()", "+ getEjemplar(codigo)", "+ agregarPrestamo(e, tp, LSel)"), w=230)
    pa = d.clase(0, 186, "PasarelaAlumnado", ("- url: string",), ("+ esRegular(legajo)",), w=190)
    es = d.clase(272, 236, "Estudiante", ("- legajo: string", "- nombre: string", "- email: string"),
                 ("+ estaHabilitado()", "+ puedeLlevar(cantidad)", "+ agregarPrestamo(p)"), w=210)
    li = d.clase(596, 236, "Libro", ("- titulo: string", "- autores: List<string>", "- editorial: string", "- anio: int"),
                 (), w=190)
    sa = d.clase(0, 380, "Sancion", ("- motivo: string", "- fechaInicio: Date", "- fechaFin: Date"),
                 ("+ estaVigente()",), w=190)
    pr = d.clase(272, 452, "Prestamo", ("- numero: int", "- fecha: Date"),
                 ("+ create(e, tp, fecha)", "+ agregarLinea(ej)", "+ tieneVencidos()"), w=210)
    ej = d.clase(596, 440, "Ejemplar", ("- codigoInventario: string", "- estado: string"),
                 ("+ estaDisponible()", "+ prestar()"), w=190)
    tp = d.clase(0, 660, "TipoPrestamo", ("- nombre: string", "- dias: int"),
                 ("+ calcularFechaLimite(fecha)",), w=196)
    lp = d.clase(272, 660, "LineaPrestamo", ("- fechaLimite: Date", "- fechaDevolucion: Date"),
                 ("+ create(ej, fechaLimite)", "+ estaVencida()"), w=210)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (bi.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(bi.x - 24, y - 6, "1")
    # pasarela
    d.relacion([(300, ct.y + ct.h), (300, 160), (pa.cx, 160), (pa.cx, pa.y)], fin="abierta")
    d.texto(307, ct.y + ct.h + 15, "1"); d.texto(pa.cx + 9, pa.y - 11, "1")
    d.texto(150, 154, "consulta", 12, cursiva=True)
    # composiciones de la clase principal
    d.relacion([(582, bi.y + bi.h), (582, 200), (es.cx, 200), (es.cx, es.y)], inicio="rombo-negro")
    d.texto(564, bi.y + bi.h + 22, "1"); d.texto(es.cx + 8, es.y - 8, "*")
    d.relacion([(606, bi.y + bi.h), (606, 216), (530, 216), (530, 422), (446, 422), (446, pr.y)], inicio="rombo-negro")
    d.texto(615, bi.y + bi.h + 25, "1"); d.texto(454, pr.y - 8, "*")
    d.relacion([(li.cx, bi.y + bi.h), (li.cx, li.y)], inicio="rombo-negro")
    d.texto(li.cx + 9, bi.y + bi.h + 25, "1"); d.texto(li.cx + 8, li.y - 8, "*")
    xb, yb = 816, 812
    d.relacion([(784, bi.y + bi.h), (784, 200), (xb, 200), (xb, yb), (tp.cx, yb), (tp.cx, tp.y + tp.h)], inicio="rombo-negro")
    d.texto(793, bi.y + bi.h + 25, "1"); d.texto(tp.cx + 8, tp.y + tp.h + 16, "1..*")
    # estudiante
    d.relacion([(es.cx - 40, es.y + es.h), (es.cx - 40, pr.y)])
    d.texto(es.cx - 32, es.y + es.h + 16, "1"); d.texto(es.cx - 32, pr.y - 8, "*")
    d.texto(es.cx - 48, (es.y + es.h + pr.y) / 2 + 4, "pide", 12, "end", cursiva=True)
    y1 = es.y + 96
    d.relacion([(es.x, y1), (sa.cx, y1), (sa.cx, sa.y)], inicio="rombo-negro", fin="abierta")
    d.texto(es.x - 30, y1 - 8, "1"); d.texto(sa.cx + 9, sa.y - 11, "*")
    # préstamo
    y2 = pr.y + 78
    d.relacion([(pr.x, y2), (tp.cx, y2), (tp.cx, tp.y)], fin="abierta")
    d.texto(pr.x - 12, y2 - 6, "*"); d.texto(tp.cx + 9, tp.y - 11, "1")
    d.texto(tp.cx + 40, y2 + 16, "es de", 12, cursiva=True)
    d.relacion([(pr.cx, pr.y + pr.h), (pr.cx, lp.y)], inicio="rombo-negro", fin="abierta")
    d.texto(pr.cx + 9, pr.y + pr.h + 25, "1"); d.texto(pr.cx + 9, lp.y - 11, "1..3")
    # línea y ejemplar
    y3 = lp.y + 44
    d.relacion([(lp.x + lp.w, y3), (ej.cx, y3), (ej.cx, ej.y + ej.h)], fin="abierta")
    d.texto(lp.x + lp.w + 6, y3 - 6, "*"); d.texto(ej.cx + 9, ej.y + ej.h + 22, "1")
    d.texto((lp.x + lp.w + ej.cx) / 2, y3 - 6, "lleva", 12, "middle", cursiva=True)
    d.relacion([(li.cx, li.y + li.h), (li.cx, ej.y)], inicio="rombo-negro")
    d.texto(li.cx + 9, li.y + li.h + 25, "1"); d.texto(li.cx + 8, ej.y - 8, "1..*")
    d.guardar(SAL / "biblio-clases.svg")


def devolucion():
    d = Dibujo("BiblioUTN: clases que realizan «Registrar devolución»")
    ui = d.clase(0, 0, "UIRegistrarDevolucion", (), (
        "+ create()", "+ pedirEjemplar()", "+ mostrarPendientes(e, LPend)", "+ mostrarConfirmacion(LPend)"), w=228)
    ct = d.clase(286, 0, "CTRLRegistrarDevolucion", (), (
        "+ create()", "+ ingresarCodigo(codigo)", "+ confirmarDevolucion(LSel)"), w=222)
    bi = d.clase(600, 0, "BiblioUTN", ("- direccion: string", "- telefono: string"), (
        "+ getPrestamo(codigo)", "+ registrarDevolucion(e, LSel)"), w=222)
    es = d.clase(0, 212, "Estudiante", ("- legajo: string", "- nombre: string", "- email: string"),
                 ("+ agregarSancion(motivo, dias)",), w=212)
    pr = d.clase(320, 212, "Prestamo", ("- numero: int", "- fecha: Date"),
                 ("+ getEstudiante()", "+ getPendientes()"), w=190)
    li = d.clase(632, 212, "Libro", ("- titulo: string", "- autores: List<string>", "- editorial: string", "- anio: int"),
                 (), w=190)
    sa = d.clase(0, 412, "Sancion", ("- motivo: string", "- fechaInicio: Date", "- fechaFin: Date"),
                 ("+ create(motivo, inicio, fin)", "+ estaVigente()"), w=212)
    lp = d.clase(290, 412, "LineaPrestamo", ("- fechaLimite: Date", "- fechaDevolucion: Date"),
                 ("+ estaPendiente()", "+ registrarDevolucion(fecha, sano)", "+ diasDeAtraso()"), w=250)
    ej = d.clase(632, 412, "Ejemplar", ("- codigoInventario: string", "- estado: string"), ("+ devolver(sano)",), w=190)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (bi.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(bi.x - 24, y - 6, "1")
    # composiciones de la clase principal
    ye, yp = 158, 184
    d.relacion([(616, bi.y + bi.h), (616, ye), (es.cx, ye), (es.cx, es.y)], inicio="rombo-negro")
    d.texto(598, bi.y + bi.h + 16, "1"); d.texto(es.cx + 8, es.y - 8, "*")
    d.relacion([(650, bi.y + bi.h), (650, yp), (pr.cx, yp), (pr.cx, pr.y)], inicio="rombo-negro")
    d.texto(659, bi.y + bi.h + 25, "1"); d.texto(pr.cx + 8, pr.y - 8, "*")
    d.relacion([(li.cx, bi.y + bi.h), (li.cx, li.y)], inicio="rombo-negro")
    d.texto(li.cx + 9, bi.y + bi.h + 25, "1"); d.texto(li.cx + 8, li.y - 8, "*")
    # estudiante, préstamo y sus partes
    y1 = es.y + 60
    d.relacion([(es.x + es.w, y1), (pr.x, y1)])
    d.texto(es.x + es.w + 6, y1 - 6, "1"); d.texto(pr.x - 13, y1 - 6, "*")
    d.texto((es.x + es.w + pr.x) / 2, y1 + 16, "pide", 12, "middle", cursiva=True)
    d.relacion([(es.cx, es.y + es.h), (es.cx, sa.y)], inicio="rombo-negro", fin="abierta")
    d.texto(es.cx + 9, es.y + es.h + 25, "1"); d.texto(es.cx + 9, sa.y - 11, "*")
    d.relacion([(pr.cx, pr.y + pr.h), (pr.cx, lp.y)], inicio="rombo-negro", fin="abierta")
    d.texto(pr.cx + 9, pr.y + pr.h + 25, "1"); d.texto(pr.cx + 9, lp.y - 11, "1..3")
    y2 = lp.y + 44
    d.relacion([(lp.x + lp.w, y2), (ej.x, y2)], fin="abierta")
    d.texto(lp.x + lp.w + 6, y2 - 6, "*"); d.texto(ej.x - 24, y2 - 6, "1")
    d.texto((lp.x + lp.w + ej.x) / 2, y2 + 16, "lleva", 12, "middle", cursiva=True)
    d.relacion([(li.cx, li.y + li.h), (li.cx, ej.y)], inicio="rombo-negro")
    d.texto(li.cx + 9, li.y + li.h + 25, "1"); d.texto(li.cx + 8, ej.y - 8, "1..*")
    d.guardar(SAL / "biblio-dev-clases.svg")


def renovacion():
    d = Dibujo("BiblioUTN: clases que realizan «Renovar préstamo»")
    ui = d.clase(0, 0, "UIRenovarPrestamo", (), (
        "+ create()", "+ pedirLegajo()", "+ mostrarPrestamos(LP)", "+ pedirConfirmacion(LSel)",
        "+ mostrarConfirmacion(LSel)"), w=212)
    ct = d.clase(276, 0, "CTRLRenovarPrestamo", (), (
        "+ create()", "+ ingresarLegajo(legajo)", "+ elegirEjemplares(p, LSel)", "+ confirmar()"), w=222)
    bi = d.clase(594, 0, "BiblioUTN", ("- direccion: string", "- telefono: string"), (
        "+ getEstudiante(legajo)", "+ renovar(p, LSel, b)"), w=210)
    se = d.clase(0, 186, "CTRLSesion", (), ("+ getBibliotecario()",), w=190)
    pa = d.clase(318, 186, "PasarelaAlumnado", ("- url: string",), ("+ esRegular(legajo)",), w=190)
    bb = d.clase(0, 342, "Bibliotecario", ("- legajo: string", "- nombre: string"), (), w=190)
    es = d.clase(308, 342, "Estudiante", ("- legajo: string", "- nombre: string", "- email: string"),
                 ("+ getPrestamosPendientes()",), w=210)
    re = d.clase(0, 520, "Renovacion", ("- fechaAnterior: Date", "- fechaNueva: Date"),
                 ("+ create(anterior, nueva, b)",), w=200)
    pr = d.clase(308, 520, "Prestamo", ("- numero: int", "- fecha: Date"),
                 ("+ renovarLinea(l, b)", "+ tienePendientes()"), w=210)
    tp = d.clase(602, 548, "TipoPrestamo", ("- nombre: string", "- dias: int"),
                 ("+ calcularFechaLimite(fecha)",), w=202)
    lp = d.clase(298, 704, "LineaPrestamo", ("- fechaLimite: Date", "- fechaDevolucion: Date"),
                 ("+ getFechaLimite()", "+ estaVencida()", "+ puedeRenovarse()", "+ renovar(fechaNueva, b)"), w=230)
    ej = d.clase(602, 714, "Ejemplar", ("- codigoInventario: string", "- estado: string"), (), w=202)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (bi.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(bi.x - 24, y - 6, "1")
    # el controlador consulta la sesión y al otro sistema
    ys = se.y + 32
    d.relacion([(292, ct.y + ct.h), (292, ys), (se.x + se.w, ys)], fin="abierta")
    d.texto(299, ct.y + ct.h + 16, "1"); d.texto(se.x + se.w + 16, ys - 7, "1")
    d.relacion([(pa.cx, ct.y + ct.h), (pa.cx, pa.y)], fin="abierta")
    d.texto(pa.cx + 8, ct.y + ct.h + 16, "1"); d.texto(pa.cx + 9, pa.y - 11, "1")
    d.texto(pa.cx + 26, pa.y - 24, "consulta", 12, cursiva=True)
    d.relacion([(60, se.y + se.h), (60, bb.y)], fin="abierta")
    d.texto(68, se.y + se.h + 16, "1"); d.texto(69, bb.y - 11, "1")
    d.texto(68, (se.y + se.h + bb.y) / 2 + 4, "autenticó a", 12, cursiva=True)
    # composiciones de la clase principal
    d.relacion([(610, bi.y + bi.h), (610, 306), (160, 306), (160, bb.y)], inicio="rombo-negro")
    d.texto(592, bi.y + bi.h + 16, "1"); d.texto(168, bb.y - 8, "*")
    ye = es.y + 40
    d.relacion([(650, bi.y + bi.h), (650, ye), (es.x + es.w, ye)], inicio="rombo-negro")
    d.texto(659, bi.y + bi.h + 25, "1"); d.texto(es.x + es.w + 6, ye - 6, "*")
    yp = pr.y + 14
    d.relacion([(690, bi.y + bi.h), (690, yp), (pr.x + pr.w, yp)], inicio="rombo-negro")
    d.texto(699, bi.y + bi.h + 25, "1"); d.texto(pr.x + pr.w + 6, yp - 6, "*")
    d.relacion([(750, bi.y + bi.h), (750, tp.y)], inicio="rombo-negro")
    d.texto(759, bi.y + bi.h + 25, "1"); d.texto(758, tp.y - 8, "1..*")
    # préstamo y sus partes
    d.relacion([(pr.cx, es.y + es.h), (pr.cx, pr.y)])
    d.texto(pr.cx + 8, es.y + es.h + 16, "1"); d.texto(pr.cx + 8, pr.y - 8, "*")
    d.texto(pr.cx - 8, (es.y + es.h + pr.y) / 2 + 4, "pide", 12, "end", cursiva=True)
    y3 = tp.y + 58
    d.relacion([(pr.x + pr.w, y3), (tp.x, y3)], fin="abierta")
    d.texto(pr.x + pr.w + 6, y3 - 6, "*"); d.texto(tp.x - 24, y3 - 6, "1")
    d.texto((pr.x + pr.w + tp.x) / 2, y3 + 16, "es de", 12, "middle", cursiva=True)
    d.relacion([(pr.cx, pr.y + pr.h), (pr.cx, lp.y)], inicio="rombo-negro", fin="abierta")
    d.texto(pr.cx + 9, pr.y + pr.h + 25, "1"); d.texto(pr.cx + 9, lp.y - 11, "1..3")
    y4 = lp.y + 48
    d.relacion([(lp.x + lp.w, y4), (ej.x, y4)], fin="abierta")
    d.texto(lp.x + lp.w + 6, y4 - 6, "*"); d.texto(ej.x - 24, y4 - 6, "1")
    d.texto((lp.x + lp.w + ej.x) / 2, y4 + 16, "lleva", 12, "middle", cursiva=True)
    d.relacion([(lp.x, y4), (re.cx, y4), (re.cx, re.y + re.h)], inicio="rombo-negro", fin="abierta")
    d.texto(lp.x - 30, y4 - 8, "1"); d.texto(re.cx + 9, re.y + re.h + 22, "0..2")
    d.relacion([(re.cx, re.y), (re.cx, bb.y + bb.h)], fin="abierta")
    d.texto(re.cx + 9, re.y - 8, "*"); d.texto(re.cx + 9, bb.y + bb.h + 22, "1")
    d.texto(re.cx - 8, (bb.y + bb.h + re.y) / 2 + 4, "la hizo", 12, "end", cursiva=True)
    d.guardar(SAL / "biblio-ren-clases.svg")


def observer():
    d = Dibujo("BiblioUTN: aviso de ejemplar disponible resuelto con el patrón Observer")
    li = d.clase(0, 0, "Libro", ("- titulo: string",), (
        "+ suscribir(o: Observador)", "+ desuscribir(o: Observador)", "+ ejemplarDisponible()",
        "+ cantidadDisponibles()", "- notificar()"), w=250)
    ob = d.clase(440, 18, "Observador", (), ("+ actualizar(l: Libro)",), estereotipo="interface", w=200)
    es = d.clase(0, 236, "Estudiante", ("- nombre: string", "- email: string"), (), w=170)
    y = ob.y + 40
    d.relacion([(li.x + li.w, y), (ob.x, y)], fin="abierta")
    d.texto(li.x + li.w + 6, y - 6, "1"); d.texto(ob.x - 24, y - 6, "*")
    d.texto((li.x + li.w + ob.x) / 2 - 24, y - 6, "notifica a", 12, "middle", cursiva=True)
    d.texto(ob.x - 14, y + 18, "- observadores", 13, "end")
    d.relacion([(es.cx, li.y + li.h), (es.cx, es.y)], fin="abierta")
    d.texto(es.cx + 9, li.y + li.h + 16, "*"); d.texto(es.cx + 9, es.y - 11, "*")
    d.texto(es.cx + 14, (li.y + li.h + es.y) / 2 + 4, "en espera", 12, cursiva=True)
    xs = (230, 396, 560, 742)
    nombres = ("AvisoCorreo", "AvisoApp", "PanelEstadisticas", "AvisoWhatsApp")
    yb, yc = 180, 236
    cajas = []
    for x, n in zip(xs, nombres):
        cajas.append(d.clase(x, yc, n, (), ("+ actualizar(l: Libro)",), w=150 if n != "PanelEstadisticas" else 164))
    for i, c in enumerate(cajas):
        d.linea([(c.cx, c.y), (c.cx, yb)], guion=True)
    d.linea([(cajas[0].cx, yb), (cajas[-1].cx, yb)], guion=True)
    d.relacion([(ob.cx, yb), (ob.cx, ob.y + ob.h)], fin="triangulo", guion=True)
    d.nota(566, 330, ["Se agrega después,", "sin tocar Libro"], hacia=(cajas[3].cx, cajas[3].y + cajas[3].h))
    d.nota(0, 330, ["for (Observador o in observadores)", "    o.actualizar(this);"])
    d.guardar(SAL / "biblio-observer.svg")


if __name__ == "__main__":
    clases()
    devolucion()
    renovacion()
    observer()
