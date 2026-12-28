"""Diagrama de clases del ejercicio 5 de la guía 2 (colectivos), con la disposición de la guía."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402

d = Dibujo("Empresa de colectivos de larga distancia: diagrama de clases del ejercicio 5 de la guía 2")
emp = d.clase(330, 0, "Empresa", [], ["+ addViaje()", "+ addPasajero()", "+ addParada()", "+ addVendedor()"], w=140)
via = d.clase(60, 160, "Viaje", ["- fechaHoraSalida: DateTime", "- fechaHoraLlegada: DateTime", "- precioBase: Money"],
              ["+ getDuracionHs()", "+ getOrigen()", "+ getDestino()", "+ getAsientosDisp()"], w=215)
pas = d.clase(560, 160, "Pasajero", ["- DNI: Integer", "- nombreYApellido: String"],
              ["+ getDNI()", "+ getNombreYApellido()", "+ getTodasReservas()", "+ reservar()"], w=195)
res = d.clase(440, 400, "Reserva", ["- fechaHoraReserva: DateTime", "- fechaHoraConfirm: DateTime",
                                    "- fechaHoraCancel: DateTime", "- nroPasaje: Integer", "- montoAbon: Money"],
              ["+ getEstado()"], w=225)
par = d.clase(40, 440, "Parada", ["- nombre: String", "- dirección: String", "- localidad: String", "- provincia: String"],
              ["+ getNombreYDirComp()"], w=175)
asi = d.clase(270, 480, "Asiento", ["- nro"], ["+ getEstado()"], w=110)
ven = d.clase(790, 400, "Vendedor", [], ["+ getReservasRealizadas()"], w=195)
vt = d.clase(690, 590, "VendedorTerminal", ["- nroVentanilla: Integer", "- nombreYApellido: String"], w=190)
ag = d.clase(910, 590, "AgenciaViaje", ["- CUIT: String", "- nombre: String"], w=130)


def ex(x, y, s, ancla="start"):
    d.texto(x, y, s, 13, ancla)


# Empresa conoce a todos (navegable hacia muchos)
d.relacion([(emp.x + 40, emp.y + emp.h), (emp.x + 40, 200), (via.x + via.w, 200)], fin="abierta")
ex(emp.x + 32, 126, "1", "end"); ex(via.x + via.w + 14, 192, "*"); ex(300, 218, "realiza")
d.relacion([(emp.x + 100, emp.y + emp.h), (emp.x + 100, 200), (pas.x, 200)], fin="abierta")
ex(emp.x + 108, 126, "1"); ex(pas.x - 14, 192, "*", "end"); ex(478, 218, "tiene")
d.relacion([(emp.x, 44), (10, 44), (10, 500), (par.x, 500)], fin="abierta")
ex(emp.x - 10, 38, "1", "end"); ex(par.x - 8, 492, "*", "end")
d.relacion([(emp.x + emp.w, 44), (ven.cx, 44), (ven.cx, ven.y)], fin="abierta")
ex(emp.x + emp.w + 10, 38, "1"); ex(ven.cx + 9, ven.y - 12, "*")
# Viaje
yb = via.y + via.h
for x, n in ((90, "origen"), (165, "destino")):
    d.linea([(x, yb), (x, par.y)])
    ex(x + 6, yb + 16, "*"); ex(x + 6, par.y - 6, "1"); ex(x + 6, (yb + par.y) / 2 + 5, n)
d.relacion([(250, yb), (250, 385), (asi.cx, 385), (asi.cx, asi.y)], inicio="rombo-negro")
ex(257, yb + 30, "1"); ex(asi.cx + 8, asi.y - 8, "*")
d.linea([(via.x + via.w, 260), (410, 260), (410, 430), (res.x, 430)])
ex(via.x + via.w + 8, 254, "1"); ex(res.x - 9, 424, "*", "end"); ex(416, 330, "para")
# Reserva
d.linea([(620, pas.y + pas.h), (620, res.y)])
ex(628, pas.y + pas.h + 16, "1"); ex(628, res.y - 7, "*"); ex(628, (pas.y + pas.h + res.y) / 2 + 5, "pertenece")
d.linea([asi.der(0.5), (res.x, asi.cy)])
ex(asi.x + asi.w + 7, asi.cy - 6, "1"); ex(res.x - 7, asi.cy - 6, "1", "end")
d.linea([(res.x + res.w, 432), (ven.x, 432)])
ex(res.x + res.w + 7, 426, "*"); ex(ven.x - 7, 426, "1", "end"); ex((res.x + res.w + ven.x) / 2, 450, "vende", "middle")
# Vendedor
for h, x in ((vt, ven.x + 60), (ag, ven.x + 140)):
    d.relacion([(h.cx, h.y), (h.cx, 540), (x, 540), (x, ven.y + ven.h)], fin="triangulo")
d.linea([(par.cx, par.y + par.h), (par.cx, vt.cy), (vt.x, vt.cy)])
ex(par.cx + 7, par.y + par.h + 16, "1"); ex(vt.x - 8, vt.cy - 6, "*", "end")
d.guardar(AQUI.parent / "g2-colectivos.svg")
