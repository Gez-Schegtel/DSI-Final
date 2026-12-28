"""Dibujos de la sección Exámenes: casos de uso, tarjetas CRC e informes impresos con su Warnier."""
import importlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA  # noqa: E402

cu = importlib.import_module("cu")
pila = importlib.import_module("practico-crc").pila
warnier = importlib.import_module("warnier")
hoja = warnier.hoja
SAL = AQUI.parent


def extiende(origen, destino, condicion, x=-60):
    """Flecha «extend» entre dos casos vecinos de la columna."""
    def dibujar(d, e):
        a, b = e[origen], e[destino]
        s = 1 if b.cy > a.cy else -1
        px = a.cx + x
        d.relacion([(px, a.cy + s * (a.ry - 2)), (px, b.cy - s * (b.ry - 2))], fin="abierta", guion=True)
        d.texto(px + 10, (a.cy + b.cy) / 2 - 1, "«extend»", 12)
        d.texto(px + 10, (a.cy + b.cy) / 2 + 13, f"[{condicion}]", 12)
    return dibujar


def casos_de_uso():
    c = lambda *pares: [(k, [t]) for k, t in pares]
    cu.diagrama("New Education: diagrama de casos de uso", "New Education",
                c(("reg", "Registrarse"), ("aut", "Autenticarse"), ("ins", "Inscribirse en un curso"), ("usu", "Administrar usuarios"),
                  ("doc", "Administrar docentes"), ("cur", "Administrar cursos"), ("mod", "Modificar curso"), ("rec", "Agregar recurso"),
                  ("gru", "Crear grupo"), ("asi", "Asignar alumnos a un grupo")) + [("pai", ["Agregar un nuevo", "paisaje de aprendizaje"])],
                [("Internauta", .5, ["reg", "aut"]), ("Administrador", 4, ["usu", "doc", "cur"])],
                [("Alumno", 2, ["ins"]), ("Docente", 8, ["mod", "rec", "gru", "asi", "pai"])], "edu-cu.svg")
    cu.diagrama("Agropecuario+: diagrama de casos de uso", "Agropecuario+",
                c(("reg", "Registrar empresa"), ("aut", "Autenticarse"), ("cam", "Administrar camiones"), ("con", "Contratar empresa de traslado"),
                  ("car", "Informar carga realizada"), ("seg", "Realizar seguimiento"), ("rec", "Informar recepción"), ("nov", "Registrar novedad del viaje")),
                [("Internauta", .5, ["reg", "aut"]), (("Empresa", "agropecuaria"), 3.6, ["con", "car", "seg"]), (("Empresa", "de faena"), 6.4, ["rec", "seg"])],
                [("AFIP", 0, ["reg"]), (("Empresa", "de transporte"), 2.2, ["cam", "seg"]), ("ATP", 4.6, ["car"]), ("Camionero", 7, ["nov"])],
                "agro-cu.svg", paso=54, ancho_sistema=290)
    cu.diagrama("Beautiful: diagrama de casos de uso", "Beautiful",
                c(("reg", "Registrarse"), ("aut", "Autenticarse"), ("con", "Realizar consulta en línea"), ("res", "Reservar servicio"),
                  ("avi", "Activar avisos de turno"), ("his", "Consultar servicios realizados"), ("env", "Enviar aviso de turno"),
                  ("tur", "Consultar turnos"), ("asi", "Asignar especialista a un turno"), ("inf", "Generar informe de servicios")),
                [("Internauta", .5, ["reg", "aut"]), ("Cliente", 3.5, ["con", "res", "avi", "his"]), ("Tiempo", 6.4, ["env"])],
                [("Especialista", 1.2, ["con"]), (("Entidad", "de pago"), 3.2, ["con", "res"]), (("Servicio", "de mensajes"), 5.6, ["env"]),
                 ("Administrador", 8, ["tur", "asi", "inf"])], "bea-cu.svg", ancho_sistema=290)
    cu.diagrama("Sonrisa Feliz: diagrama de casos de uso", "Sonrisa Feliz",
                c(("tur", "Registrar turno"), ("pac", "Completar datos del paciente"), ("aut", "Autorizar consulta"),
                  ("inf", "Generar informe de trabajos"), ("ini", "Agregar odontograma inicial"), ("act", "Actualizar odontograma"),
                  ("nue", "Consultar pacientes nuevos"), ("mon", "Consultar montos por odontólogo")),
                [("Secretaria", 1.5, ["tur", "pac", "aut", "inf"]), ("Odontólogo", 4.8, ["ini", "act"])],
                [("Obra social", 2, ["aut"]), (("Director", "de la clínica"), 6.4, ["nue", "mon"])], "son-cu.svg", ancho_sistema=290)
    cu.diagrama("Parques Nacionales: diagrama de casos de uso", "Protección de especies",
                c(("reg", "Registrar especie bajo amenaza"), ("ras", "Registrar rastreo"), ("map", "Generar mapa de conservación"),
                  ("esp", "Administrar especies buscadas"), ("gua", "Administrar guardaparques")),
                [("Guardaparque", .7, ["reg", "ras"])],
                [("GPS", 0, ["reg"]), (("Director Nacional", "de Conservación"), 2, ["map"]), ("Administrador", 4.2, ["esp", "gua"])],
                "par-cu.svg", paso=58, ancho_sistema=300, distancia=130, saltos={"ras": 16}, extra=extiende("ras", "reg", "estado más crítico"))
    cu.diagrama("Distribuidora de pinturas: diagrama de casos de uso", "Distribuidora de pinturas",
                c(("aut", "Autenticarse"), ("ped", "Realizar pedido"), ("res", "Responder aprobación parcial"), ("his", "Consultar historial de pedidos"),
                  ("cta", "Consultar estado de cuenta"), ("apr", "Aprobar pedido"), ("pin", "Administrar pinturas"), ("inf", "Generar informe de stock"),
                  ("env", "Preparar envío"), ("ent", "Registrar entrega")),
                [("Internauta", 0, ["aut"]), (("Referente de", "la pinturería"), 2.6, ["ped", "res", "his", "cta"])],
                [("Encargado", 6, ["apr", "pin", "inf"]), ("Despachador", 8.6, ["env", "ent"])], "pin-cu.svg", ancho_sistema=290)
    cu.diagrama("Solicitudes de compra de la Secretaría de Ciencia y Tecnología: diagrama de casos de uso", "Solicitudes de compra",
                c(("hab", "Habilitar carga de solicitudes"), ("sol", "Solicitar compra"), ("con", "Controlar solicitudes"),
                  ("pre", "Preadjudicar ofertas"), ("cua", "Controlar cuadro comparativo"), ("rec", "Registrar recepción de artículos"),
                  ("gru", "Administrar grupos y proyectos"), ("ofe", "Presentar oferta"), ("lic", "Iniciar licitación"),
                  ("gen", "Generar cuadro comparativo"), ("oco", "Generar orden de compra"), ("opa", "Generar orden de pago"),
                  ("adm", "Administrar proveedores y artículos")),
                [(("Responsable de", "centro o grupo"), 2, ["sol", "pre"]), ("Proveedor", 7, ["ofe"])],
                [(("Secretaría de", "Ciencia y Tecnología"), 3, ["hab", "con", "cua", "rec", "gru"]),
                 (("Responsable", "de compras"), 9.8, ["lic", "gen", "oco", "opa", "adm"])], "com-cu.svg", ancho_sistema=300)
    cu.diagrama("Off-Side: diagrama de casos de uso", "Off-Side",
                c(("reg", "Registrarse"), ("aut", "Autenticarse"), ("jug", "Agregar jugador a equipo"), ("par", "Consultar partidos"),
                  ("res", "Consultar resultados"), ("equ", "Agregar equipo"), ("ins", "Inscribir equipo a torneo"), ("pag", "Pagar inscripción"),
                  ("baj", "Dar de baja preinscripciones"), ("tor", "Cargar torneo"), ("fix", "Cargar fixture"), ("rdo", "Registrar resultado")),
                [("Internauta", .5, ["reg", "aut"]), ("Jugador", 3, ["jug", "par", "res"]), (("Responsable", "del equipo"), 6, ["equ", "ins", "pag"]),
                 ("Tiempo", 8.6, ["baj"])],
                [(("Servicio", "de correo"), 5, ["ins"]), (("Entidad", "financiera"), 7, ["pag"]), ("Administrativo", 10, ["tor", "fix", "rdo"])],
                "off-cu.svg", ancho_sistema=290)
    cu.diagrama("Músculo, primer parcial 2021: diagrama de casos de uso", "Músculo",
                c(("ver", "Consultar series"), ("reg", "Registrarse"), ("aut", "Autenticarse"), ("sus", "Contratar suscripción"),
                  ("uni", "Unirse a una serie"), ("rut", "Ver rutina"), ("dej", "Dejar la serie"), ("pro", "Consultar progreso"), ("exp", "Exportar progreso")),
                [("Internauta", 1, ["ver", "reg", "aut"]), ("Usuario", 5.6, ["sus", "uni", "rut", "dej", "pro", "exp"])],
                [(("Entidad", "de pago"), 3, ["sus"])], "mus-cu.svg")
    cu.diagrama("Músculo, segundo parcial 2021: diagrama de casos de uso con la clave oficial", "Músculo",
                c(("vis", "Visitar secciones"), ("vid", "Ver videos cortos"), ("reg", "Registrar"), ("aut", "Autenticar"), ("con", "Contratar suscripción"),
                  ("pro", "Ver progreso"), ("uni", "Unirse a serie"), ("ase", "Requerir asesoramiento"), ("aba", "Abandonar serie"),
                  ("lev", "Levantar serie de ejercicios"), ("ser", "Visualizar series"), ("seg", "Visualizar seguimiento"),
                  ("alt", "Dar alta/baja instructor"), ("inf", "Generar informes"), ("car", "Cargar videos cortos")),
                [("Internauta", 1.5, ["vis", "vid", "reg", "aut"]), ("Cliente", 6, ["con", "pro", "uni", "ase", "aba"])],
                [("Instructor", 10, ["lev", "ser", "seg"]), ("Administrador", 13, ["alt", "inf", "car"])], "mus2-cu.svg", paso=46, ancho_sistema=280)
    cu.diagrama("Músculo, segundo parcial 2021: diagrama incompleto que daba el examen", "Músculo",
                c(("vis", "Visitar secciones"), ("vid", "Ver videos cortos"), ("reg", "( 1 )"), ("aut", "Autenticar"), ("con", "Contratar suscripción"),
                  ("pro", "Ver progreso"), ("uni", "( 2 )"), ("ase", "Requerir asesoramiento"), ("aba", "Abandonar serie"),
                  ("lev", "Levantar serie de ejercicios"), ("ser", "Visualizar series"), ("seg", "( 3 )"),
                  ("alt", "Dar alta/baja instructor"), ("inf", "( 4 )"), ("car", "Cargar videos cortos")),
                [("Internauta", 1, ["vis", "vid", "reg"]), ("Cliente", 6, ["con", "pro", "uni", "ase", "aba"])],
                [("Instructor", 10, ["lev", "ser", "seg"]), ("Administrador", 13, ["alt", "inf", "car"])], "mus2-cu-dado.svg", paso=46, ancho_sistema=280)
    cu.diagrama("Club ecuestre: diagrama de casos de uso", "Club ecuestre",
                c(("reg", "Registrarse como socio"), ("aut", "Autenticarse"), ("pas", "Inscribirse en un paseo"), ("cur", "Inscribirse en un curso"),
                  ("est", "Reservar establo"), ("cuo", "Pagar cuota"), ("asi", "Consultar cursos y paseos asignados"), ("fin", "Finalizar curso o paseo"),
                  ("ccu", "Cargar curso"), ("cpa", "Cargar paseo"), ("des", "Designar instructor"), ("inf", "Generar informes mensuales")),
                [("Internauta", .8, ["reg", "aut", "pas"]), ("Socio", 3.8, ["pas", "cur", "est", "cuo"]), ("Instructor", 6.6, ["asi", "fin"])],
                [(("Plataforma", "de pago"), 3, ["reg", "cuo"]), ("Administrativo", 9.5, ["ccu", "cpa", "des", "inf"])], "ecu-cu.svg", ancho_sistema=310)
    cu.diagrama("FeedTheWorld: diagrama de casos de uso", "FeedTheWorld",
                c(("rco", "Registrarse como consumidor"), ("neg", "Inscribir negocio"), ("aut", "Autenticarse"), ("ofe", "Consultar ofertas"),
                  ("map", "Consultar comercios cercanos"), ("com", "Comprar oferta"), ("pub", "Publicar oferta"), ("ent", "Registrar entrega")),
                [("Internauta", 1, ["rco", "neg", "aut"]), ("Consumidor", 4, ["ofe", "map", "com"])],
                [(("Servicio", "de mapas"), 2.6, ["map"]), ("Mercado Pago", 4.8, ["com"]), ("Negocio", 7, ["pub", "ent"])], "feed-cu.svg", ancho_sistema=290)
    cu.diagrama("CLIVIXA: diagrama de casos de uso", "Pagos a proveedores",
                c(("aut", "Autenticarse"), ("prv", "Administrar proveedores"), ("fac", "Registrar factura"), ("pro", "Programar pago a proveedor"),
                  ("ate", "Autorizar pago"), ("rep", "Consultar reportes de pagos"), ("pag", "Consultar pagos"), ("imp", "Imprimir comprobante"),
                  ("rcl", "Realizar reclamo"), ("rec", "Registrar recibo")),
                [("Internauta", 0, ["aut"]), (("Auxiliar", "administrativo"), 2.3, ["prv", "fac", "pro"])],
                [(("Gerente", "administrativo"), 4.4, ["ate", "rep"]), ("Proveedor", 7.5, ["pag", "imp", "rcl", "rec"])], "cli-cu.svg", ancho_sistema=290)
    cu.diagrama("Meteoritos: diagrama de casos de uso", "Hallazgos de meteoritos",
                c(("reg", "Registrarse"), ("aut", "Autenticarse"), ("pub", "Consultar hallazgos publicados"), ("rep", "Reportar meteorito"),
                  ("seg", "Consultar seguimiento"), ("ini", "Registrar análisis inicial"), ("cer", "Certificar hallazgo"), ("der", "Derivar meteorito"),
                  ("res", "Registrar resultado"), ("dev", "Registrar devolución")),
                [("Internauta", 1, ["reg", "aut", "pub"]), ("Reportador", 3.6, ["rep", "seg"]), (("Personal de", "la Asociación"), 7.2, ["seg", "dev"])],
                [("Especialista", 5.6, ["ini", "cer", "der"]), ("Laboratorio", 8, ["der", "res"])], "met-cu.svg", ancho_sistema=300)
    cu.diagrama("Cupón3: diagrama de casos de uso", "Cupón3",
                c(("reg", "Registrarse"), ("bol", "Suscribirse al boletín"), ("com", "Comprar cupón"), ("can", "Canjear cupón en línea"),
                  ("pub", "Anunciar cupón"), ("seg", "Consultar seguimiento de cupones"), ("cje", "Registrar canje"), ("dat", "Registrar comercio"),
                  ("val", "Validar cupón"), ("env", "Enviar ofertas del día"), ("baj", "Dar de baja cupones sin mínimo"), ("tra", "Transferir al comercio")),
                [("Internauta", .5, ["reg", "bol"]), ("Cliente", 2.7, ["com", "can"]), ("Comercio", 5, ["pub", "seg", "cje"]), ("Tiempo", 9.5, ["env", "baj"])],
                [(("Entidad", "de pago"), 2, ["com"]), (("Personal", "de Cupón3"), 7.8, ["dat", "val", "tra"])], "cup-cu.svg", ancho_sistema=300)


def crc():
    pila("New Education: tarjetas CRC de PaisajeAprendizaje, Actividad y Curso", "edu-crc.svg", [
        ("PaisajeAprendizaje", "reunir las actividades que un docente propone para un curso.", [
            ("Conocer su nombre y su fecha de creación", None), ("Agregar una actividad", "Actividad"),
            ("Informar qué actividades tiene en un cruce", "Actividad")]),
        ("Actividad", "describir lo que se hace en un cruce de nivel e inteligencia.", [
            ("Conocer su descripción", None), ("Conocer el nivel de Bloom que ejercita", "NivelBloom"),
            ("Conocer la inteligencia que estimula", "Inteligencia"), ("Conocer si es obligatoria, de repaso u opcional", "TipoActividad")]),
        ("Curso", "ser el lugar donde el docente enseña y el alumno aprende.", [
            ("Conocer su código y su nombre", None), ("Saber si ya tiene un paisaje de aprendizaje", "PaisajeAprendizaje"),
            ("Recibir su paisaje de aprendizaje", "PaisajeAprendizaje")])])
    pila("Agropecuario+: tarjetas CRC de Camion, EmpresaTransporte y Traslado", "agro-crc.svg", [
        ("Camion", "decir si puede hacer un viaje.", [
            ("Conocer su patente, su tipo, su capacidad y su conductor", None),
            ("Determinar si lleva una cantidad a una provincia", "Provincia"), ("Determinar si está libre en una fecha", "Traslado")]),
        ("EmpresaTransporte", "ofrecer sus camiones a las empresas agropecuarias.", [
            ("Conocer su CUIT, su razón social y su contacto", None), ("Conocer sus camiones", "Camion"),
            ("Informar cuáles están disponibles para un viaje", "Camion")]),
        ("Traslado", "registrar lo que acordaron las tres empresas.", [
            ("Conocer su número, su fecha y hora de carga y su estado", None), ("Conocer la cantidad de animales", None),
            ("Conocer la empresa de origen y la de destino", "Empresa"), ("Conocer el camión asignado", "Camion")])])
    pila("Beautiful: tarjetas CRC de Servicio, Turno y Reserva", "bea-crc.svg", [
        ("Servicio", "describir lo que ofrece la estética y qué hay que saber para hacerlo.", [
            ("Conocer su nombre, su precio y su duración", None), ("Conocer las características que hay que pedir", "Caracteristica"),
            ("Conocer sus turnos", "Turno"), ("Calcular la seña (50 % del precio)", None)]),
        ("Turno", "decir si un horario se puede reservar.", [
            ("Conocer su fecha y su hora", None), ("Saber si está libre", None), ("Ocuparse", None)]),
        ("Reserva", "registrar qué servicio pidió un cliente, para cuándo y qué pagó.", [
            ("Conocer su número, su fecha y las observaciones", None), ("Conocer al cliente, el servicio y el turno", "Cliente, Servicio, Turno"),
            ("Agregar el detalle de una característica", "DetalleReserva"), ("Agregar un pago", "Pago")])])
    pila("Sonrisa Feliz: tarjetas CRC de Odontograma, Paciente y Trabajo", "son-crc.svg", [
        ("Odontograma", "mostrar el estado de la boca de un paciente y lo que hay que hacerle.", [
            ("Conocer su fecha y quién lo hizo", "Odontologo"), ("Agregar un trabajo en un diente o general", "Item"),
            ("Calcular el monto total", "Item"), ("Imprimirse para la autorización", "Item")]),
        ("Paciente", "representar a la persona que se atiende en la clínica.", [
            ("Conocer sus datos personales y su número de afiliado", None), ("Conocer su obra social", "ObraSocial"),
            ("Conocer los datos que se piden a las pacientes mujeres", "DatosMujer"), ("Saber si ya tiene odontograma", "Odontograma")]),
        ("Trabajo", "describir una prestación que cobra la clínica.", [
            ("Conocer su nombre y su precio", None), ("Conocer si es general o se hace en un diente", None)])])
    pila("Parques Nacionales: tarjetas CRC de Especie, Registro y Rastreo", "par-crc.svg", [
        ("Especie", "que el guardaparque identifique al animal que está viendo.", [
            ("Conocer su nombre, su descripción y su foto", None), ("Conocer su estado de conservación", "EstadoConservacion"),
            ("Saber si es una de las especies buscadas", None)]),
        ("Registro", "dejar asentado que se vio una especie en un lugar y un momento.", [
            ("Conocer su fecha, su hora y sus coordenadas", None), ("Conocer la especie identificada", "Especie"),
            ("Conocer quién lo hizo", "Guardaparque"), ("Conocer el rastreo, si lo hubo", "Rastreo")]),
        ("Rastreo", "guardar cómo se intentó apresar al ejemplar y con qué se lo sigue.", [
            ("Conocer el método usado", None), ("Conocer el ID del rastreador colocado", None), ("Conocer si se logró apresar al animal", None)])])
    pila("Distribuidora de pinturas: tarjetas CRC de Pedido, ItemPedido, Pintura y Pintureria", "pin-crc.svg", [
        ("Pedido", "reunir lo que pide una pinturería y seguirlo hasta la entrega.", [
            ("Conocer su número, su fecha y su estado", None), ("Agregar un ítem", "ItemPedido"), ("Calcular el total", "ItemPedido"),
            ("Conocer la forma de pago", "FormaPago"), ("Conocer quién lo hizo", "Pintureria")]),
        ("ItemPedido", "decir cuánto se pide de una pintura y con qué urgencia.", [
            ("Conocer la cantidad de latas", None), ("Conocer la pintura pedida y la prioridad", "Pintura, Prioridad"),
            ("Calcular el subtotal", "Pintura")]),
        ("Pintura", "describir un producto que vende la distribuidora.", [
            ("Conocer su marca, su color, su calidad y su precio", None), ("Conocer su stock", None), ("Determinar si alcanza para una cantidad", None)]),
        ("Pintureria", "representar al comercio que compra.", [
            ("Conocer su nombre, su dirección y su referente", None), ("Saber si tiene cuenta corriente", "CuentaCorriente"),
            ("Conocer sus pedidos", "Pedido")])])
    pila("Solicitudes de compra: tarjetas CRC de Solicitud, ItemSolicitud y Grupo", "com-crc.svg", [
        ("Solicitud", "reunir lo que un grupo necesita comprar para un proyecto.", [
            ("Conocer su número, su fecha y su estado", None), ("Conocer quién la pide y para qué proyecto", "Grupo, Proyecto"),
            ("Conocer a qué área se imputa el gasto", "AreaPatrimonio"), ("Agregar un artículo pedido", "ItemSolicitud"),
            ("Calcular el total", "ItemSolicitud")]),
        ("ItemSolicitud", "decir qué se pide, cuánto y a quién se le podría comprar.", [
            ("Conocer su código de Comprar, su descripción, su cantidad y su precio", None), ("Conocer el artículo pedido", "Articulo"),
            ("Conocer a los proveedores sugeridos, tres o más", "Proveedor"), ("Calcular su total", None)]),
        ("Grupo", "representar al centro o grupo que investiga y pide.", [
            ("Conocer su sigla y su nombre", None), ("Conocer si está habilitado para cargar", None), ("Conocer sus proyectos", "Proyecto")])])
    pila("Off-Side: tarjetas CRC de Equipo, Persona, Inscripcion y Torneo", "off-crc.svg", [
        ("Equipo", "agrupar a los jugadores que compiten juntos. (Tema 1)", [
            ("Conocer su nombre y su clave de inscripción", None), ("Validar la clave que ingresa un jugador", None),
            ("Saber si está completo (máximo 7)", "Persona"), ("Agregar un jugador", "Persona")]),
        ("Persona", "representar a quien está registrado en el sitio, juegue o no. (Tema 1)", [
            ("Conocer su DNI, su nombre, su correo y su teléfono", None), ("Validar su contraseña", None),
            ("Conocer los equipos en los que juega", "Equipo")]),
        ("Inscripcion", "vincular un equipo con el torneo que va a jugar. (Tema 2)", [
            ("Conocer su número, su fecha y su estado", None), ("Conocer el equipo que se inscribe", "Equipo"),
            ("Quedar pendiente de pago al registrarse", None), ("Conocer su pago, cuando se hace", "Pago")]),
        ("Torneo", "representar un campeonato y saber si admite equipos. (Tema 2)", [
            ("Conocer su nombre, sus fechas, su modalidad y su arancel", None), ("Saber si la inscripción está abierta", None),
            ("Conocer los equipos inscriptos", "Inscripcion"), ("Saber si un equipo ya está inscripto", "Inscripcion")])])
    pila("Músculo: tarjetas CRC de SuscripcionCliente y Cliente", "mus2-crc.svg", [
        ("SuscripcionCliente", "registrar qué suscripción contrató un cliente y si sigue vigente.", [
            ("Conocer su fecha de inicio", None), ("Conocer la suscripción contratada", "Suscripcion"), ("Conocer su estado", "TipoEstado"),
            ("Conocer su pago", "Pago"), ("Saber si está vigente en una fecha", "Suscripcion")]),
        ("Cliente", "representar a la persona registrada en el sitio.", [
            ("Conocer sus datos personales y de contacto", None), ("Conocer sus suscripciones", "SuscripcionCliente"),
            ("Saber si tiene una suscripción activa", "SuscripcionCliente")])])

    pila("El Arriero: tarjetas CRC de Grupo, Audicion, Calificacion y Demo", "arr-crc.svg", [
        ("Grupo", "representar a una banda que quiere grabar con la discográfica.", [
            ("Conocer su nombre, su tipo de música y su antigüedad", None), ("Conocer a sus integrantes", "Integrante"),
            ("Conocer los demos que presentó", "Demo"), ("Calcular su promedio en las audiciones", "Audicion")]),
        ("Audicion", "representar el show que una banda hace ante la empresa.", [
            ("Conocer su fecha", None), ("Recibir la calificación de un empleado", "Calificacion"), ("Calcular el puntaje promedio", "Calificacion")]),
        ("Calificacion", "guardar la opinión de una persona sobre una audición.", [
            ("Conocer el puntaje", None), ("Conocer si le gustó y qué mejoraría", None), ("Conocer quién la puso", "Empleado")]),
        ("Demo", "ser la muestra con la que se decide si la banda sigue.", [
            ("Conocer su fecha", None), ("Conocer los temas incluidos", "Tema"), ("Determinar si cumple los criterios de la semana", "Criterio"),
            ("Conocer quién lo escuchó", "Empleado"), ("Conocer su comprobante, si fue aceptado", "Comprobante")])])
    pila("CLIVIXA: tarjetas CRC de Pago, Factura y Empresa", "cli-crc.svg", [
        ("Pago", "cancelar una o más facturas de un proveedor.", [
            ("Conocer su número, su fecha y su estado", None), ("Conocer el medio de pago", "MedioPago"),
            ("Agregar una factura", "Factura"), ("Agregar una retención", "Retencion"), ("Calcular el neto a pagar", "Factura, Retencion")]),
        ("Factura", "representar lo que una empresa le debe a un proveedor.", [
            ("Conocer su número, su fecha, su vencimiento y su importe", None), ("Conocer el proveedor que la emitió", "Proveedor"),
            ("Saber si está pendiente", None), ("Saber si es de un proveedor", "Proveedor")]),
        ("Empresa", "representar a una de las compañías de la corporación.", [
            ("Conocer su CUIT, su razón social y su rubro", None), ("Conocer sus facturas pendientes con un proveedor", "Factura"),
            ("Conocer si es agente de retención", None), ("Calcular las retenciones de un monto", "TipoRetencion")])])
    pila("Meteoritos: tarjetas CRC de Meteorito, Clasificacion y Persona", "met-crc.svg", [
        ("Meteorito", "representar un hallazgo y en qué etapa del estudio está.", [
            ("Conocer su número, fecha, coordenadas, foto, tamaño y peso", None), ("Conocer su clasificación", "Clasificacion"),
            ("Conocer quién lo reportó y cuándo contactarlo", "Persona"), ("Agregar un análisis", "Analisis"), ("Conocer su estado", None)]),
        ("Clasificacion", "ordenar los meteoritos en niveles.", [
            ("Conocer su nombre y su nivel", None), ("Conocer sus subniveles", "Clasificacion")]),
        ("Persona", "representar a quien reporta o analiza un hallazgo.", [
            ("Conocer su DNI, su nombre y su contacto", None), ("Conocer los meteoritos que reportó", "Meteorito")])])


def papel(titulo, archivo, lineas, columnas=78):
    """Diseño impreso: cada línea es texto a ancho fijo. X(n) es alfanumérico y 9(n), numérico."""
    d = Dibujo(titulo)
    a, h = 7.3, 19
    w = columnas * a + 40
    d.rect(0, 0, w, len(lineas) * h + 36)
    for i, l in enumerate(lineas):
        y = 32 + i * h
        if set(l.strip()) == {"-"} and l.strip():
            d.linea([(20, y - 5), (w - 20, y - 5)])
            continue
        if l.strip():
            d.crudo(f'<text x="20" y="{y}" font-family="\'Liberation Mono\',\'DejaVu Sans Mono\',monospace" font-size="12.2" fill="{TINTA}" '
                    f'xml:space="preserve" textLength="{len(l) * a:.1f}" lengthAdjust="spacingAndGlyphs">{l.replace("&", "&amp;")}</text>')
    d.guardar(SAL / archivo)


def arbol(titulo, archivo, raiz):
    d = Dibujo(titulo)
    warnier._dibujar(d, 0, 0, raiz)
    d.guardar(SAL / archivo)


def informes():
    papel("Diseño impreso del informe para el Colegio de Odontólogos", "son-papel.svg", [
        "SONRISA FELIZ                                           Página: 9(3) de 9(3)",
        "         TRABAJOS REALIZADOS - Mes: X(10) Año: 9(4)",
        "Odontólogo: X(35)          Matrícula: 9(6)      Emitido: 99/99/9999",
        "-",
        "Obra social: X(30)",
        "    Paciente               1.ª consulta   Trabajo                      Monto",
        "    X(22)                  99/99/9999     X(20)                    9(6),99",
        "    X(22)                  99/99/9999     X(20)                    9(6),99",
        "                                     Total de la obra social:      9(8),99",
        "",
        "Obra social: X(30)",
        "    X(22)                  99/99/9999     X(20)                    9(6),99",
        "                                     Total de la obra social:      9(8),99",
        "-",
        "                                     TOTAL DEL ODONTÓLOGO:         9(9),99"])
    trab = ("Trabajo", "k veces", [hoja("Paciente"), hoja("Fecha de primera consulta"), hoja("Nombre del trabajo"), hoja("Monto")])
    arbol("Warnier del informe para el Colegio de Odontólogos", "son-warnier.svg", ("Trabajos\nrealizados", "", [
        ("Cabecera", "1 vez", [hoja("Mes"), hoja("Año"), hoja("Odontólogo"), hoja("Matrícula"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]), ("Cuerpo", "1 vez", [
            ("Obra social", "m veces", [("Cabecera", "1 vez", [hoja("Nombre")]), ("Cuerpo", "1 vez", [trab]),
                                        ("Pie", "1 vez", [hoja("Total de la obra social")])])])])]),
        ("Pie", "1 vez", [hoja("Total del odontólogo")])]))
    papel("Diseño impreso de los turnos realizados en un mes", "bea-papel.svg", [
        "BEAUTIFUL                                               Página: 9(3) de 9(3)",
        "              TURNOS REALIZADOS - Mes: X(10)  Año: 9(4)",
        "Emitido: 99/99/9999",
        "-",
        "Servicio: X(25)",
        "    Fecha y hora        Cliente                          Especialista",
        "    99/99/9999 99:99    X(30)                            X(25)",
        "    99/99/9999 99:99    X(30)                            X(25)",
        "                                   Total del servicio: 9(4) turnos",
        "",
        "Servicio: X(25)",
        "    99/99/9999 99:99    X(30)                            X(25)",
        "                                   Total del servicio: 9(4) turnos",
        "-",
        "                                   TOTAL GENERAL:      9(5) turnos"])
    turno = ("Turno", "k veces", [hoja("Fecha y hora"), hoja("Cliente"), hoja("Especialista")])
    serv = ("Servicio", "m veces", [("Cabecera", "1 vez", [hoja("Nombre del servicio")]), ("Cuerpo", "1 vez", [turno]),
                                    ("Pie", "1 vez", [hoja("Total del servicio")])])
    arbol("Warnier del informe de turnos realizados", "bea-warnier.svg", ("Turnos\nrealizados", "", [
        ("Cabecera", "1 vez", [hoja("Mes"), hoja("Año"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]), ("Cuerpo", "1 vez", [serv])])]),
        ("Pie", "1 vez", [hoja("Total general")])]))
    papel("Diseño impreso del fixture de la fase inicial", "off-papel.svg", [
        "OFF-SIDE                                                Página: 9(2) de 9(2)",
        "                    FIXTURE - FASE INICIAL",
        "Torneo: X(40)                                         Emitido: 99/99/9999",
        "-",
        "Grupo 9(2)",
        "    Fecha        Hora     Local            Resultado      Visitante",
        "    99/99/9999   99:99    X(20)            [   ] - [   ]  X(20)",
        "    99/99/9999   99:99    X(20)            [   ] - [   ]  X(20)",
        "",
        "Grupo 9(2)",
        "    99/99/9999   99:99    X(20)            [   ] - [   ]  X(20)",
        "-",
        "                                           Total de partidos: 9(3)"])
    part = ("Partido", "k veces", [hoja("Fecha"), hoja("Hora"), hoja("Equipo local"), hoja("Resultado (a mano)"), hoja("Equipo visitante")])
    arbol("Warnier del fixture", "off-warnier.svg", ("Fixture", "", [
        ("Cabecera", "1 vez", [hoja("Nombre del torneo"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]),
                             ("Cuerpo", "1 vez", [("Grupo", "m veces", [("Cabecera", "1 vez", [hoja("N.º de grupo")]), ("Cuerpo", "1 vez", [part])])])])]),
        ("Pie", "1 vez", [hoja("Total de partidos")])]))
    papel("Diseño impreso del boarding pass", "cielo-papel.svg", [
        "AEROLÍNEA CIELO                                              BOARDING PASS",
        "-",
        "Pasajero: X(40)                                  Pasaporte: X(12)",
        "Reserva:  X(8)                                   Edad: 9(3)",
        "-",
        "Vuelo      Desde                Hacia                Fecha        Hora",
        "X(6)       X(18)                X(18)                99/99/9999   99:99",
        "-",
        "Puerta: X(4)        Asiento: X(4)        Ubicación: X(8)        Emergencia: X(2)",
        "",
        "                  [ código QR con la reserva y el asiento ]"], 82)
    arbol("Warnier del boarding pass", "cielo-warnier.svg", ("Boarding\npass", "", [
        ("Cabecera", "1 vez", [hoja("Nombre de la aerolínea"), hoja("Título")]),
        ("Cuerpo", "1 vez", [("Pasajero", "1 vez", [hoja("Nombre y apellido"), hoja("Pasaporte"), hoja("Edad")]),
                             ("Reserva", "1 vez", [hoja("Código")]),
                             ("Vuelo", "1 vez", [hoja("Número"), hoja("Origen"), hoja("Destino"), hoja("Fecha"), hoja("Hora"), hoja("Puerta")]),
                             ("Asiento", "1 vez", [hoja("Número"), hoja("Ubicación"), hoja("Fila de emergencia")])]),
        ("Pie", "1 vez", [hoja("Código QR")])]))
    papel("Diseño impreso de los inscriptos a los cursos", "ecu-papel.svg", [
        "CLUB ECUESTRE                                           Página: 9(3) de 9(3)",
        "          INSCRIPTOS A CURSOS DE EQUITACIÓN - Mes: X(10) Año: 9(4)",
        "Emitido: 99/99/9999",
        "-",
        "Curso: X(30)            Cupo: 9(3)          Instructor: X(25)",
        "    DNI          Apellido y nombre                    Fecha de inscripción",
        "    9(8)         X(35)                                99/99/9999",
        "    9(8)         X(35)                                99/99/9999",
        "                                        Inscriptos en el curso: 9(3)",
        "",
        "Curso: X(30)            Cupo: 9(3)          Instructor: X(25)",
        "    9(8)         X(35)                                99/99/9999",
        "                                        Inscriptos en el curso: 9(3)",
        "-",
        "                                        TOTAL DE INSCRIPTOS:    9(4)"])
    ins = ("Inscripto", "k veces", [hoja("DNI"), hoja("Apellido y nombre"), hoja("Fecha de inscripción")])
    arbol("Warnier del informe de inscriptos", "ecu-warnier.svg", ("Inscriptos\na cursos", "", [
        ("Cabecera", "1 vez", [hoja("Mes"), hoja("Año"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]), ("Cuerpo", "1 vez", [
            ("Curso", "m veces", [("Cabecera", "1 vez", [hoja("Nombre"), hoja("Cupo"), hoja("Instructor")]), ("Cuerpo", "1 vez", [ins]),
                                  ("Pie", "1 vez", [hoja("Inscriptos en el curso")])])])])]),
        ("Pie", "1 vez", [hoja("Total de inscriptos")])]))
    papel("Diseño impreso del informe semanal de casos", "atp-papel.svg", [
        "ATP - INTELIGENCIA FISCAL                               Página: 9(3) de 9(3)",
        "         CASOS ANALIZADOS POR AGENTE - Semana del 99/99/9999 al 99/99/9999",
        "Emitido: 99/99/9999",
        "-",
        "Agente: X(35)                                                Legajo: 9(5)",
        "    CUIT            Razón social               Períodos             Interés",
        "    99-9(8)-9       X(25)                      99/9999 - 99/9999    X(2)",
        "    99-9(8)-9       X(25)                      99/9999 - 99/9999    X(2)",
        "                      Casos del agente: 9(4)      Con interés fiscal: 9(4)",
        "",
        "Agente: X(35)                                                Legajo: 9(5)",
        "    99-9(8)-9       X(25)                      99/9999 - 99/9999    X(2)",
        "                      Casos del agente: 9(4)      Con interés fiscal: 9(4)",
        "-",
        "                      TOTAL DE CASOS:   9(5)      Con interés fiscal: 9(5)"])
    caso = ("Caso", "k veces", [hoja("CUIT"), hoja("Razón social"), hoja("Período desde"), hoja("Período hasta"), hoja("Interés fiscal")])
    arbol("Warnier del informe semanal", "atp-warnier.svg", ("Casos\nanalizados", "", [
        ("Cabecera", "1 vez", [hoja("Semana desde"), hoja("Semana hasta"), hoja("Fecha de emisión")]),
        ("Cuerpo", "1 vez", [("Página", "n veces", [("Cabecera", "1 vez", [hoja("N.º de página"), hoja("Total de páginas")]), ("Cuerpo", "1 vez", [
            ("Agente", "m veces", [("Cabecera", "1 vez", [hoja("Nombre"), hoja("Legajo")]), ("Cuerpo", "1 vez", [caso]),
                                   ("Pie", "1 vez", [hoja("Casos del agente"), hoja("Con interés fiscal")])])])])]),
        ("Pie", "1 vez", [hoja("Total de casos"), hoja("Total con interés fiscal")])]))
    papel("Diseño impreso del remito", "limpio-papel.svg", [
        "TODO LIMPIO                                              REMITO N.º 9(8)",
        "X(40)                                                    Fecha: 99/99/9999",
        "-",
        "Señor/a:   X(40)                                         Pedido N.º 9(8)",
        "Dirección: X(50)",
        "-",
        "    Cantidad     Descripción",
        "    9(5)         X(50)",
        "    9(5)         X(50)",
        "-",
        "                                         Recibí conforme",
        "                                         Firma y aclaración: ................"])
    arbol("Warnier del remito", "limpio-warnier.svg", ("Remito", "", [
        ("Cabecera", "1 vez", [hoja("Número"), hoja("Fecha"), hoja("Apellido y nombre"), hoja("Dirección"), hoja("N.º de pedido")]),
        ("Cuerpo", "1 vez", [("Línea", "n veces", [hoja("Cantidad"), hoja("Descripción")])]),
        ("Pie", "1 vez", [hoja("Firma y aclaración")])]))
    papel("Diseño impreso de la estadística de cardiopatía", "latidos-papel.svg", [
        "LATIDOS SRL                                                Fecha: 99/99/9999",
        "                      ESTADÍSTICA DE CARDIOPATÍA",
        "-",
        "Cardiopatía: X(40)",
        "",
        "    Pacientes afectados:       9(6)",
        "    Porcentaje del total:      9(3),99 %",
        "    Promedio de edad:          9(3) años",
        "    Promedio de peso:          9(3),99 kg"])
    arbol("Warnier de la estadística de cardiopatía", "latidos-warnier.svg", ("Estadística de\ncardiopatía", "", [
        ("Cabecera", "1 vez", [hoja("Fecha"), hoja("Nombre de la cardiopatía")]),
        ("Cuerpo", "1 vez", [hoja("Pacientes afectados"), hoja("Porcentaje del total"), hoja("Promedio de edad"), hoja("Promedio de peso")])]))


if __name__ == "__main__":
    casos_de_uso()
    crc()
    informes()
