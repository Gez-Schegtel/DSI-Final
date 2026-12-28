"""GrowStronger: diagrama de clases de la realización de «Contratar servicio»."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def clases():
    d = Dibujo("GrowStronger: clases que realizan «Contratar servicio»")
    ui = d.clase(0, 0, "UIContratarServicio", (), (
        "+ create()", "+ mostrarTratamientos(LT)", "+ pedirDatosPersonales()", "+ pedirDatosMedicos()",
        "+ pedirFormaPago()", "+ mostrarResumen(resumen)", "+ mostrarConfirmacion(s)"), w=205)
    ct = d.clase(262, 0, "CTRLContratarServicio", (), (
        "+ create()", "+ elegirTratamiento(t)", "+ ingresarDatosPersonales(dp)", "+ ingresarDatosMedicos(dm)",
        "+ ingresarFormaPago(dfp)", "+ confirmar()"), w=230)
    gr = d.clase(566, 0, "GrowStronger", ("- nombre: string", "- email: string"), (
        "+ getTratamientos()", "+ tieneSolicitudEnCurso(dni)", "+ agregarSolicitud(dp, dm, dfp, t)"), w=240)
    po = d.clase(0, 232, "PasarelaObraSocial", ("- url: string",), ("+ verificarAfiliado(nombre, nro)",), w=226)
    pp = d.clase(272, 232, "PasarelaPago", ("- url: string",), ("+ verificarFormaPago(dfp)",), w=210)
    cl = d.clase(586, 206, "Cliente", ("- nombreApellido: string", "- dni: int", "- celular: string", "- email: string",
                                       "- obraSocial: string", "- nroAfiliado: string"), ("+ create(dp)",), w=196)
    so = d.clase(272, 430, "Solicitud", ("- numero: int", "- fecha: Date", "- estado: string"),
                 ("+ create(c, t, fm, fp)",), w=210)
    fm = d.clase(0, 430, "FichaMedica", ("- antecedentes: string", "- detalleCaida: string"),
                 ("+ create(dm)", "+ estaCompleta()"), w=190)
    fp = d.clase(272, 640, "FormaPago", ("- tipo: string", "- titular: string", "- referencia: string"),
                 ("+ create(dfp)",), w=210)
    tr = d.clase(586, 610, "Tratamiento", ("- nombre: string", "- insumos: string", "- modoUso: string",
                                           "- precioMensual: decimal", "- precioTrimestral: decimal"),
                 ("+ getPrecio(membresia)",), w=196)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (gr.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(gr.x - 24, y - 6, "1")
    # pasarelas
    yb = 190
    d.relacion([(ct.cx, ct.y + ct.h), (ct.cx, pp.y)], fin="abierta")
    d.relacion([(ct.cx - 40, ct.y + ct.h), (ct.cx - 40, yb), (po.cx, yb), (po.cx, po.y)], fin="abierta")
    d.texto(ct.cx + 7, ct.y + ct.h + 16, "1"); d.texto(ct.cx + 9, pp.y - 12, "1")
    d.texto(ct.cx - 52, ct.y + ct.h + 16, "1"); d.texto(po.cx + 9, po.y - 12, "1")
    d.texto(po.cx + 60, yb - 6, "consulta", 12, cursiva=True)
    # composición de la clase principal
    d.relacion([(cl.cx, gr.y + gr.h), (cl.cx, cl.y)], inicio="rombo-negro")
    d.texto(cl.cx + 9, gr.y + gr.h + 25, "1"); d.texto(cl.cx + 8, cl.y - 8, "*")
    xs = 534
    d.relacion([(gr.x + 14, gr.y + gr.h), (gr.x + 14, 150), (xs, 150), (xs, 404), (so.cx, 404), (so.cx, so.y)], inicio="rombo-negro")
    d.texto(gr.x + 23, gr.y + gr.h + 25, "1"); d.texto(so.cx + 8, so.y - 8, "*")
    d.texto(so.cx + 60, 398, "recibe", 12, cursiva=True)
    xb = 794
    yt = tr.y + 60
    d.relacion([(xb, gr.y + gr.h), (xb, yt), (tr.x + tr.w, yt)], inicio="rombo-negro")
    d.texto(xb + 7, gr.y + gr.h + 25, "1"); d.texto(xb + 6, yt + 4, "1..*")
    d.texto(xb + 6, 440, "ofrece", 12, cursiva=True)
    # solicitud
    y1 = so.y + 34
    d.relacion([(so.x + so.w, y1), (cl.cx, y1), (cl.cx, cl.y + cl.h)], fin="abierta")
    d.texto(so.x + so.w + 6, y1 - 6, "*"); d.texto(cl.cx + 9, cl.y + cl.h + 22, "1")
    d.texto((so.x + so.w + cl.cx) / 2, y1 - 6, "la hace", 12, "middle", cursiva=True)
    y2 = so.y + 86
    d.relacion([(so.x + so.w, y2), (tr.cx, y2), (tr.cx, tr.y)], fin="abierta")
    d.texto(so.x + so.w + 6, y2 - 6, "*"); d.texto(tr.cx + 9, tr.y - 12, "1")
    d.texto((so.x + so.w + tr.cx) / 2, y2 - 6, "pide", 12, "middle", cursiva=True)
    y3 = so.y + 50
    d.relacion([(so.x, y3), (fm.x + fm.w, y3)], inicio="rombo-negro", fin="abierta")
    d.texto(so.x - 30, y3 - 8, "1"); d.texto(fm.x + fm.w + 14, y3 - 8, "1")
    d.relacion([(so.cx, so.y + so.h), (so.cx, fp.y)], inicio="rombo-negro", fin="abierta")
    d.texto(so.cx + 9, so.y + so.h + 25, "1"); d.texto(so.cx + 9, fp.y - 12, "1")
    d.guardar(SAL / "grow-clases.svg")


if __name__ == "__main__":
    clases()
