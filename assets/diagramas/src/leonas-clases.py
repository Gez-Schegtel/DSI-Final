"""Leonas del Sur: diagrama de clases. Sale de la resolución de la cátedra (2026), con las correcciones que se explican en la página."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def clases():
    d = Dibujo("Leonas del Sur: clases del club, con las que realizan «Registrar nueva jugadora». Persona es abstracta y de ella heredan Tutor, "
               "Jugadora y Manager; HistoriaJugadora une a cada jugadora con cada categoría")
    ui = d.clase(0, 0, "UIRegistrarJugadora", (), ("+ create()", "+ pedirDatos(LC)", "+ mostrarResumen(datos, cat)", "+ mostrarConfirmacion(j)"), w=222)
    ct = d.clase(282, 0, "CTRLRegistrarJugadora", (), ("+ create()", "+ ingresarDatos(datos, cat)", "+ confirmar()"), w=222)
    ld = d.clase(576, 0, "LDS", ("- razonSocial: string", "- cuit: string", "- direccion: string"), (
        "+ getCategorias()", "+ existeJugadora(dni)", "+ agregarJugadora(datos, tutor, cat)", "+ modificarCamiseta(j, nro)",
        "+ getJugadorasAlDia(cat, mes)"), w=270)
    se = d.clase(0, 196, "CTRLSesion", (), ("+ getUsuario()",), w=140)
    pe = d.clase(308, 262, "Persona", ("# nombre: string", "# apellido: string", "# dni: int", "# fechaNac: Date",
                                       "# telefono: string", "# mail: string"), (), w=170, abstracta=True)
    ma = d.clase(620, 282, "Manager", ("- fechaContratacion: Date",), (), w=190)
    tu = d.clase(0, 468, "Tutor", ("- parentesco: string",), ("+ addJugadora(j)",), w=160)
    ju = d.clase(268, 468, "Jugadora", ("- fechaIngreso: Date",), (
        "+ create(datos, tutor)", "+ setCategoria(desde, cat)", "+ cambiarCamiseta(nro, desde)", "+ pagoMes(mes)", "- addHistoria(h)"), w=250)
    ca = d.clase(620, 468, "Categoria", ("- nombre: string",), ("+ getHistorias()", "+ addHistoria(h)"), w=190)
    pa = d.clase(20, 704, "Pago", ("- mes: string", "- fechaPago: Date", "- importe: double", "- medioPago: string", "- estado: string"), (), w=180)
    hi = d.clase(590, 704, "HistoriaJugadora", ("- fechaDesde: Date", "- fechaHasta: Date", "- nroCamiseta: int", "- posicionHab: string",
                                                "- esRefuerzo: boolean"), ("+ create(…)", "+ cerrar(hasta)", "+ estaVigente()", "+ getJugadora()", "+ getCategoria()"), w=220)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (ld.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(ld.x - 22, y - 6, "1")
    d.relacion([(ct.x + 24, ct.y + ct.h), (ct.x + 24, 160), (se.cx, 160), (se.cx, se.y)], fin="abierta")
    d.texto(ct.x + 32, ct.y + ct.h + 16, "1"); d.texto(se.cx + 9, se.y - 8, "1")
    d.relacion([(40, se.y + se.h), (40, tu.y)], fin="abierta")
    d.texto(49, se.y + se.h + 16, "1"); d.texto(24, tu.y - 8, "1")
    d.texto(49, 352, "autenticó a", 12, cursiva=True)
    # composiciones de la clase principal
    d.relacion([(612, ld.y + ld.h), (612, 230), (pe.cx, 230), (pe.cx, pe.y)], inicio="rombo-negro")
    d.texto(621, ld.y + ld.h + 24, "1"); d.texto(pe.cx + 8, pe.y - 8, "1..*")
    d.relacion([(832, ld.y + ld.h), (832, ca.cy), (ca.x + ca.w, ca.cy)], inicio="rombo-negro")
    d.texto(840, ld.y + ld.h + 24, "1"); d.texto(ca.x + ca.w + 26, ca.cy + 18, "1..*")
    xb, yb = 880, 942
    d.relacion([(ld.x + ld.w, 60), (xb, 60), (xb, yb), (pa.cx, yb), (pa.cx, pa.y + pa.h)], inicio="rombo-negro")
    d.texto(ld.x + ld.w + 20, 54, "1"); d.texto(pa.cx + 8, pa.y + pa.h + 16, "*")
    # herencias
    d.relacion([(118, tu.y), (118, 316), (pe.x, 316)], fin="triangulo")
    d.relacion([(pe.cx, ju.y), (pe.cx, pe.y + pe.h)], fin="triangulo")
    d.relacion([(ma.x, 316), (pe.x + pe.w, 316)], fin="triangulo")
    # asociaciones
    y1 = tu.y + 40
    d.relacion([(tu.x + tu.w, y1), (ju.x, y1)], fin="abierta", inicio="abierta")
    d.texto(tu.x + tu.w + 14, y1 - 7, "1"); d.texto(ju.x - 14, y1 - 7, "1..*", ancla="end")
    d.relacion([(ma.cx, ma.y + ma.h), (ma.cx, ca.y)], fin="abierta")
    d.texto(ma.cx + 8, ma.y + ma.h + 16, "1..*"); d.texto(ma.cx + 10, ca.y - 8, "1..*")
    d.texto(ma.cx - 8, 402, "organiza", 12, "end", cursiva=True)
    y2 = 770
    d.relacion([(300, ju.y + ju.h), (300, y2), (pa.x + pa.w, y2)], fin="abierta")
    d.texto(308, ju.y + ju.h + 16, "1"); d.texto(pa.x + pa.w + 14, y2 - 7, "0..*")
    d.texto(250, y2 + 17, "realiza", 12, "middle", cursiva=True)
    d.relacion([(486, ju.y + ju.h), (486, y2), (hi.x, y2)], fin="abierta", inicio="abierta")
    d.texto(496, ju.y + ju.h + 20, "1"); d.texto(hi.x - 14, y2 - 7, "1..*", ancla="end")
    d.relacion([(ca.cx, ca.y + ca.h), (ca.cx, hi.y)], fin="abierta", inicio="abierta")
    d.texto(ca.cx + 10, ca.y + ca.h + 20, "1"); d.texto(ca.cx + 10, hi.y - 8, "*")
    d.guardar(SAL / "leonas-clases.svg")


if __name__ == "__main__":
    clases()
