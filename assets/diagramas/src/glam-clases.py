"""Glam Eventos: diagrama de clases de la realización de «Solicitar cita»."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def clases():
    d = Dibujo("Glam Eventos: clases que realizan «Solicitar cita»")
    ui = d.clase(0, 0, "UISolicitarCita", (), (
        "+ create()", "+ mostrarTurnos(LTD)", "+ pedirDatos(LTE, LS)", "+ mostrarLugares(LLD)",
        "+ mostrarResumen(resumen)", "+ mostrarConfirmacion(c)"), w=205)
    ct = d.clase(262, 0, "CTRLSolicitarCita", (), (
        "+ create()", "+ elegirTurno(t)", "+ ingresarDatos(contacto, datos)", "+ elegirLugares(LE)", "+ confirmar()"), w=230)
    gl = d.clase(552, 0, "GlamEventos", ("- nombre: string", "- email: string"), (
        "+ getTurnosDisponibles()", "+ getTiposEvento()", "+ getServicios()",
        "+ getLugaresDisponibles(fecha, cantidad)", "+ agregarCita(contacto, datos, LE, t)"), w=282)
    tu = d.clase(0, 262, "Turno", ("- fechaHora: DateTime", "- disponible: boolean"),
                 ("+ estaDisponible()", "+ reservar()"), w=180)
    ci = d.clase(286, 262, "Cita", ("- numero: int", "- fechaSolicitud: Date", "- estado: string"),
                 ("+ create(i, e, t)",), w=182)
    it = d.clase(584, 262, "Interesado", ("- nombre: string", "- email: string", "- telefono: string"),
                 ("+ create(contacto)",), w=170)
    ev = d.clase(274, 446, "Evento", ("- fecha: Date", "- cantidadPersonas: int"),
                 ("+ create(tipo, fecha, cantidad)", "+ agregarServicio(s)", "+ agregarLugar(l)"), w=206)
    lu = d.clase(0, 660, "Lugar", ("- nombre: string", "- direccion: string", "- capacidad: int",
                                   "- fechasOcupadas: List<Date>"),
                 ("+ tieneCapacidad(cantidad)", "+ estaLibre(fecha)"), w=205)
    se = d.clase(290, 660, "Servicio", ("- nombre: string", "- descripcion: string"), (), w=174)
    te = d.clase(584, 660, "TipoEvento", ("- nombre: string", "- categoria: string"), (), w=170)

    # UI - CTRL - clase principal
    d.relacion([ui.der(.3), (ct.x, ui.y + ui.h * .3)])
    y = ui.y + ui.h * .3
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (gl.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(gl.x - 24, y - 6, "1")

    # composición: turno y cita
    yb = 214
    px = gl.x + 60
    d.relacion([(px, gl.y + gl.h), (px, yb), (tu.cx, yb), (tu.cx, tu.y)], inicio="rombo-negro")
    d.linea([(ci.cx, yb), (ci.cx, ci.y)])
    d.texto(px + 8, gl.y + gl.h + 26, "1")
    d.texto(tu.cx + 7, tu.y - 8, "1..*"); d.texto(ci.cx + 7, ci.y - 8, "*")
    d.texto(tu.cx + 60, yb - 6, "ofrece", 12, cursiva=True)
    d.texto(ci.cx + 40, yb - 6, "registra", 12, cursiva=True)
    # composición: interesado
    px2 = it.cx
    d.relacion([(px2, gl.y + gl.h), (px2, it.y)], inicio="rombo-negro")
    d.texto(px2 + 8, gl.y + gl.h + 26, "1"); d.texto(px2 + 7, it.y - 8, "*")
    # composición: catálogo (por la derecha y por abajo)
    xb, yy = 812, 842
    px3 = xb
    d.relacion([(px3, gl.y + gl.h), (px3, yy), (lu.cx, yy), (lu.cx, lu.y + lu.h)], inicio="rombo-negro")
    d.texto(px3 + 7, gl.y + gl.h + 26, "1")
    d.linea([(se.cx, yy), (se.cx, se.y + se.h)])
    d.linea([(te.cx, yy), (te.cx, te.y + te.h)])
    for c in (lu, se, te):
        d.texto(c.cx + 7, c.y + c.h + 16, "1..*")
    d.texto(px3 - 8, 560, "ofrece", 12, "end", cursiva=True)

    # cita con turno, interesado y evento
    y = 300
    d.relacion([(ci.x, y), (tu.x + tu.w, y)], fin="abierta")
    d.texto(ci.x - 24, y - 6, "0..1"); d.texto(tu.x + tu.w + 16, y - 6, "1")
    d.texto((ci.x + tu.x + tu.w) / 2, y + 16, "ocupa", 12, "middle", cursiva=True)
    d.relacion([(ci.x + ci.w, y), (it.x, y)], fin="abierta")
    d.texto(ci.x + ci.w + 6, y - 6, "1..*"); d.texto(it.x - 24, y - 6, "1")
    d.texto((ci.x + ci.w + it.x) / 2, y + 16, "la pide", 12, "middle", cursiva=True)
    d.relacion([(ci.cx, ci.y + ci.h), (ci.cx, ev.y)], inicio="rombo-negro", fin="abierta")
    d.texto(ci.cx + 8, ci.y + ci.h + 26, "1"); d.texto(ci.cx + 8, ev.y - 8, "1")
    d.texto(ci.cx - 8, (ci.y + ci.h + ev.y) / 2 + 4, "para", 12, "end", cursiva=True)

    # evento con lugar, servicio y tipo
    y = ev.y + ev.h * .6
    d.relacion([(ev.x, y), (lu.cx, y), (lu.cx, lu.y)], fin="abierta")
    d.texto(ev.x - 10, y - 6, "*"); d.texto(lu.cx + 7, lu.y - 12, "1..*")
    d.texto(lu.cx + 14, y - 6, "alternativas", 12, cursiva=True)
    d.relacion([(ev.x + ev.w, y), (te.cx, y), (te.cx, te.y)], fin="abierta")
    d.texto(ev.x + ev.w + 6, y - 6, "*"); d.texto(te.cx + 7, te.y - 12, "1")
    d.texto(te.cx - 12, y - 6, "es de", 12, "end", cursiva=True)
    d.relacion([(ev.cx, ev.y + ev.h), (ev.cx, se.y)], fin="abierta")
    d.texto(ev.cx + 8, ev.y + ev.h + 16, "*"); d.texto(ev.cx + 8, se.y - 12, "1..*")
    d.texto(ev.cx - 8, (ev.y + ev.h + se.y) / 2 + 4, "incluye", 12, "end", cursiva=True)
    d.guardar(SAL / "glam-clases.svg")


if __name__ == "__main__":
    clases()
