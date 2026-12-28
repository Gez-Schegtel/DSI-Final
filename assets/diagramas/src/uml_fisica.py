"""Componentes, despliegue y paquetes."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE, Caja, ancho  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def icono_componente(d, x, y):
    d.crudo(f'<g fill="#ffffff" stroke="{TINTA}" stroke-width="1"><rect x="{x}" y="{y}" width="13" height="16"/>'
            f'<rect x="{x - 4}" y="{y + 3}" width="8" height="4"/><rect x="{x - 4}" y="{y + 9}" width="8" height="4"/></g>',
            (x - 4, y), (x + 13, y + 16))


def componente(d, x, y, nombre, w=None, h=54):
    w = w or ancho(nombre, 14, True) + 60
    c = d.rect(x, y, w, h)
    d.texto(x + w / 2 - 6, y + h / 2 + 5, nombre, 14, "middle", negrita=True)
    icono_componente(d, x + w - 21, y + 7)
    return c


def puerto(d, x, y):
    d.crudo(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>',
            (x - 5, y - 5), (x + 5, y + 5))


def enchufe(d, x1, x2, y, nombre):
    """Interfaz requerida por el de la izquierda (x1) y provista por el de la derecha (x2)."""
    xm = (x1 + x2) / 2
    d.linea([(x1, y), (xm - 14, y)])
    d.linea([(xm + 8, y), (x2, y)])
    d.crudo(f'<path d="M{xm} {y - 14} A 14 14 0 0 0 {xm} {y + 14}" fill="none" stroke="{TINTA}" stroke-width="1.5"/>'
            f'<circle cx="{xm}" cy="{y}" r="8" fill="#ffffff" stroke="{TINTA}" stroke-width="1.4"/>', (xm - 14, y - 14), (xm + 8, y + 14))
    d.texto(xm, y - 21, nombre, 12, "middle")


def componentes():
    d = Dibujo("Componentes: Carrito requiere las interfaces de Pedidos y Pagos; cada una es provista por otro componente")
    a = componente(d, 0, 40, "Carrito", w=140, h=64)
    b = componente(d, 330, 0, "Pedidos", w=140)
    c = componente(d, 330, 92, "Pagos", w=140)
    puerto(d, 140, 56)
    puerto(d, 140, 88)
    puerto(d, 330, 27)
    puerto(d, 330, 119)
    # línea quebrada hasta la altura de cada enchufe
    d.linea([(145, 56), (165, 56), (165, 27)])
    d.linea([(145, 88), (165, 88), (165, 119)])
    enchufe(d, 165, 325, 27, "IPedidos")
    enchufe(d, 165, 325, 119, "IPagos")
    d.texto(182, 60, "requerida", 11, color=GRIS, cursiva=True)
    d.texto(262, 60, "provista", 11, color=GRIS, cursiva=True)
    d.linea([(470, 119), (520, 119)])
    d.crudo(f'<path d="M534 105 A 14 14 0 0 0 534 133" fill="none" stroke="{TINTA}" stroke-width="1.5"/>', (520, 105), (534, 133))
    d.texto(530, 97, "IPasarela", 12, "middle")
    d.guardar(SAL / "componentes.svg")


def nodo(d, x, y, w, h, nombre, estereotipo=None, instancia=False):
    p = 14
    d.crudo(f'<path d="M{x} {y} l{p} -{p} h{w} l-{p} {p} Z M{x + w} {y} l{p} -{p} v{h} l-{p} {p} Z" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1.3" stroke-linejoin="round"/>',
            (x, y - p), (x + w + p, y + h))
    c = d.rect(x, y, w, h)
    yy = y + 17
    if estereotipo:
        d.texto(x + w / 2, yy, f"«{estereotipo}»", 12, "middle")
        yy += 16
    d.texto(x + w / 2, yy, nombre, 13, "middle", negrita=True, subrayado=instancia)
    return c


def artefacto(d, x, y, nombre, w):
    c = d.rect(x, y, w, 40)
    d.texto(x + w / 2, y + 16, "«artifact»", 11, "middle")
    d.texto(x + w / 2, y + 32, nombre, 13, "middle")
    return c


def despliegue():
    d = Dibujo("Despliegue: el navegador del cliente se conecta por HTTPS al servidor de aplicaciones, que contiene "
               "pedidos.jar y carrito.jar, y este por JDBC al servidor de base de datos; pedidos.jar manifiesta el componente Pedidos")
    n1 = nodo(d, 0, 40, 150, 100, "PC del cliente", "device")
    artefacto(d, 15, 85, "navegador", 120)
    n2 = nodo(d, 270, 20, 210, 170, "app1: ServidorApp", instancia=True)
    a1 = artefacto(d, 290, 60, "carrito.jar", 170)
    a2 = artefacto(d, 290, 125, "pedidos.jar", 170)
    n3 = nodo(d, 600, 40, 160, 100, "db1: ServidorBD", instancia=True)
    artefacto(d, 620, 80, "esquema.sql", 120)
    d.linea([(n1.x + n1.w + 14, 80), (n2.x, 80)])
    d.texto(218, 72, "«HTTPS»", 12, "middle")
    d.linea([(n2.x + n2.w + 14, 80), (n3.x, 80)])
    d.texto(547, 72, "«JDBC»", 12, "middle")
    c = componente(d, 300, 245, "Pedidos", w=150, h=46)
    d.relacion([(a2.cx, a2.y + a2.h), (a2.cx, c.y)], fin="abierta", guion=True)
    d.texto(a2.cx + 8, 222, "«manifest»", 12)
    d.guardar(SAL / "despliegue.svg")


def paquete(d, x, y, w, h, nombre):
    tw = ancho(nombre, 13, True) + 24
    d.rect(x, y - 20, tw, 20)
    d.texto(x + 12, y - 5, nombre, 13, negrita=True)
    return d.rect(x, y, w, h)


def paquetes():
    d = Dibujo("Facturación importa Clientes y accede a Impuestos; Reportes importa Facturación y por eso también ve Cliente, "
               "pero no Alicuota")
    paquete(d, 0, 80, 170, 80, "Reportes")
    d.clase(30, 104, "Ranking", w=110)
    paquete(d, 280, 80, 170, 80, "Facturacion")
    d.clase(310, 104, "Factura", w=110)
    paquete(d, 610, 0, 170, 80, "Clientes")
    d.clase(640, 24, "+ Cliente", w=110)
    paquete(d, 610, 150, 170, 80, "Impuestos")
    d.clase(640, 174, "+ Alicuota", w=110)
    d.relacion([(170, 120), (280, 120)], fin="abierta", guion=True)
    d.relacion([(450, 105), (530, 105), (530, 40), (610, 40)], fin="abierta", guion=True)
    d.relacion([(450, 135), (530, 135), (530, 190), (610, 190)], fin="abierta", guion=True)
    d.texto(225, 112, "«import»", 12, "middle")
    d.texto(538, 32, "«import»", 12)
    d.texto(538, 182, "«access»", 12)
    for x, y, t in ((0, 180, "ve Factura y también Cliente;"), (0, 196, "Alicuota, no"),
                    (280, 180, "escribe Cliente y Alicuota"), (280, 196, "sin el nombre del paquete")):
        d.texto(x, y, t, 12, color=GRIS, cursiva=True)
    d.guardar(SAL / "paquetes.svg")


def artefacto_en(d, x, y, nombre, w, estereotipo="artifact"):
    c = d.rect(x, y, w, 40)
    d.texto(x + w / 2, y + 16, f"«{estereotipo}»", 11, "middle")
    d.texto(x + w / 2, y + 32, nombre, 13, "middle")
    return c


def libreria():
    """Guía de estudio: caso de aplicación «librería online»."""
    d = Dibujo("Despliegue de la librería online: el navegador se conecta por HTTPS al servidor de aplicaciones, y este por JDBC al "
               "servidor de base de datos y por HTTPS al servicio de pagos, que es externo")
    pc = nodo(d, 0, 60, 190, 120, "Equipo del cliente", "device")
    nodo(d, 20, 122, 145, 44, "Navegador", "executionEnvironment")
    ap = nodo(d, 330, 0, 260, 240, "Servidor de aplicaciones", "device")
    nodo(d, 350, 66, 215, 156, "Tomcat", "executionEnvironment")
    artefacto_en(d, 368, 112, "libreria.war", 178)
    artefacto_en(d, 368, 166, "libreria.yml", 178, "deploymentSpec")
    bd = nodo(d, 740, 0, 230, 176, "Servidor de datos", "device")
    nodo(d, 760, 66, 185, 94, "PostgreSQL", "executionEnvironment")
    artefacto_en(d, 776, 110, "libreria (tablas)", 152)
    pg = nodo(d, 740, 222, 230, 48, "Servicio de pagos (externo)")
    d.linea([(pc.x + pc.w + 14, 110), (ap.x, 110)])
    d.texto(267, 102, "«HTTPS»", 12, "middle")
    d.linea([(ap.x + ap.w + 14, 90), (bd.x, 90)])
    d.texto(672, 82, "«JDBC»", 12, "middle")
    d.linea([(ap.x + ap.w + 14, 215), (672, 215), (672, 246), (pg.x, 246)])
    d.texto(700, 238, "«HTTPS»", 12, "middle")
    d.guardar(SAL / "gd-libreria.svg")


def docker():
    """Guía de estudio: la API en Docker, con el detalle de una instalación."""
    d = Dibujo("Detalle de instalación: en el servidor de aplicaciones, Linux contiene Docker, Docker contiene el contenedor de la API y "
               "este tiene desplegado api.jar; se conecta por JDBC al servidor de datos, que tiene PostgreSQL")
    a = nodo(d, 0, 0, 380, 270, "srv1: Servidor de aplicaciones", "device", instancia=True)
    nodo(d, 22, 64, 330, 190, "Linux", "executionEnvironment")
    nodo(d, 42, 120, 285, 120, "Docker", "executionEnvironment")
    nodo(d, 62, 176, 240, 52, "", None)
    d.texto(72, 197, "«executionEnvironment»", 11)
    d.texto(72, 213, "contenedor-api", 13, negrita=True)
    artefacto_en(d, 212, 182, "api.jar", 82)
    b = nodo(d, 540, 50, 260, 170, "srv2: Servidor de datos", "device", instancia=True)
    nodo(d, 562, 114, 210, 92, "PostgreSQL", "executionEnvironment")
    artefacto_en(d, 580, 156, "esquema.sql", 170)
    d.linea([(a.x + a.w + 14, 140), (b.x, 140)])
    d.texto(467, 132, "«JDBC»", 12, "middle")
    d.guardar(SAL / "gd-docker.svg")


def capas():
    """Guía de estudio: dependencias entre capas, antes y después de invertir una."""
    d = Dibujo("A la izquierda, Aplicación depende de Persistencia. A la derecha, Dominio define la interfaz RepositorioInscripciones, "
               "Persistencia la implementa y Aplicación ya no depende de Persistencia")

    def grupo(x, titulo, invertido):
        d.texto(x + 200, -46, titulo, 14, "middle", negrita=True)
        paquete(d, x + 110, 0, 180, 44, "Presentación")
        paquete(d, x + 110, 110, 180, 44, "Aplicación")
        alto = 74 if invertido else 44
        paquete(d, x, 230, 200, alto, "Dominio")
        paquete(d, x + 250, 230, 200, alto, "Persistencia")
        d.relacion([(x + 250, 44), (x + 250, 110)], fin="abierta", guion=True)
        d.relacion([(x + 140, 154), (x + 140, 230)], fin="abierta", guion=True)
        if not invertido:
            d.relacion([(x + 270, 154), (x + 270, 182), (x + 360, 182), (x + 360, 230)], fin="abierta", guion=True)
            d.relacion([(x + 250, 252), (x + 200, 252)], fin="abierta", guion=True)
        else:
            r = d.rect(x + 12, 244, 176, 44)
            d.texto(r.x + r.w / 2, 261, "«interface»", 11, "middle")
            d.texto(r.x + r.w / 2, 278, "RepositorioInscripciones", 12, "middle", negrita=True)
            s = d.rect(x + 282, 250, 136, 32)
            d.texto(s.x + s.w / 2, 271, "RepositorioSQL", 12, "middle", negrita=True)
            d.relacion([(s.x, 266), (r.x + r.w, 266)], fin="triangulo", guion=True)
    grupo(0, "Como está propuesto", False)
    grupo(560, "Con la dependencia invertida", True)
    d.guardar(SAL / "gd-capas.svg")


if __name__ == "__main__":
    componentes()
    despliegue()
    paquetes()
    libreria()
    docker()
    capas()
