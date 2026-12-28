"""Diagramas de casos de uso del práctico. Una columna de elipses, actores a los costados."""
import math
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, ancho  # noqa: E402

SAL = AQUI.parent


class Elipse:
    def __init__(self, cx, cy, rx, ry):
        self.cx, self.cy, self.rx, self.ry = cx, cy, rx, ry

    def borde(self, x, y):
        """Punto del borde de la elipse en dirección a (x, y)."""
        dx, dy = x - self.cx, y - self.cy
        k = 1 / math.sqrt((dx / self.rx) ** 2 + (dy / self.ry) ** 2)
        return (self.cx + dx * k, self.cy + dy * k)


def elipse(d, cx, cy, *lineas, rx=None, ry=None, cursiva=False):
    rx = rx or max(ancho(l, 13) for l in lineas) / 2 + 22
    ry = ry or (19 if len(lineas) == 1 else 25)
    d.crudo(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{ry}" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>',
            (cx - rx, cy - ry), (cx + rx, cy + ry))
    for i, l in enumerate(lineas):
        d.texto(cx, cy + 4.5 + (i - (len(lineas) - 1) / 2) * 16, l, 13, "middle", cursiva=cursiva)
    return Elipse(cx, cy, rx, ry)


def diagrama(titulo, sistema, casos, izquierda, derecha, archivo, paso=50, ancho_sistema=270, distancia=120,
             saltos=None, extra=None):
    """casos: [(clave, líneas)]. izquierda/derecha: [(nombre, fila, [claves])] con fila = altura en casos."""
    d = Dibujo(titulo)
    x0, y0 = 0, 0
    saltos = saltos or {}  # espacio extra antes de un caso
    alto = len(casos) * paso + 44 + sum(saltos.values())
    d.rect(x0, y0, ancho_sistema, alto)
    d.texto(x0 + ancho_sistema / 2, y0 + 20, sistema, 14, "middle", negrita=True)
    rx = max(max(ancho(l, 13) for l in ls) for _, ls in casos) / 2 + 20
    e = {}
    marca = len(d.capas)
    corrido = 0
    for i, (clave, ls) in enumerate(casos):
        corrido += saltos.get(clave, 0)
        e[clave] = elipse(d, x0 + ancho_sistema / 2, y0 + 54 + i * paso + corrido, *ls, rx=rx)
    elipses = d.capas[marca:]
    del d.capas[marca:]
    for lado, actores in ((-1, izquierda), (1, derecha)):
        ax = x0 - distancia if lado < 0 else x0 + ancho_sistema + distancia
        for nombre, fila, claves in actores:
            ay = y0 + 54 + fila * paso
            for c in claves:
                # siempre al extremo de la elipse: así ninguna línea pasa por atrás de otra
                d.linea([(ax - lado * 18, ay - 4), (e[c].cx + lado * e[c].rx, e[c].cy)])
            d.actor(ax, ay - 30, nombre if isinstance(nombre, str) else nombre[0])
            if not isinstance(nombre, str):
                d.texto(ax, ay + 60, nombre[1], 13, "middle")
    d.capas += elipses
    if extra:
        extra(d, e)
    d.guardar(SAL / archivo)
    return e


def glam():
    diagrama(
        "Glam Eventos: diagrama de casos de uso", "Glam Eventos",
        [("cita", ["Solicitar cita"]),
         ("resp", ["Responder contrato"]),
         ("seg", ["Consultar seguimiento"]),
         ("det", ["Registrar detalles del servicio"]),
         ("ava", ["Registrar avance"]),
         ("pago", ["Registrar pago"]),
         ("agen", ["Administrar agenda y lugares"]),
         ("cont", ["Confeccionar contrato"]),
         ("inv", ["Enviar invitaciones"]),
         ("conf", ["Confirmar asistencia"])],
        [("Interesado", 2, ["cita", "resp", "seg", "inv"]), ("Invitado", 9, ["conf"])],
        [("Organizador", 4.4, ["seg", "det", "ava", "pago", "agen", "cont"]),
         (("Servicio", "de correo"), 8, ["cont", "inv"])],
        "glam-cu.svg")


def grow():
    def extra(d, e):
        a, b = e["video"], e["eva"]
        x = a.cx - 60
        d.relacion([(x, a.cy - a.ry + 2), (x, b.cy + b.ry - 2)], fin="abierta", guion=True)
        d.texto(x + 10, (a.cy + b.cy) / 2 + 1, "«extend»", 12)
        d.texto(x + 10, (a.cy + b.cy) / 2 + 15, "[falta información]", 12)
    casos = [("con", ["Contratar servicio"]), ("est", ["Consultar estado de la solicitud"]),
             ("sus", ["Confirmar suscripción"]), ("baja", ["Dar de baja la suscripción"]),
             ("ren", ["Renovar suscripción"]), ("far", ["Asignar farmacia"]), ("pro", ["Asignar profesional"]),
             ("eva", ["Evaluar solicitud"]), ("video", ["Programar videollamada"])]
    diagrama("GrowStronger: diagrama de casos de uso", "GrowStronger", casos,
             [("Cliente", 1.5, ["con", "est", "sus", "baja"]), ("Tiempo", 4, ["ren"]), ("Encargado", 5.7, ["far", "pro"]),
              ("Profesional", 8, ["eva", "video"])],
             [("Obra social", 0, ["con"]), (("Sistema", "de pago"), 2.6, ["con", "sus", "ren"]), ("Farmacia", 5, ["far"])],
             "grow-cu.svg", paso=58, saltos={"video": 14}, extra=extra)


def biblio():
    def extra(d, e):
        v = e["ver"]
        for clave, signo in (("pre", 1), ("ren", -1)):
            c = e[clave]
            a, b = (c.cx, c.cy + signo * c.ry), (v.cx, v.cy - signo * v.ry)
            d.relacion([a, b], fin="abierta", guion=True)
            d.texto(c.cx + 9, (a[1] + b[1]) / 2 + 4, "«include»", 12)
    casos = [("pre", ["Registrar préstamo"]), ("ver", ["Verificar estudiante regular"]),
             ("ren", ["Renovar préstamo"]), ("dev", ["Registrar devolución"]),
             ("cat", ["Administrar catálogo"]), ("eje", ["Administrar ejemplares"]),
             ("bib", ["Administrar bibliotecarios"])]
    diagrama("BiblioUTN: diagrama de casos de uso", "BiblioUTN", casos,
             [("Bibliotecario", 1.9, ["pre", "ren", "dev"]), ("Administrativo", 5.9, ["cat", "eje", "bib"])],
             [(("Sistema de", "Alumnado"), 1.35, ["ver"])],
             "biblio-cu.svg", saltos={"ver": 20, "ren": 20}, extra=extra)


def leonas():
    diagrama(
        "Leonas del Sur: diagrama de casos de uso", "Las Leonas del Sur",
        [("reg", ["Registrar nueva jugadora"]), ("act", ["Actualizar datos de la temporada"]),
         ("rev", ["Revisar inscripción"]), ("cat", ["Administrar categorías y managers"]),
         ("pag", ["Registrar pago"]), ("his", ["Consultar historial de pagos"]), ("deu", ["Listar deudoras"]),
         ("tra", ["Consultar trayectoria"]), ("dep", ["Completar datos deportivos"]),
         ("cam", ["Modificar número de camiseta"]), ("ven", ["Vencer cuotas e inscripciones"])],
        [("Tutor", .5, ["reg", "act"]), ("Manager", 8, ["tra", "dep", "cam"])],
        [("Secretaría", 1.8, ["rev", "cat"]), (("Administrador", "contable"), 5, ["pag", "his", "deu"]), ("Tiempo", 9.6, ["ven"])],
        "leonas-cu.svg", ancho_sistema=300)


# --- Guías de trabajos prácticos ----------------------------------------------

def edoc():
    diagrama("Evaluación docente: diagrama de casos de uso", "Evaluación docente",
             [("eva", ["Evaluar docente"]), ("con", ["Consultar resultados"]), ("hab", ["Habilitar evaluación"]),
              ("inf", ["Obtener informe por", "curso y materia"])],
             [("Alumno", 0, ["eva"]), (("Director de", "Departamento"), 2.5, ["hab", "inf"])],
             [("Docente", 1, ["con"])],
             "edoc-cu.svg", paso=62, ancho_sistema=250, distancia=100)


def taller():
    diagrama("Turnos del servicio técnico: diagrama de casos de uso", "Servicio técnico oficial",
             [("tur", ["Sacar turno"]), ("can", ["Cancelar turno"]), ("seg", ["Seguir la atención"]), ("con", ["Hacer una consulta"]),
              ("cot", ["Cotizar un automóvil"]), ("res", ["Responder consulta"]), ("ava", ["Registrar avance de la atención"]),
              ("tal", ["Administrar talleres autorizados"]), ("tar", ["Administrar tareas y repuestos"]),
              ("pre", ["Actualizar cotizaciones"])],
             [("Cliente", 2, ["tur", "can", "seg", "con", "cot"]), (("Administrador", "de la marca"), 7.6, ["res", "tal", "tar", "pre"])],
             [(("Registro Nacional", "del Automotor"), 0, ["tur"]), (("Servicio web", "del taller"), 4, ["tur", "can", "ava"])],
             "taller-cu.svg", ancho_sistema=290)


def biblioteca():
    def extra(d, e):
        a, b = e["pen"], e["dev"]
        x = a.cx
        d.relacion([(x, a.cy - a.ry), (x, b.cy + b.ry)], fin="abierta", guion=True)
        d.texto(x + 10, (a.cy + b.cy) / 2 - 3, "«extend»", 12)
        d.texto(x + 10, (a.cy + b.cy) / 2 + 12, "[vencido o dañado]", 12)
    diagrama("Biblioteca: diagrama de casos de uso", "Biblioteca",
             [("con", ["Consultar libro"]), ("pre", ["Registrar préstamo"]), ("dev", ["Registrar devolución"]),
              ("pen", ["Aplicar penalización"]), ("soc", ["Administrar socios"]), ("lib", ["Administrar libros y ejemplares"]),
              ("inf", ["Generar informe de libros"])],
             [("Socio", 0, ["con"]), ("Bibliotecario", 2.6, ["con", "pre", "dev", "soc"])],
             [(("Director de", "la biblioteca"), 5.9, ["lib", "inf"])],
             "biblioteca-cu.svg", ancho_sistema=290, saltos={"pen": 26}, extra=extra)


def cajero():
    d = Dibujo("Cajero automático: diagrama de casos de uso")
    d.rect(0, 0, 590, 420)
    d.texto(295, 24, "Cajero automático", 14, "middle", negrita=True)
    ys = {"ret": 70, "tra": 130, "mov": 274, "dep": 334, "rep": 390}  # el hueco del medio es para el incluido
    nombres = {"ret": "Retirar dinero", "tra": "Transferir fondos", "mov": "Consultar últimos movimientos",
               "dep": "Depositar efectivo", "rep": "Reponer efectivo"}
    marca = len(d.capas)
    e = {k: elipse(d, 145, y, nombres[k], rx=118) for k, y in ys.items()}
    v = elipse(d, 440, 202, "Identificar al cliente", rx=94)
    elipses = d.capas[marca:]
    del d.capas[marca:]
    d.actor(-120, 172, "Cliente")
    d.actor(-120, 364, "Operador")
    d.linea([(-102, 390), (e["rep"].cx - e["rep"].rx, e["rep"].cy)])
    d.actor(740, 172, "Sistema bancario")
    d.linea([(722, 202), (v.cx + v.rx, v.cy)])
    for c in ("ret", "tra", "mov", "dep"):
        d.linea([(-102, 202), (e[c].cx - e[c].rx, e[c].cy)])
        d.linea([(722, 202), (e[c].cx + e[c].rx, e[c].cy)])
    d.capas += elipses
    for c, t in (("ret", .80), ("tra", .93), ("mov", 1.07), ("dep", 1.20)):
        ang = math.pi * t  # las flechas llegan repartidas sobre el lado izquierdo
        fin = (v.cx + v.rx * math.cos(ang), v.cy - v.ry * math.sin(ang))
        d.relacion([(e[c].cx + e[c].rx - 10, e[c].cy + (8 if c in ("ret", "tra") else -8)), fin], fin="abierta", guion=True)
    for x, y in ((301, 117), (248, 178), (248, 236), (301, 297)):
        d.texto(x, y, "«include»", 11)
    d.guardar(SAL / "cajero-cu.svg")


def hospital():
    d = Dibujo("Hospital: diagrama de casos de uso, con herencia entre actores")
    d.rect(0, 0, 300, 470)
    d.texto(150, 22, "Hospital", 14, "middle", negrita=True)
    ys = {"adm": 62, "reg": 140, "nov": 212, "con": 268, "pre": 340, "ord": 420}
    nombres = {"adm": "Admitir paciente", "reg": "Registrar paciente", "nov": "Registrar novedad del tratamiento",
               "con": "Consultar tratamiento", "pre": "Prescribir tratamiento", "ord": "Ordenar comidas"}
    marca = len(d.capas)
    e = {k: elipse(d, 150, y, nombres[k], rx=122) for k, y in ys.items()}
    elipses = d.capas[marca:]
    del d.capas[marca:]

    def une(ax, ay, *claves, lado=-1):
        for c in claves:
            d.linea([(ax - lado * 18, ay), (e[c].cx + lado * e[c].rx, e[c].cy)])
    d.actor(-110, 32, "Administrativo")
    une(-110, 58, "adm")
    d.actor(-110, 212, "Personal médico")
    une(-110, 238, "nov", "con")
    d.actor(-190, 350, "Enfermera")
    d.actor(-60, 350, "Doctor")
    une(-60, 376, "pre")
    for x in (-190, -60):
        d.linea([(x, 344), (x, 326), (-110, 326)])
    d.relacion([(-110, 326), (-110, 294)], fin="triangulo")
    d.actor(420, 268, "Nutricionista")
    une(420, 294, "con", "ord", lado=1)
    d.actor(420, 394, "Sistema de cocina")
    une(420, 420, "ord", lado=1)
    d.capas += elipses
    d.relacion([(150, ys["reg"] - 19), (150, ys["adm"] + 19)], fin="abierta", guion=True)
    d.texto(160, (ys["reg"] + ys["adm"]) / 2 - 3, "«extend»", 12)
    d.texto(160, (ys["reg"] + ys["adm"]) / 2 + 12, "[no está registrado]", 12)
    d.guardar(SAL / "hospital-cu.svg")


def muebles():
    diagrama("Fábrica de muebles: diagrama de casos de uso", "Fábrica de muebles",
             [("arm", ["Armar hoja de ruta"]), ("mod", ["Modificar hoja de ruta"]), ("pla", ["Administrar plantillas de tareas"]),
              ("mar", ["Marcar tareas completadas"]), ("car", ["Cargar pedido"]), ("est", ["Consultar avance de los pedidos"]),
              ("ope", ["Administrar operarios y secciones"])],
             [(("Jefe de", "taller"), 1, ["arm", "mod", "pla"]), ("Operario", 3.4, ["mar"])],
             [("Dueño", 5, ["car", "est", "ope"])],
             "muebles-cu.svg", ancho_sistema=290)


def desempeno():
    diagrama("Evaluación de desempeño: diagrama de casos de uso", "Evaluación de desempeño",
             [("conf", ["Confeccionar evaluación semestral"]), ("rev", ["Revisar evaluación de un empleado"]),
              ("hasta", ["Consultar evaluaciones hasta una fecha"]), ("dos", ["Listar empleados con dos rechazos seguidos"]),
              ("eva", ["Evaluar empleado"]), ("rea", ["Consultar evaluaciones realizadas"]),
              ("not", ["Notificarse de la evaluación"]), ("mis", ["Consultar mis evaluaciones"]),
              ("emp", ["Administrar empleados y áreas"])],
             [("Gerente", 1.5, ["conf", "rev", "hasta", "dos"]), (("Director", "de área"), 5, ["eva", "rea"]),
              ("Empleado", 7.4, ["not", "mis"])],
             [(("Servicio", "de correo"), 0, ["conf"]), (("Recursos", "Humanos"), 8, ["emp"])],
             "desempeno-cu.svg", ancho_sistema=360, distancia=110)


if __name__ == "__main__":
    glam()
    grow()
    biblio()
    leonas()
    edoc()
    taller()
    biblioteca()
    cajero()
    hospital()
    muebles()
    desempeno()
