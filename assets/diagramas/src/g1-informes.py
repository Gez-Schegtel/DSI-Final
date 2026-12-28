"""Informes impresos de la guía 1: layout con cubetas y diagrama de Warnier-Orr de cada uno."""
import importlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, ancho  # noqa: E402

warnier = importlib.import_module("warnier")
hoja, cubeta = warnier.hoja, warnier.cubeta
SAL = AQUI.parent
ANCHO = 660


def informe(archivo, alt, empresa, titulo, cuerpo, paginado=True, emitido=True):
    """titulo: lista de textos y cubetas (ancho, etiqueta) que se centran en un renglón.
    cuerpo: lista de renglones; cada uno es una lista de (x, texto[, "b"|"m"|"mb"|"e"|"eb"]) o (x, ancho, etiqueta) o una cadena:
    "=" línea gruesa, "-" línea de puntos, "" espacio."""
    d = Dibujo(alt)
    marca = len(d.capas)
    d.rect(16, 14, 150, 30)
    d.texto(91, 33, empresa, 11, "middle")
    if paginado:
        d.texto(ANCHO - 142, 28, "Página", 11)
        cubeta(d, ANCHO - 102, 30, 30)
        d.texto(ANCHO - 66, 28, "de", 11)
        cubeta(d, ANCHO - 48, 30, 30)
    if emitido:
        d.texto(ANCHO - 142, 50, "Emitido el", 11)
        cubeta(d, ANCHO - 84, 52, 66)
    y = 80
    for renglon in (titulo if isinstance(titulo[0], list) else [titulo]):
        total = sum(ancho(p, 13, True) if isinstance(p, str) else p[0] for p in renglon) + 8 * (len(renglon) - 1)
        x = (ANCHO - total) / 2
        for p in renglon:
            if isinstance(p, str):
                d.texto(x, y, p, 13, negrita=True)
                x += ancho(p, 13, True) + 8
            else:
                cubeta(d, x, y + 2, p[0], p[1])
                x += p[0] + 8
        y += 24
    y -= 8
    for r in cuerpo:
        if r in ("=", "-"):
            d.linea([(12, y), (ANCHO - 12, y)], grosor=2 if r == "=" else 1.3, guion=r == "-")
            y += 22
            continue
        for it in r:
            if isinstance(it[1], str):
                est = it[2] if len(it) > 2 else ""
                d.texto(it[0], y, it[1], 11 if "p" in est else 12, "middle" if "m" in est else "end" if "e" in est else "start", negrita="b" in est)
            else:
                cubeta(d, it[0], y + 2, it[1], it[2] if len(it) > 2 else None)
        y += 22 if r else 8
    d.capas.insert(marca, f'<rect x="0" y="0" width="{ANCHO}" height="{y - 4:.0f}" fill="#ffffff" stroke="#1f2933" stroke-width="1.3"/>')
    d._abarca((0, 0), (ANCHO, y - 4))
    d.guardar(SAL / archivo)


def columnas(cols):
    """cols = [(x, ancho, rótulo)]. Devuelve encabezado, detalle, puntos y detalle."""
    det = [(x, w) for x, w, _ in cols]
    return [[(x + w / 2, t, "mb") for x, w, t in cols], det, [(x + w / 2, "…", "m") for x, w, _ in cols], det]


def arbol(archivo, alt, raiz):
    d = Dibujo(alt)
    warnier._dibujar(d, 0, 0, raiz)
    d.guardar(SAL / archivo)


def cab(*campos):
    return ("Cabecera", "1 vez", [hoja(c) for c in campos])


def pie(*campos):
    return ("Pie", "1 vez", [hoja(c) for c in campos])


def cue(*hijos):
    return ("Cuerpo", "1 vez", list(hijos))


def pagina(*hijos):
    return ("Página", "n veces", [cab("Nro. de página", "Total de páginas"), cue(*hijos)])


def linea(nombre, letra, *campos):
    return (nombre, f"{letra} veces", [hoja(c) for c in campos])


def reclamos():
    c = columnas([(16, 50, "Número"), (76, 62, "Fecha"), (148, 130, "Cliente"), (288, 80, "Teléfono"), (378, 100, "Artefacto"), (488, 156, "Falla informada")])
    bloque = [[(16, "Tipo de artefacto:", "b"), (130, 150)], *c, [(480, "Reclamos del tipo", "e"), (488, 60)]]
    informe("g1-reclamos.svg", "Layout de los reclamos de un mes: corte de control por tipo de artefacto, con subtotal por tipo y total del mes",
            "Logo de la empresa", ["Reclamos de", (70, "mes"), "de", (50, "año")],
            ["=", *bloque, "-", *bloque, "=", [(480, "Total de reclamos del mes", "eb"), (488, 60)]])
    arbol("g1-reclamos-warnier.svg", "Warnier-Orr de los reclamos de un mes, con corte de control por tipo de artefacto",
          ("Reclamos\ndel mes", "", [cab("Mes", "Año", "Fecha de emisión"),
                                    cue(pagina(("Tipo de\nartefacto", "t veces", [
                                        cab("Nombre del tipo"),
                                        cue(linea("Reclamo", "r", "Número", "Fecha", "Apellido y nombre", "Teléfono", "Artefacto", "Falla informada")),
                                        pie("Cantidad del tipo")]))),
                                    pie("Total del mes")]))


def ficha():
    informe("g1-ficha.svg", "Layout de la ficha de contacto de un cliente, con sus datos y los reclamos que tiene abiertos",
            "Logo de la empresa", ["Ficha de contacto del cliente"],
            ["=", [(16, "Apellido y nombre:"), (130, 260), (430, "DNI:"), (462, 110)], [(16, "Teléfono de contacto:", "b"), (150, 160)], [],
             [(16, "Reclamos abiertos", "b")],
             *columnas([(16, 60, "Número"), (86, 70, "Fecha"), (166, 150, "Artefacto"), (326, 100, "Nro. de serie"), (436, 208, "Falla informada")]),
             "=", [(16, "Notas del llamado:")], [], [], []], paginado=False)
    arbol("g1-ficha-warnier.svg", "Warnier-Orr de la ficha de un cliente: no lleva página porque entra en una sola hoja",
          ("Ficha del\ncliente", "", [cab("Fecha de emisión"),
                                     cue(("Cliente", "1 vez", [hoja("Apellido y nombre"), hoja("DNI"), hoja("Teléfono de contacto")]),
                                         linea("Reclamo abierto", "r", "Número", "Fecha", "Artefacto", "Nro. de serie", "Falla informada"))]))


def ranking():
    informe("g1-ranking.svg", "Layout del listado de artefactos con más reclamos: ordenado de mayor a menor, con el porcentaje sobre el total",
            "Logo de la empresa", ["Artefactos con más reclamos de", (70, "mes"), "de", (50, "año")],
            ["=", *columnas([(16, 50, "Puesto"), (76, 230, "Artefacto"), (316, 130, "Tipo"), (456, 80, "Reclamos"), (546, 98, "% del total")]),
             "=", [(446, "Total de reclamos del mes", "eb"), (456, 80)]])
    arbol("g1-ranking-warnier.svg", "Warnier-Orr del listado de artefactos con más reclamos",
          ("Artefactos con\nmás reclamos", "", [cab("Mes", "Año", "Fecha de emisión"),
                                               cue(pagina(linea("Artefacto", "a", "Puesto", "Descripción", "Tipo", "Cantidad de reclamos", "Porcentaje"))),
                                               pie("Total de reclamos")]))


def asociados():
    c = columnas([(16, 90, "Fecha de alta"), (116, 80, "Matrícula"), (206, 220, "Apellido y nombre"), (436, 208, "Lugar de trabajo")])
    bloque = [[(16, "Mes:", "b"), (50, 70), (126, "de"), (146, 50)], *c, [(426, "Incorporados en el mes", "e"), (436, 60)]]
    informe("g1-asociados.svg", "Layout de los asociados incorporados por mes en un período: corte de control por mes",
            "Logo del Consejo", ["Asociados incorporados del", (70, "desde"), "al", (70, "hasta")],
            ["=", *bloque, "-", *bloque, "=", [(426, "Total del período", "eb"), (436, 60)]])
    arbol("g1-asociados-warnier.svg", "Warnier-Orr de los asociados incorporados por mes",
          ("Asociados\nincorporados", "", [cab("Fecha desde", "Fecha hasta", "Fecha de emisión"),
                                          cue(pagina(("Mes", "m veces", [
                                              cab("Mes", "Año"),
                                              cue(linea("Asociado", "a", "Fecha de alta", "Matrícula", "Apellido y nombre", "Lugar de trabajo")),
                                              pie("Incorporados en el mes")]))),
                                          pie("Total del período")]))


def beneficios():
    c = columnas([(40, 250, "Descuento"), (300, 130, "Categoría"), (440, 60, "Usos"), (510, 134, "Monto descontado")])
    comercio = [[(28, "Comercio:", "b"), (92, 220)], *c, [(430, "Subtotal del comercio", "e"), (440, 60), (510, 134)]]
    informe("g1-beneficios.svg", "Layout del uso mensual de los beneficios: corte de control por mes y, adentro, por comercio, con subtotal y total",
            "Logo del Consejo", ["Uso de los beneficios del", (70, "desde"), "al", (70, "hasta")],
            ["=", [(16, "Mes:", "b"), (50, 70), (126, "de"), (146, 50)], *comercio, *comercio,
             [(430, "Total del mes", "eb"), (440, 60), (510, 134)], "=", [(430, "Total del período", "eb"), (440, 60), (510, 134)]])
    arbol("g1-beneficios-warnier.svg", "Warnier-Orr del uso de los beneficios: dos cortes de control anidados, mes y comercio",
          ("Uso de los\nbeneficios", "", [cab("Fecha desde", "Fecha hasta", "Fecha de emisión"),
                                         cue(pagina(("Mes", "m veces", [
                                             cab("Mes", "Año"),
                                             cue(("Comercio", "c veces", [
                                                 cab("Razón social"),
                                                 cue(linea("Descuento", "d", "Descripción", "Categoría", "Cantidad de usos", "Monto descontado")),
                                                 pie("Usos del comercio", "Monto del comercio")])),
                                             pie("Usos del mes", "Monto del mes")]))),
                                         pie("Usos del período", "Monto del período")]))


def grilla():
    c = columnas([(40, 54, "Desde"), (104, 54, "Hasta"), (168, 250, "Actividad"), (428, 100, "Tipo"), (538, 106, "A cargo de")])
    esc = [[(28, "Escenario:", "b"), (94, 200), (310, "Ubicación:"), (376, 268)], *c]
    informe("g1-grilla.svg", "Layout de la grilla de la bienal: corte de control por fecha y, adentro, por escenario",
            "Fundación Urunday", ["Bienal de Esculturas", (50, "año"), ": grilla de actividades"],
            ["=", [(16, "Fecha:", "b"), (60, 170)], *esc, "", *esc, "-", [(16, "Fecha:", "b"), (60, 170)], [(28, "…")]])
    arbol("g1-grilla-warnier.svg", "Warnier-Orr de la grilla de la bienal: cortes por fecha y por escenario",
          ("Grilla de\nla bienal", "", [cab("Año", "Fecha de emisión"),
                                       cue(pagina(("Fecha", "f veces", [
                                           cab("Fecha"),
                                           cue(("Escenario", "e veces", [
                                               cab("Nombre", "Ubicación"),
                                               cue(linea("Actividad", "a", "Hora de inicio", "Hora de fin", "Nombre", "Tipo", "A cargo de"))]))])))]))


def votos():
    informe("g1-votos.svg", "Layout de los votos obtenidos por cada escultor en un período, ordenados de mayor a menor",
            "Fundación Urunday", ["Votos por escultor del", (70, "desde"), "al", (70, "hasta")],
            ["=", *columnas([(16, 50, "Puesto"), (76, 200, "Escultor"), (286, 90, "País"), (386, 160, "Obra"), (556, 88, "Votos")]),
             "=", [(546, "Total de votos", "eb"), (556, 88)]])
    arbol("g1-votos-warnier.svg", "Warnier-Orr de los votos por escultor",
          ("Votos por\nescultor", "", [cab("Fecha desde", "Fecha hasta", "Fecha de emisión"),
                                      cue(pagina(linea("Escultor", "e", "Puesto", "Apellido y nombre", "País", "Obra", "Cantidad de votos"))),
                                      pie("Total de votos")]))


if __name__ == "__main__":
    for f in (reclamos, ficha, ranking, asociados, beneficios, grilla, votos):
        f()
