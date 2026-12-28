"""ColorMix (ejercicio extra 2026): layout y Warnier del informe para el gerente. SquatGym (TPI 2026): casos de uso de dos actores."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
g1 = importlib.import_module("g1-informes")
cu = importlib.import_module("cu")
informe, columnas, arbol, cab, pie, cue, pagina, linea = (
    g1.informe, g1.columnas, g1.arbol, g1.cab, g1.pie, g1.cue, g1.pagina, g1.linea)


def colormix():
    filas = columnas([(36, 50, "Puesto"), (96, 200, "Producto"), (306, 90, "Color"), (406, 104, "Presentación"), (520, 124, "Unidades")])
    tipo = [[(36, "Tipo de pintura:", "b"), (142, 170)], *filas, [(510, "Total del tipo", "e"), (520, 124)]]
    informe("ext-colormix.svg", "Layout de los productos más vendidos: corte por localidad y, adentro, por tipo de pintura, con total por tipo, por localidad y general",
            "ColorMix Distribuciones S.A.", [["Productos más vendidos por tipo de pintura"], ["del", (74, "desde"), "al", (74, "hasta")]],
            ["=", [(16, "Localidad:", "b"), (82, 220)], *tipo, "-", *tipo,
             "-", [(510, "Total de la localidad", "eb"), (520, 124)],
             "=", [(510, "Total general", "eb"), (520, 124)]])
    arbol("ext-colormix-warnier.svg", "Warnier-Orr de los productos más vendidos: la localidad agrupa afuera y el tipo de pintura, adentro",
          ("Más\nvendidos", "", [cab("Fecha desde", "Fecha hasta", "Fecha de emisión"),
                                 cue(pagina(("Localidad", "l veces", [
                                     cab("Nombre"),
                                     cue(("Tipo de\npintura", "t veces", [
                                         cab("Nombre"),
                                         cue(linea("Producto", "p", "Puesto", "Nombre", "Color", "Presentación", "Unidades")),
                                         pie("Total del tipo")])),
                                     pie("Total de la localidad")]))),
                                 pie("Total general")]))


def squatgym():
    def extra(d, e):
        for a, b, rotulo in (("pag", "rec", "«include»"), ("asi", "ver", "«include»")):
            x = e[a].cx
            d.relacion([(x, e[a].cy + e[a].ry), (x, e[b].cy - e[b].ry)], fin="abierta", guion=True)
            d.texto(x + 10, (e[a].cy + e[b].cy) / 2 + 4, rotulo, 12)
        x = e["des"].cx
        d.relacion([(x, e["des"].cy + e["des"].ry), (x, e["pag"].cy - e["pag"].ry)], fin="abierta", guion=True)
        d.texto(x + 10, (e["des"].cy + e["pag"].cy) / 2 - 3, "«extend»", 12)
        d.texto(x + 10, (e["des"].cy + e["pag"].cy) / 2 + 12, "[hay promoción vigente]", 12)
    cu.diagrama("SquatGym: casos de uso de la secretaria y del profesor", "SquatGym",
                [("ins", ["Registrar inscripción de alumno"]), ("des", ["Aplicar descuento o promoción"]),
                 ("pag", ["Registrar pago de cuota"]), ("rec", ["Emitir recibo digital"]),
                 ("rcl", ["Gestionar reclamo de pago"]), ("ven", ["Registrar venta del kiosco"]),
                 ("apr", ["Registrar asistencia de profesor"]), ("cro", ["Consultar cronograma de clases"]),
                 ("asi", ["Registrar asistencia en clase"]), ("ver", ["Verificar habilitación de alumno"]),
                 ("ree", ["Confirmar o rechazar reemplazo"]), ("obs", ["Registrar observaciones de jornada"]),
                 ("hor", ["Consultar horas trabajadas"])],
                [("Secretaria", 4, ["ins", "pag", "rcl", "ven", "apr", "cro"])],
                [("Profesor", 10.6, ["cro", "asi", "ree", "obs", "hor"])],
                "ext-squatgym-cu.svg", ancho_sistema=330, saltos={"pag": 26, "rec": 16, "ver": 16}, extra=extra)


if __name__ == "__main__":
    colormix()
    squatgym()
