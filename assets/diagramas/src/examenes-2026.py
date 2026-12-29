"""Casos de uso, tarjetas CRC e informe de los exámenes sumados en diciembre de 2026: bicicletas, NodoCircular, viajes compartidos y repuestos."""
import importlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
ex = importlib.import_module("examenes")
cu, pila, papel, arbol, hoja, extiende = ex.cu, ex.pila, ex.papel, ex.arbol, ex.hoja, ex.extiende


def incluye(origen, destino, x=0):
    """Flecha «include» entre dos casos vecinos de la columna."""
    def dibujar(d, e):
        a, b = e[origen], e[destino]
        s = 1 if b.cy > a.cy else -1
        d.relacion([(a.cx + x, a.cy + s * a.ry), (b.cx + x, b.cy - s * b.ry)], fin="abierta", guion=True)
        d.texto(a.cx + x + 9, (a.cy + b.cy) / 2 + 4, "«include»", 12)
    return dibujar


def juntos(*fs):
    def dibujar(d, e):
        for f in fs:
            f(d, e)
    return dibujar


def casos(*pares):
    return [(k, t if isinstance(t, list) else [t]) for k, t in pares]


def bicicletas():
    cu.diagrama("Alquiler de vehículos de la Facultad: diagrama de casos de uso", "Servicio de alquiler",
                casos(("reg", "Registrarse"), ("aut", "Autenticarse"), ("mes", "Registrar mantenimiento de estación"), ("con", "Consultar estaciones"),
                      ("res", "Reservar vehículo"), ("ret", "Retirar vehículo"), ("fin", "Finalizar viaje"), ("rep", "Reportar problema"),
                      ("ven", "Vencer reserva"), ("vrp", "Consultar vehículos reportados"), ("man", "Registrar mantenimiento de vehículo"),
                      ("hab", "Habilitar vehículo"), ("usu", "Habilitar usuario"), ("adm", "Administrar estaciones y vehículos")),
                [("Internauta", .5, ["reg", "aut"]), ("Usuario", 5.3, ["con", "res", "ret", "fin", "rep"]), ("Tiempo", 9.2, ["ven"])],
                [(("Encargado de", "estaciones"), 2.4, ["mes", "con"]), (("Técnico de", "mantenimiento"), 11, ["vrp", "man", "hab"]),
                 ("Administrador", 14, ["usu", "adm"])],
                "bici-cu.svg", ancho_sistema=320, saltos={"res": 20, "rep": 24},
                extra=juntos(incluye("res", "con"), extiende("rep", "fin", "hay un inconveniente")))
    pila("Alquiler de vehículos: tarjetas CRC de ServicioAlquiler, Usuario, Estacion, Vehiculo y Reserva", "bici-crc.svg", [
        ("ServicioAlquiler", "representar al servicio y llevar el registro de las reservas.", [
            ("Conocer sus estaciones", "Estacion"), ("Conocer cuántos minutos dura una reserva", None),
            ("Registrar una reserva si el vehículo sigue disponible", "Vehiculo, Usuario")]),
        ("Usuario", "representar a quien usa el servicio y decir si puede reservar.", [
            ("Conocer sus datos y si está habilitado", None), ("Determinar si puede reservar", "Reserva, Viaje"),
            ("Agregar una reserva a su nombre", "Reserva")]),
        ("Estacion", "alojar vehículos y decir cuáles se pueden usar.", [
            ("Conocer su nombre y su ubicación", None), ("Informar sus vehículos disponibles", "Vehiculo")]),
        ("Vehiculo", "saber en qué situación está.", [
            ("Conocer su código y su estado", None), ("Determinar si está disponible", None), ("Quedar reservado", None)]),
        ("Reserva", "guardar un vehículo para un usuario durante un tiempo.", [
            ("Conocer su número, su fecha y su estado", None), ("Conocer el vehículo y la estación donde se retira", "Vehiculo, Estacion"),
            ("Conocer hasta qué hora vale", None), ("Determinar si está pendiente", None)])])


def nodocircular():
    cu.diagrama("NodoCircular: diagrama de casos de uso", "NodoCircular",
                casos(("reg", "Registrarse"), ("aut", "Autenticarse"), ("con", "Consultar equipos disponibles"), ("res", "Reservar equipo"),
                      ("can", "Cancelar reserva"), ("ret", "Retirar equipo"), ("dev", "Devolver equipo"), ("fal", "Informar falla"),
                      ("act", "Actualizar habilitaciones"), ("exp", "Expirar reservas sin retiro"), ("ven", "Vencer reservas sin devolver"),
                      ("rev", "Registrar revisión"), ("fin", "Registrar fin de mantenimiento"),
                      ("est", "Administrar estaciones"), ("equ", "Administrar equipos"), ("cat", "Administrar categorías")),
                [("Internauta", .5, ["reg", "aut"]), (("Miembro de la", "comunidad"), 5.2, ["con", "res", "can", "ret", "dev", "fal"]),
                 ("Tiempo", 10.8, ["act", "exp", "ven"])],
                [(("Servicio de", "casilleros"), 6.3, ["ret", "dev"]), ("Técnico", 12.4, ["rev", "fin"]), ("Administrador", 15.1, ["est", "equ", "cat"])],
                "nodo-cu.svg", ancho_sistema=310, saltos={"res": 20, "fal": 24},
                extra=juntos(incluye("res", "con"), extiende("fal", "dev", "hay daños o fallas")))
    pila("NodoCircular: tarjetas CRC de Reserva y Equipo", "nodo-crc.svg", [
        ("Reserva", "seguir el préstamo de un equipo, desde que se pide hasta que se cierra.", [
            ("Conocer su número, su período y su estado", None), ("Conocer el equipo reservado", "Equipo"),
            ("Determinar si es un préstamo vigente", None), ("Registrar la devolución con su descripción", "Devolucion, Equipo")]),
        ("Equipo", "saber qué es, dónde se guarda y si se puede prestar.", [
            ("Conocer su identificador y su condición operativa", None), ("Conocer su categoría", "Categoria"),
            ("Conocer la estación donde se guarda", "Estacion"), ("Quedar pendiente de revisión", None)])])


def viajes():
    cu.diagrama("Viajes compartidos: diagrama de casos de uso", "Viajes compartidos",
                casos(("reg", "Registrarse"), ("aut", "Autenticarse"), ("veh", "Administrar vehículos"), ("pub", "Publicar viaje"),
                      ("men", "Enviar mensaje"), ("bus", "Buscar viajes"), ("par", "Confirmar participación"), ("cal", "Calificar a los participantes"),
                      ("sus", "Suspender usuario"), ("pbl", "Administrar publicidad")),
                [("Internauta", .5, ["reg", "aut"]), ("Conductor", 3, ["veh", "pub", "men"])],
                [("Pasajero", 5.2, ["men", "bus", "par", "cal"]), ("Administrador", 8.5, ["sus", "pbl"])], "via-cu.svg", ancho_sistema=290)
    pila("Viajes compartidos: tarjetas CRC de Viaje, Vehiculo y Ciudad", "via-crc.svg", [
        ("Viaje", "reunir lo que ofrece quien conduce y a quién se lo ofrece.", [
            ("Conocer su número, su fecha y hora de salida y sus vacantes", None), ("Conocer de dónde sale y a dónde llega", "Ciudad"),
            ("Conocer quién conduce y con qué vehículo", "Persona, Vehiculo"), ("Conocer quiénes lo pueden ver", "Visibilidad"),
            ("Conocer si admite mascotas y menores", None)]),
        ("Vehiculo", "saber cuánta gente puede llevar.", [
            ("Conocer su patente, su modelo y sus asientos", None), ("Calcular los asientos libres, sin contar a quien conduce", None)]),
        ("Ciudad", "ubicar los extremos de un viaje.", [
            ("Conocer su nombre, su provincia y sus coordenadas", None), ("Calcular la distancia a otra ciudad", "Ciudad")])])


def motos():
    cu.diagrama("Repuestos de motos: diagrama de casos de uso", "Inventario de repuestos",
                casos(("aut", "Autenticarse"), ("ver", "Verificar pedido recibido"), ("alm", "Almacenar producto"),
                      ("ven", "Registrar venta"), ("pro", "Registrar provisión a talleres"), ("con", "Consultar repuestos"),
                      ("rep", "Administrar repuestos"), ("ped", "Programar pedido"), ("dem", "Generar informe de demanda")),
                [("Internauta", 0, ["aut"]), (("Empleado", "del sector"), 2.2, ["ver", "alm"]), (("Empleado de", "atención al público"), 4.6, ["ven", "pro", "con"])],
                [("Jefe del sector", 6.6, ["con", "rep", "ped", "dem"])], "mot-cu.svg", ancho_sistema=290, distancia=130)
    papel("Diseño impreso del informe de demanda de repuestos", "mot-papel.svg", [
        "REPUESTOS DE MOTOS                                         Página: 9(3) de 9(3)",
        "         DEMANDA DE REPUESTOS - Del 99/99/9999 al 99/99/9999",
        "Emitido: 99/99/9999",
        "-",
        "Demanda: X(5)",
        "    N.º de pieza   Descripción            Clientes  Taller  Total  Stock  Alcanza",
        "    X(12)          X(20)                     9(4)    9(4)   9(5)   9(5)  9(3) días",
        "    X(12)          X(20)                     9(4)    9(4)   9(5)   9(5)  9(3) días",
        "                                  Unidades del grupo:      9(6)",
        "",
        "Demanda: X(5)",
        "    X(12)          X(20)                     9(4)    9(4)   9(5)   9(5)  9(3) días",
        "                                  Unidades del grupo:      9(6)",
        "-",
        "                                  TOTAL DE UNIDADES:       9(7)"], 84)
    rep = ("Repuesto", "k veces", [hoja("N.º de pieza"), hoja("Descripción"), hoja("Unidades vendidas a clientes"), hoja("Unidades provistas al taller"),
                                   hoja("Total"), hoja("Stock"), hoja("Días que alcanza")])
    nivel = ("Nivel de\ndemanda", "m veces", [("Cabecera", "1 vez", [hoja("Nivel")]), ("Cuerpo", "1 vez", [rep]), ("Pie", "1 vez", [hoja("Unidades del grupo")])])
    arbol("Warnier del informe de demanda de repuestos", "mot-warnier.svg", ("Demanda de\nrepuestos", "", [
        ("Cabecera", "1 vez", [hoja("Desde"), hoja("Hasta"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]), ("Cuerpo", "1 vez", [nivel])])]),
        ("Pie", "1 vez", [hoja("Total de unidades")])]))


if __name__ == "__main__":
    bicicletas()
    nodocircular()
    viajes()
    motos()
