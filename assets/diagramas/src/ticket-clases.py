"""DevTrack: diagrama de clases de «Registrar ticket»."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

SAL = AQUI.parent


def clases():
    d = Dibujo("DevTrack: clases que realizan «Registrar ticket»")
    ui = d.clase(0, 0, "UIRegistrarTicket", (), (
        "+ create()", "+ pedirDatos(LPr, LPri)", "+ mostrarResumen(resumen)", "+ mostrarConfirmacion(t)"), w=205)
    ct = d.clase(262, 0, "CTRLRegistrarTicket", (), (
        "+ create()", "+ ingresarDatos(desc, pr, pri, enlace)", "+ confirmar()"), w=250)
    de = d.clase(590, 0, "DevTrack", ("- nombre: string", "- prioridades: List<string>"), (
        "+ getPrioridades()", "+ agregarTicket(desc, pr, pri, enlace, d)"), w=262)
    se = d.clase(0, 190, "CTRLSesion", (), ("+ getUsuario()",), w=160)
    pt = d.clase(262, 190, "PasarelaTrello", ("- url: string",), ("+ existeTarjeta(enlace)",), w=190)
    ds = d.clase(0, 370, "Desarrollador", ("- nombre: string", "- email: string"), ("+ getEquipo()",), w=176)
    ti = d.clase(262, 370, "Ticket", ("- numero: int", "- descripcion: string", "- prioridad: string",
                                      "- estado: string", "- enlaceTrello: string", "- fecha: Date"),
                 ("+ create(desc, pr, pri, enlace, d)",), w=236)
    pr = d.clase(628, 370, "Proyecto", ("- nombre: string", "- cliente: string"), (), w=170)
    eq = d.clase(300, 600, "Equipo", ("- nombre: string",), ("+ getProyectos()",), w=160)
    y = 40
    d.relacion([(ui.x + ui.w, y), (ct.x, y)])
    d.texto(ui.x + ui.w + 6, y - 6, "1"); d.texto(ct.x - 12, y - 6, "1")
    d.relacion([(ct.x + ct.w, y), (de.x, y)], fin="abierta")
    d.texto(ct.x + ct.w + 6, y - 6, "1"); d.texto(de.x - 24, y - 6, "1")
    d.relacion([(ct.x + 95, ct.y + ct.h), (ct.x + 95, pt.y)], fin="abierta")
    d.texto(ct.x + 104, ct.y + ct.h + 16, "1"); d.texto(ct.x + 104, pt.y - 11, "1")
    d.relacion([(ct.x + 30, ct.y + ct.h), (ct.x + 30, 146), (se.cx, 146), (se.cx, se.y)], fin="abierta")
    d.texto(ct.x + 16, ct.y + ct.h + 16, "1"); d.texto(se.cx + 9, se.y - 11, "1")
    d.relacion([(se.cx, se.y + se.h), (se.cx, ds.y)], fin="abierta")
    d.texto(se.cx + 9, se.y + se.h + 16, "1"); d.texto(se.cx + 9, ds.y - 11, "1")
    d.texto(se.cx + 14, (se.y + se.h + ds.y) / 2 + 4, "autenticó a", 12, cursiva=True)
    # composiciones
    d.relacion([(620, de.y + de.h), (620, 330), (ti.cx, 330), (ti.cx, ti.y)], inicio="rombo-negro")
    d.texto(629, de.y + de.h + 25, "1"); d.texto(ti.cx + 8, ti.y - 8, "*")
    d.texto(ti.cx + 70, 324, "registra", 12, cursiva=True)
    xb, yb = 828, 716
    d.relacion([(xb, de.y + de.h), (xb, yb), (ds.x + 30, yb), (ds.x + 30, ds.y + ds.h)], inicio="rombo-negro")
    d.linea([(eq.cx, yb), (eq.cx, eq.y + eq.h)])
    d.texto(xb + 8, de.y + de.h + 25, "1"); d.texto(ds.x + 38, ds.y + ds.h + 16, "*"); d.texto(eq.cx + 8, eq.y + eq.h + 16, "1..*")
    # ticket
    y1 = ti.y + 40
    d.relacion([(ti.x, y1), (ds.x + ds.w, y1)], fin="abierta")
    d.texto(ti.x - 12, y1 - 6, "*"); d.texto(ds.x + ds.w + 14, y1 - 6, "0..1")
    d.texto((ti.x + ds.x + ds.w) / 2, y1 + 16, "asignado a", 12, "middle", cursiva=True)
    d.relacion([(ti.x + ti.w, y1), (pr.x, y1)], fin="abierta")
    d.texto(ti.x + ti.w + 6, y1 - 6, "*"); d.texto(pr.x - 24, y1 - 6, "1")
    d.texto((ti.x + ti.w + pr.x) / 2, y1 + 16, "es de", 12, "middle", cursiva=True)
    # equipo
    y2 = eq.y + 40
    d.relacion([(ds.x + 110, ds.y + ds.h), (ds.x + 110, y2), (eq.x, y2)], fin="abierta")
    d.texto(ds.x + 118, ds.y + ds.h + 16, "1..*"); d.texto(eq.x - 24, y2 - 6, "1")
    d.texto((ds.x + 110 + eq.x) / 2, y2 + 16, "integra", 12, "middle", cursiva=True)
    d.relacion([(eq.x + eq.w, y2), (pr.cx, y2), (pr.cx, pr.y + pr.h)], fin="abierta")
    d.texto(eq.x + eq.w + 6, y2 - 6, "1"); d.texto(pr.cx + 9, pr.y + pr.h + 22, "1..*")
    d.texto((eq.x + eq.w + pr.cx) / 2, y2 + 16, "trabaja en", 12, "middle", cursiva=True)
    d.guardar(SAL / "ticket-clases.svg")


if __name__ == "__main__":
    clases()
