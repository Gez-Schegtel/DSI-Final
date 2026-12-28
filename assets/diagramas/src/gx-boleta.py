"""Boleta de patente (actividad de clase de 2020): la original, redibujada con sus problemas, y una propuesta mejorada."""
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent
PAPEL = "#f8e9a1"
GRIS = "#52606d"


def barras(d, x, y, w, h, semilla):
    """Un código de barras de adorno: siempre el mismo para la misma semilla."""
    r, xx, partes = random.Random(semilla), x, []
    while xx < x + w - 3:
        g = r.choice((1, 1, 1.6, 2.4))
        partes.append(f"M{xx:.1f} {y}h{g}v{h}h-{g}z")
        xx += g + r.choice((1, 1.4, 2.2))
    d.crudo(f'<path d="{"".join(partes)}" fill="{TINTA}"/>', (x, y), (x + w, y + h))


def vertical(d, x, y, texto, tam=11):
    """Texto que se lee de abajo hacia arriba, girando la hoja."""
    d.crudo(f'<text transform="translate({x} {y}) rotate(90)" font-size="{tam}" font-weight="bold" fill="{TINTA}">{texto}</text>', (x, y))


def cuerpo(d, x, y, unico, codigo):
    """Uno de los tres cuerpos que se repiten. Devuelve dónde termina."""
    w = 296
    d.texto(x + 100, y + 13, "MUNICIPALIDAD", 10, "middle", negrita=True)
    d.texto(x + 100, y + 25, "Dirección General Tributaria", 9.5, "middle")
    d.texto(x + w - 4, y + 18, "Pago ÚNICO" if unico else "Pago CUOTAS", 12 if unico else 10, "end", negrita=True, subrayado=True)
    d.texto(x + 6, y + 44, "Dominio  AA111ZZ", 9.5, negrita=True)
    d.texto(x + w - 4, y + 44, "Nro Cobro: 2020 - 902 - 1010" if unico else "Nro Cobro: 2020 - 001 - 000465", 9.5, "end")
    d.texto(x + 6, y + 58, "Nombre  COSME FULANITO", 9.5)
    y += 66
    if codigo:
        barras(d, x + 6, y, 200, 20, f"{unico}{codigo}")
        d.texto(x + 6, y + 31, "0120202090201010270020304992591200" if unico else "0119202000104650880003776484411999", 9.5)
        if unico:
            d.texto(x + w - 4, y + 18, "2020", 12, "end", negrita=True)
        d.texto(x + w - 4, y + 32, "Liquidación ANUAL" if unico else "Cuota 1 / 2020", 10, "end", negrita=True)
        y += 38
    else:
        d.texto(x + w / 2 + (0 if unico else -20), y + 8, "Liquidación ANUAL  2020" if unico else "Cuota 1 / 2020", 10, "middle", negrita=True)
        y += 14
    filas = [("Derecho de Patente", "20124,00" if unico else "3354,00"), ("Eximición de Derecho", "0,00"),
             ("Fdo. infraestructura 12%", "2414,88" if unico else "402,48"), ("Gastos administrativos", "20,00"), ("Ajuste / Buen CNT", "0,00")]
    if unico:
        filas.append(("Dto. Pago Anticipado (10%)", "-2253,89"))
    alto, grosor = 76, 2.6 if unico else 1.2
    d.rect(x + 2, y, w - 4, alto, "none", grosor=grosor)
    for i, t in enumerate(("AUTOMÓVIL / RURAL", "Marca", "TESLA MODEL Y", "Modelo 2019  Uso 1", "Peso 1270")):
        d.texto(x + 7, y + 13 + i * 13.5, t, 9, negrita=i == 2)
    for i, (a, b) in enumerate(filas):
        d.texto(x + 122, y + 12 + i * 11.8, a, 9)
        d.texto(x + w - 7, y + 12 + i * 11.8, b, 9, "end")
    y += alto
    d.rect(x + 60, y, w - 62, 18, "none", grosor=grosor)
    d.texto(x + 66, y + 13, "Vencimiento:  20/01/2020", 9.5, negrita=unico)
    d.texto(x + 196, y + 13, "TOTAL", 9.5, negrita=unico)
    d.texto(x + w - 7, y + 13, "20304,99" if unico else "3776,48", 9.5, "end", negrita=unico)
    return y + 24


def talon(d, x, y, unico):
    w = 296
    d.texto(x + 100, y + 13, "MUNICIPALIDAD", 10, "middle", negrita=True)
    d.texto(x + 100, y + 25, "Dirección General Tributaria", 9.5, "middle")
    d.rect(x + w - 74, y + 6, 70, 30, "none")
    for i, t in enumerate(("PAGO", "ÚNICO 2020") if unico else ("CUOTA", "1 / 2020")):
        d.texto(x + w - 39, y + 19 + i * 13, t, 9.5, "middle", negrita=True)
    d.texto(x + 6, y + 42, "DOMINIO  AA111ZZ", 9.5)
    d.texto(x + 6, y + 56, "Señor (es): COSME FULANITO", 9.5)
    d.texto(x + 6, y + 69, "Domicilio: Avenida Siempreviva 742", 9.5)
    barras(d, x + 6, y + 75, 210, 20, f"talon{unico}")
    d.texto(x + 6, y + 106, "0120202090201010270020304992591200" if unico else "0119202000104650880003776484411990", 9.5)
    d.rect(x + 40, y + 113, 216, 34, "none", grosor=2 if unico else 1.2)
    d.texto(x + 47, y + 126, "Nro Cobro:  " + ("2020 - 902 - 1010" if unico else "2020 - 001 - 000465"), 9.5)
    d.texto(x + 47, y + 141, "Vencimiento: 20/01/2020  TOTAL: " + ("20304,99" if unico else "3776,48"), 9.5, negrita=unico)
    d.texto(x + w / 2, y + 160, "TALÓN PARA ENTE RECAUDADOR", 9.5, "middle")
    return y + 166


def original():
    d = Dibujo("La boleta de patente que se evalúa, en papel amarillo. Arriba, los datos de quien paga, el estado de los seis años anteriores "
               "y teléfonos de denuncias. Después, dos columnas, pago en cuotas y pago único, con el mismo detalle repetido en tres cuerpos "
               "y un talón para el ente recaudador. En el borde derecho, un aviso sobre escombros escrito de costado")
    ancho = 640
    marca = len(d.capas)
    d.texto(6, 18, "MUNICIPALIDAD", 12, negrita=True)
    d.texto(ancho - 40, 18, "PATENTE AUTOMOTOR", 12, "end", negrita=True)
    for i, (a, b) in enumerate((("Señor (es):", "COSME FULANITO"), ("Domicilio:", "Avenida Siempreviva 742"), ("Barrio:", ""),
                                ("Localidad:", "RESISTENCIA     Postal: 3500     Provincia: CHACO"))):
        d.texto(56, 36 + i * 13.5, a, 10)
        d.texto(118, 36 + i * 13.5, b, 10, negrita=i < 2)
    for i, t in enumerate(("1", "4")):
        d.rect(ancho - 78, 28 + i * 25, 30, 22, "none")
        d.texto(ancho - 63, 44 + i * 25, t, 14, "middle", negrita=True)
    d.texto(6, 96, "ESTADO DE AÑOS ANTERIORES A FECHA:  18/12/2020", 10)
    x0, an = 48, 62
    d.texto(16, 125, "Ctas", 9)
    for i in range(6):
        x = x0 + i * an
        d.rect(x, 102, an, 15, "none", grosor=1)
        d.rect(x, 117, an, 14, "none", grosor=1)
        d.rect(x, 131, an, 14, "none", grosor=1)
        d.texto(x + 5, 113, f"Año {2014 + i}", 9)
        for k in range(6):
            d.texto(x + 6 + k * 9, 128, str(k + 1), 9)
            if i == 5:
                d.texto(x + 6 + k * 9, 142, "PPPPPD"[k], 9)
    d.texto(6, 158, "Aclaratorias   P=Pagado / D=Debe / F=Financiado / #=Cuotas no generadas / E=Eximido", 9.5)
    d.rect(434, 100, 170, 48, "none", grosor=1.6)
    for i, t in enumerate(("CÓDIGO LINK / BANELCO: 010", "Tu denuncia ayuda: 911 Policía", "Guardia Municipal")):
        d.texto(440, 114 + i * 14, t, 9.5, negrita=True)
    d.texto(302, 176, "Los cheques para pago de tributos deben ser expedidos a la orden de Caja Municipal", 10, "middle", negrita=True)
    y = 184
    for codigo in (0, 1, 2):
        d.linea([(0, y), (606, y)], grosor=1)
        fin = [cuerpo(d, x, y, u, codigo) for x, u in ((0, False), (310, True))]
        y = max(fin) + 4
    d.linea([(0, y), (606, y)], grosor=1)
    fin = max(talon(d, 0, y, False), talon(d, 310, y, True))
    d.linea([(303, 184), (303, fin)], grosor=1)
    vertical(d, 616, 12, "¿ESCOMBROS, CACHARROS, RAMAS EN LA VÍA PÚBLICA? LLAMÁ AL 0800", 11.5)
    vertical(d, 616, 520, "PATENTE AUTOMOTOR", 11.5)
    vertical(d, 616, 740, "PATENTE AUTOMOTOR", 11.5)
    d.capas.insert(marca, f'<rect x="-8" y="-4" width="{ancho}" height="{fin + 8}" fill="{PAPEL}" stroke="{TINTA}" stroke-width="1"/>')
    d._abarca((-8, -4), (ancho - 8, fin + 4))
    d.guardar(SAL / "boleta-original.svg")


def mejorada():
    d = Dibujo("Propuesta de boleta. Arriba, el total de la cuota y el vencimiento, bien grandes. Después, los datos del vehículo una sola vez, "
               "el detalle del importe con la cuenta que lo explica, la opción de pagar el año entero y la cuota que se debe. "
               "Al pie, un talón con código de barras para el ente recaudador")
    w = 560
    d.rect(0, 0, w, 470, "#ffffff", radio=4)
    d.texto(20, 28, "Patente automotor", 17, negrita=True)
    d.texto(20, 47, "Cuota 1 de 6 del año 2020", 13)
    d.texto(w - 20, 28, "Cosme Fulanito", 13, "end", negrita=True)
    d.texto(w - 20, 46, "Avenida Siempreviva 742, Resistencia", 12, "end")
    d.texto(w - 20, 63, "Tesla Model Y 2019, dominio AA111ZZ", 12, "end")
    d.rect(20, 78, w - 40, 62, SUAVE, radio=4)
    d.texto(36, 99, "Total a pagar", 12)
    d.texto(36, 127, "$ 3.776,48", 24, negrita=True)
    d.texto(w - 36, 99, "Vence el", 12, "end")
    d.texto(w - 36, 127, "20/01/2020", 24, "end", negrita=True)
    d.texto(20, 168, "Cómo se calcula", 13, negrita=True)
    for i, (a, b) in enumerate((("Derecho de patente: valuación del vehículo × alícuota ÷ 6 cuotas", "3.354,00"),
                                ("Fondo de infraestructura: 12 % del derecho", "402,48"), ("Gastos administrativos", "20,00"))):
        d.texto(20, 189 + i * 19, a, 12)
        d.texto(w - 20, 189 + i * 19, b, 12, "end")
    d.linea([(20, 240), (w - 20, 240)], color="#b8c2cc", grosor=1)
    d.texto(20, 263, "Si preferís pagar todo el año", 13, negrita=True)
    d.texto(20, 282, "$ 20.304,99, con 10 % de descuento, hasta el 20/01/2020", 12)
    d.texto(20, 311, "Tu cuenta", 13, negrita=True)
    d.texto(20, 330, "Debés la cuota 6 de 2019. Las otras cinco están pagas.", 12)
    d.texto(w - 20, 330, "Pagá por Link o Banelco", 12, "end")
    d.linea([(0, 352), (w, 352)], guion=True, color=GRIS)
    d.texto(20, 373, "Talón para el ente recaudador", 12, negrita=True)
    d.texto(20, 392, "Dominio AA111ZZ, cuota 1/2020", 12)
    d.texto(w - 20, 373, "Total $ 3.776,48", 12, "end", negrita=True)
    d.texto(w - 20, 392, "Vence el 20/01/2020", 12, "end")
    barras(d, 20, 404, w - 40, 34, "mejorada")
    d.texto(w / 2, 456, "0119 2020 0010 4650 8800 0377 6484 4119 90", 12, "middle")
    d.guardar(SAL / "boleta-mejorada.svg")


if __name__ == "__main__":
    original()
    mejorada()
