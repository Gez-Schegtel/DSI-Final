"""Los tres documentos de la guía 1 de 2023, redibujados. Cada uno sale dos veces: como está y con lo variable marcado.

En los textos, lo que va entre llaves es información variable; unas llaves vacías son un dato que ese ejemplar no tiene.
"""
import importlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
g1 = importlib.import_module("g1-informes")
arbol, cab, pie, cue, linea, hoja, SAL = g1.arbol, g1.cab, g1.pie, g1.cue, g1.linea, g1.hoja, g1.SAL
from uml import Dibujo, NOTA, NOTA_BORDE, ancho  # noqa: E402

W = 660
AIRE = 4  # lo que se separa un recuadro del texto de al lado


class Documento:
    def __init__(self, titulo, marcar):
        self.marcar = marcar
        self.d = Dibujo(titulo + (", con la información variable marcada" if marcar else ""))
        self.d.crudo("", (0, 0), (W, 0))

    def _marca(self, x, y, w, tam):
        if self.marcar:
            self.d.crudo(f'<rect x="{x - 3:.1f}" y="{y - tam:.1f}" width="{w + 6:.1f}" height="{tam * 1.42:.1f}" rx="3" fill="{NOTA}" '
                         f'stroke="{NOTA_BORDE}" stroke-width="1"/>', (x - 3, y - tam), (x + w + 3, y + tam * .42))

    def renglon(self, x, y, s, tam=12, ancla="start", negrita=False, vacio=96):
        """Un renglón con partes variables entre llaves."""
        partes = [(t, i % 2 == 1) for i, t in enumerate(re.split(r"\{(.*?)\}", s)) if t or i % 2]
        medir = lambda t, v: ancho(t, tam, negrita) if t else (vacio if v and self.marcar else 0)  # noqa: E731
        aire = AIRE if self.marcar else 0
        total = sum(medir(t, v) + (2 * aire if v else 0) for t, v in partes)
        x -= {"start": 0, "middle": total / 2, "end": total}[ancla]
        for t, v in partes:
            w = medir(t, v)
            if v:
                x += aire
                self._marca(x, y, w, tam)
            if t:
                self.d.texto(x, y, t, tam, negrita=negrita)
            x += w + (aire if v else 0)

    def parrafo(self, x, y, w, rotulo, s, tam=12, alto=17):
        """Texto en varios renglones, con el rótulo en negrita. Devuelve la altura siguiente."""
        fichas = [(p, "b") for p in rotulo.split()]
        for i, t in enumerate(re.split(r"\{(.*?)\}", s)):
            fichas += [(p, "v" if i % 2 else "") for p in t.split()]
        renglones, actual, largo = [], [], 0
        for p, tipo in fichas:
            wp = ancho(p, tam, tipo == "b")
            if actual and largo + wp > w:
                renglones.append(actual)
                actual, largo = [], 0
            # el signo que sigue a un dato se pega a él: «Contable», y la coma
            pegado = actual and p[0] in ",.;"
            actual.append((p, tipo, 0 if not actual or pegado else ancho(" ", tam)))
            largo += wp + ancho(" ", tam)
        renglones.append(actual)
        for r in renglones:
            xx, desde, puestas = x, None, []
            previo = None
            for p, tipo, antes in r:
                xx += antes
                if self.marcar and previo is not None and (tipo == "v") != (previo == "v"):
                    xx += AIRE
                previo = tipo
                wp = ancho(p, tam, tipo == "b")
                if tipo == "v":
                    desde = xx if desde is None else desde
                    hasta = xx + wp
                elif desde is not None:
                    self._marca(desde, y, hasta - desde, tam)
                    desde = None
                puestas.append((xx, p, tipo))
                xx += wp
            if desde is not None:
                self._marca(desde, y, hasta - desde, tam)
            for px, p, tipo in puestas:
                self.d.texto(px, y, p, tam, negrita=tipo == "b")
            y += alto
        return y

    def hoja(self, alto, archivo):
        self.d.capas.insert(0, f'<rect x="0" y="0" width="{W}" height="{alto}" fill="#ffffff" stroke="#1f2933" stroke-width="1.3"/>')
        self.d._abarca((0, 0), (W, alto))
        self.d.guardar(SAL / (archivo + ("-variable" if self.marcar else "") + ".svg"))


def viaticos(marcar):
    o = Documento("Autorización de viáticos y reintegro de pasajes de la facultad: encabezado con la fecha, datos del agente y del viaje, firmas y una tabla con el número de expediente", marcar)
    d = o.d
    d.rect(76, 18, 46, 34)
    d.texto(99, 39, "UTN", 11, "middle", negrita=True)
    for i, t in enumerate(("Ministerio de Educación", "Universidad Tecnológica Nacional", "Facultad Regional Resistencia")):
        d.texto(99, 68 + 15 * i, t, 11, "middle", cursiva=True)
    d.texto(W - 24, 98, "Las Malvinas son argentinas", 10, "end")
    d.rect(110, 118, W - 134, 26, grosor=1.6)
    d.texto(118, 136, "AUTORIZACIÓN DE VIATICOS Y REINTEGRO DE PASAJES", 13)
    o.renglon(W - 56, 164, "Resistencia, {miércoles 09 de noviembre de 2022}.", ancla="end")
    d.texto(40, 200, "SEÑOR SECRETARIO ADMINISTRATIVO.", 12)
    d.texto(84, 236, "Solicito a usted que se autorice la comisión de servicios del agente.", 12)
    y = 260
    for t in ("Apellido y nombre: {}", "Dependencia: {}", "Origen: {}", "Destino: {Administración}.", "Día/s de viáticos: {7,0}.",
              "Tramo de IDA: {Movilidad propia}. - Tramo de VUELTA: {Movilidad Propia}.", "Importe del pasaje: $ {}", "Almuerzos / Cenas: {7}.",
              "Para cumplir tareas de: {Participación en Congreso}.", "A partir del día: {30/10/2022}.", "El gasto se imputa a: {SCyT}.",
              "Convenio: {}", "Fuente: {Contribución del Tesoro}.", "Medio de Cobro: {Cuenta Haberes}"):
        o.renglon(40, y, t)
        y += 22
    d.texto(430, y + 34, "Firma y aclaración del solicitante", 11, "middle")
    d.texto(40, y + 68, "Pase a ……………………………………… para su liquidación y pago.", 12)
    d.texto(430, y + 128, "Firma y aclaración del autorizante", 11, "middle")
    y += 152
    x = 24
    for t, v, w in (("Dueño", "401", 66), ("Rubro", "", 66), ("Número", "9", 96), ("Año", "2022", 88), ("Copia", "0", 66),
                    ("Código único", "3038623", 104), ("Código de barras", "A30386231", 126)):
        d.rect(x, y, w, 18)
        d.rect(x, y + 18, w, 34)
        d.texto(x + w / 2, y + 13, t, 10, "middle")
        o.renglon(x + w / 2, y + 40, "{" + v + "}", 16 if w == 126 else 12, "middle", vacio=30)
        x += w
    o.hoja(y + 74, "gx-doc-viaticos")


def auditoria(marcar):
    o = Documento("Auditoría trimestral de cuentas: período, área, encargado y fecha, seis secciones de texto y la firma de quien audita", marcar)
    d, m = o.d, 24
    d.texto(W / 2, 34, "Auditoría Trimestral de cuentas", 16, "middle", negrita=True)
    y = 72
    for t in ("Período auditado: {01 de enero al 31 de marzo del 2018}", "Área auditada: {}", "Encargado de la auditoría: {}", "Fecha del informe: {}"):
        o.renglon(W / 2, y, t, ancla="middle", negrita=True)
        y += 24
    y += 6
    for rotulo, t in (
            ("Resultados:", "el Balance General y los Financiamientos correspondientes al periodo contable del {1 de enero al 31 de marzo de 2018} del área "
                            "{Contable}, de lo anterior, se puede concluir que, nuestra responsabilidad es emitir una opinión respecto a las cuentas mencionadas."),
            ("Opinión:", "{En nuestra opinión, excepto por los efectos de la salvedad descrita, las cuentas trimestrales expresan adecuadamente la situación "
                         "financiera, el patrimonio y los resultados de operaciones adecuadas a los estándares establecidos por las Normas de Auditoría "
                         "Generalmente Aceptadas, por lo tanto, las cuentas trimestrales contienen información necesaria y suficiente para ser interpretadas "
                         "y comprendidas adecuadamente.}"),
            ("Énfasis:", "{Un porcentaje importante de las operaciones de compras se realiza con un único proveedor. Por otra parte, en los resultados "
                         "extraordinarios se incluyen gastos de ejercicios anteriores.}"),
            ("Salvedades:", "{No hemos podido examinar adecuadamente los financiamientos}"),
            ("Informe de gestión:", "El informe de gestión adjunto del ejercicio {2018} contiene explicaciones que se consideran importantes para la situación de "
                                    "la sociedad, pero no forma parte de las cuentas trimestrales, de esta manera, nuestro trabajo se limita a la verificación "
                                    "del informe de gestión con el alcance mencionado y no a la revisión de información distinta a los registros contables."),
            ("Legal:", "En conclusión, de acuerdo con la legislación mercantil, se consideran únicamente el Estado de Resultados, el Balance General y los "
                       "Financiamientos del último año contable.")):
        y = o.parrafo(m, y, W - 2 * m, rotulo, t, alto=19) + 12
    y += 38
    d.linea([(W - 184, y), (W - m, y)])
    d.texto(W - m, y + 18, "Firma auditor", 12, "end")
    o.hoja(y + 38, "gx-doc-auditoria")


def suministro(marcar):
    o = Documento("Solicitud de suministro de la facultad: número, nota al Decanato, tabla de artículos con tres proveedores cada uno, justificación, fecha, dos firmas y número de página", marcar)
    d = o.d
    for x, sello, a, b in ((122, "Escudo", "República Argentina", "Ministerio de Educación"), (W - 122, "UTN", "Universidad Tecnológica Nacional", "Facultad Regional Resistencia")):
        d.rect(x - 24, 16, 48, 34)
        d.texto(x, 37, sello, 11, "middle", negrita=True)
        d.texto(x, 68, a, 12, "middle")
        d.texto(x, 84, b, 11, "middle")
    o.renglon(W - 70, 116, "Solicitud Nº {398}", ancla="end")
    d.texto(64, 146, "Decanato:", 12)
    d.texto(128, 166, "Tengo el agrado de dirigirme a Ud. solicitándole, quiera disponer se suministre", 12)
    d.texto(64, 184, "al Área a mi cargo, lo siguiente:", 12)
    cols = [(20, 40, "ÍTEM"), (60, 46, "Cant."), (106, 92, "Articulo"), (198, 168, "Descripción"), (366, 150, "Proveedores"), (516, 66, "Unitario"), (582, 58, "Total")]
    prov = ["{ARWAN Computación}", "{(Av San Martin 83_Rcia)};", "{COMPRAGAMER}", "{(compragamer.com)};", "{CUADRADO}"]
    filas = [[["{1}"], ["{1,00}"], ["{Disco Rígido}", "{Interno}"], ["{4.3.6-10.186}", "{Disco rígido WD 2TB}", "{64MB SATA 6.0 GB/s}"], prov, ["{21.100,00}"], ["{21.100}"]],
             [["{2}"], ["{1,00}"], ["{Disco Rígido}", "{Externo}"], ["{4.3.6-10.204}", "{Disco rígido externo}", "{Seagate Expansion}", "{2 TB USB 3.0}"], prov, ["{12.000,00}"], ["{12.000}"]]]
    y = 204
    for x, w, t in cols:
        d.rect(x, y, w, 24)
        d.texto(x + w / 2, y + 16, t, 11, "middle")
    y += 24
    for f in filas:
        for (x, w, _), celda in zip(cols, f):
            d.rect(x, y, w, 100)
            for i, t in enumerate(celda):
                o.renglon(x + w / 2, y + 18 + 18 * i, t, 11, "middle")
        y += 100
    o.renglon(64, y + 34, "JUSTIFICACION : {Material necesario para el normal desempeño de las tareas del área.}")
    y += 96
    o.renglon(70, y + 14, "{09/11/2022}")
    for i, t in enumerate(("Firma y Sello", "Firma y Sello Decano")):
        d.linea([(300, y + 62 * i), (530, y + 62 * i)])
        d.texto(415, y + 15 + 62 * i, t, 11, "middle")
    y += 122
    o.renglon(W / 2, y, "Página {1} de {1}", 11, "middle")
    o.hoja(y + 20, "gx-doc-suministro")


def warniers():
    arbol("gx-doc-viaticos-warnier.svg", "Warnier-Orr de la autorización de viáticos: todo aparece una vez y no hay nivel de página",
          ("Autorización\nde viáticos", "", [
              cab("Fecha"),
              cue(("Agente", "1 vez", [hoja("Apellido y nombre"), hoja("Dependencia")]),
                  ("Viaje", "1 vez", [hoja("Origen"), hoja("Destino"), hoja("Días de viáticos"), hoja("Medio de ida"), hoja("Medio de vuelta"),
                                      hoja("Importe del pasaje", "0,1 vez"), hoja("Almuerzos y cenas"), hoja("Tareas"), hoja("Fecha de inicio")]),
                  ("Imputación", "1 vez", [hoja("Área que paga"), hoja("Convenio", "0,1 vez"), hoja("Fuente"), hoja("Medio de cobro")])),
              ("Pie", "1 vez", [hoja("Dueño"), hoja("Rubro", "0,1 vez"), hoja("Número"), hoja("Año"), hoja("Copia"), hoja("Código único"), hoja("Código de barras")])]))
    arbol("gx-doc-auditoria-warnier.svg", "Warnier-Orr de la auditoría trimestral: los puntos de énfasis y las salvedades se repiten, y puede no haber ninguno",
          ("Auditoría\ntrimestral", "", [
              cab("Fecha de inicio del período", "Fecha de fin del período", "Área auditada", "Encargado", "Fecha del informe"),
              cue(("Resultados", "1 vez", [hoja("Fecha de inicio del período"), hoja("Fecha de fin del período"), hoja("Área auditada")]),
                  hoja("Opinión"),
                  ("Énfasis", "1 vez", [hoja("Punto", "e veces")]),
                  ("Salvedades", "1 vez", [hoja("Salvedad", "s veces")]),
                  ("Informe de gestión", "1 vez", [hoja("Ejercicio")]))]))
    arbol("gx-doc-suministro-warnier.svg", "Warnier-Orr de la solicitud de suministro: páginas, ítems y, adentro de cada ítem, proveedores",
          ("Solicitud de\nsuministro", "", [
              cab("Nro. de solicitud"),
              cue(("Página", "n veces", [
                  cue(("Ítem", "i veces", [hoja("Nro. de ítem"), hoja("Cantidad"), hoja("Artículo"), hoja("Código de Comprar"), hoja("Descripción"),
                                           ("Proveedor", "p veces", [hoja("Nombre"), hoja("Dirección o sitio", "0,1 vez")]),
                                           hoja("Precio unitario"), hoja("Total del ítem")])),
                  pie("Nro. de página", "Total de páginas")])),
              pie("Justificación", "Fecha")]))


if __name__ == "__main__":
    for marcar in (False, True):
        viaticos(marcar)
        auditoria(marcar)
        suministro(marcar)
    warniers()
