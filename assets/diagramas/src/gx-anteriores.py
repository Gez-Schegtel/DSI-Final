"""Informes de los ejercicios que estuvieron en guías anteriores: envíos a morosos, recaudación del estacionamiento y existencias de repuestos."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
g1 = importlib.import_module("g1-informes")
informe, columnas, arbol, cab, pie, cue, pagina, linea, hoja = (
    g1.informe, g1.columnas, g1.arbol, g1.cab, g1.pie, g1.cue, g1.pagina, g1.linea, g1.hoja)
from uml import Dibujo  # noqa: E402


def etiqueta():
    d = Dibujo("Etiqueta autoadhesiva: número de cliente arriba a la derecha, nombre y apellido, dirección, código postal, localidad y provincia")
    d.rect(0, 0, 330, 128, radio=8)
    d.texto(196, 26, "Cliente nro.", 11)
    g1.cubeta(d, 260, 28, 54)
    g1.cubeta(d, 16, 54, 298, "nombre y apellido")
    g1.cubeta(d, 16, 80, 298, "dirección")
    g1.cubeta(d, 16, 106, 50, "CP")
    g1.cubeta(d, 76, 106, 118, "localidad")
    g1.cubeta(d, 204, 106, 110, "provincia")
    d.guardar(g1.SAL / "gx-etiqueta.svg")


def envios():
    c = columnas([(60, 380, "Dirección"), (460, 90, "Cartas")])
    bloque = [[(16, "Localidad:", "b"), (80, 200), (300, "Código postal:"), (384, 70)], *c, [(450, "Total de la localidad", "e"), (460, 90)]]
    informe("gx-envios.svg", "Layout del control de envíos: corte de control por localidad, con las direcciones ordenadas, total por localidad y total general",
            "Logo de la empresa", ["Control de cartas a clientes morosos"],
            ["=", *bloque, "-", *bloque, "=", [(450, "Total general", "eb"), (460, 90)]])
    arbol("gx-envios-warnier.svg", "Warnier-Orr del control de envíos, con corte de control por localidad",
          ("Control\nde envíos", "", [cab("Fecha de emisión"),
                                     cue(pagina(("Localidad", "l veces", [
                                         cab("Nombre", "Código postal"),
                                         cue(linea("Dirección", "d", "Calle y número", "Cantidad de cartas")),
                                         pie("Total de la localidad")]))),
                                     pie("Total general")]))


def recaudacion():
    com = columnas([(28, 70, "Número"), (108, 190, "Comercio"), (308, 210, "Dirección"), (528, 116, "Recaudado")])
    caj = columnas([(28, 70, "Número"), (308, 210, "Dirección"), (528, 116, "Recaudado")])
    ope = columnas([(28, 70, "Legajo"), (108, 190, "Operador"), (308, 210, "Zona y posta"), (528, 116, "Recaudado")])
    informe("gx-recaudacion.svg", "Layout de la recaudación mensual: tres secciones con columnas distintas, comercios adheridos, cajas municipales y operadores, cada una con su subtotal, y total del mes",
            "Municipalidad", ["Recaudación del estacionamiento medido:", (70, "mes"), "de", (50, "año")],
            ["=", [(16, "Comercios adheridos", "b")], *com, [(518, "Subtotal", "e"), (528, 116)],
             "-", [(16, "Caja municipal", "b")], *caj, [(518, "Subtotal", "e"), (528, 116)],
             "-", [(16, "Operadores EMI", "b")], *ope, [(518, "Subtotal", "e"), (528, 116)],
             "=", [(518, "Total del mes", "eb"), (528, 116)]])

    def seccion(n, letra, uno, *campos):
        return (n, "1 vez", [cue(linea(uno, letra, *campos)), pie("Subtotal")])
    arbol("gx-recaudacion-warnier.svg", "Warnier-Orr de la recaudación mensual: tres secciones distintas, cada una aparece una vez",
          ("Recaudación\ndel mes", "", [cab("Mes", "Año", "Fecha de emisión"),
                                       cue(pagina(
                                           seccion("Comercios\nadheridos", "c", "Comercio", "Número", "Nombre", "Dirección", "Recaudado"),
                                           seccion("Caja\nmunicipal", "j", "Caja", "Número", "Dirección", "Recaudado"),
                                           seccion("Operadores\nEMI", "o", "Operador", "Legajo", "Nombre", "Zona y posta", "Recaudado"))),
                                       pie("Total del mes")]))


def existencias():
    ancho, g1.ANCHO = g1.ANCHO, 980
    c = columnas([(16, 60, "Código"), (86, 180, "Descripción"), (276, 80, "Fecha factura"), (366, 80, "Nro. factura"), (456, 78, "Último precio"),
                  (544, 70, "Anterior"), (624, 70, "Compras"), (704, 70, "Utilizados"), (784, 70, "Actual"), (864, 100, "Valor")])
    informe("gx-existencias.svg", "Layout apaisado del resumen de existencias: diez columnas y un total general del valor",
            "Logo de la empresa", ["Resumen de existencias de repuestos: ejercicio", (60, "año")],
            ["=", [(699, "Existencias del ejercicio", "mb")], *c, "=", [(854, "Total general", "eb"), (864, 100)]])
    g1.ANCHO = ancho


def sidem():
    cols = [(16, 210, "Apellido y nombre"), (236, 90, "DNI"), (336, 90, "Patente"), (436, 104, "Estacionamientos"), (550, 94, "Bonificado")]
    enc = [(x + w / 2, t, "mb") for x, w, t in cols]
    persona, otra = [(x, w) for x, w, _ in cols], [(x, w) for x, w, _ in cols[2:]]
    informe("gx-sidem-beneficios.svg", "Layout del listado de beneficios por buen contribuyente: cada persona con sus patentes, la cantidad de estacionamientos y lo bonificado, y los totales del período",
            "Municipalidad", ["Beneficios por buen contribuyente del", (76, "desde"), "al", (76, "hasta")],
            ["=", enc, persona, otra, [(x + w / 2, "…", "m") for x, w, _ in cols], persona,
             "=", [(16, "Personas beneficiadas", "b"), (150, 60), (540, "Total bonificado", "eb"), (550, 94)]])
    arbol("gx-sidem-beneficios-warnier.svg", "Warnier-Orr del listado de beneficios: páginas, personas y, adentro de cada persona, sus patentes",
          ("Beneficios\ndel período", "", [cab("Desde", "Hasta", "Fecha de emisión"),
                                           cue(pagina(("Persona", "p veces", [
                                               hoja("Apellido y nombre"), hoja("DNI"),
                                               ("Vehículo", "v veces", [hoja("Patente"), hoja("Estacionamientos"), hoja("Importe bonificado")])]))),
                                           pie("Cantidad de personas", "Total bonificado")]))
    c = columnas([(16, 50, "Puesto"), (76, 80, "N° de box"), (166, 190, "Ubicación"), (366, 110, "Estacionamientos"), (486, 90, "Recaudado"), (586, 58, "% del mes")])
    informe("gx-sidem-boxes.svg", "Layout de los diez boxes que más recaudaron en el mes, ordenados de mayor a menor, con el porcentaje sobre el total del mes",
            "Municipalidad", ["Los 10 boxes que más recaudaron en", (70, "mes"), "de", (50, "año")],
            ["=", *c, "=", [(476, "Recaudación de todos los boxes en el mes", "eb"), (486, 90)]], paginado=False)
    arbol("gx-sidem-boxes-warnier.svg", "Warnier-Orr de los diez boxes que más recaudaron: el box se repite diez veces y no hay nivel de página",
          ("Boxes que más\nrecaudaron", "", [cab("Mes", "Año", "Fecha de emisión"),
                                             cue(linea("Box", "10", "Puesto", "N° de box", "Ubicación", "Estacionamientos", "Recaudado", "Porcentaje del mes")),
                                             pie("Recaudación del mes")]))


if __name__ == "__main__":
    etiqueta()
    envios()
    recaudacion()
    existencias()
    sidem()
