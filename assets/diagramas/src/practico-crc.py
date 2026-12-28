"""Tarjetas CRC de los casos resueltos del práctico y de la guía 5."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo  # noqa: E402
from crc import tarjeta, SAL  # noqa: E402


def pila(titulo, archivo, tarjetas, w=560, izq=390):
    d = Dibujo(titulo)
    y = 0
    for clase, proposito, filas in tarjetas:
        y += tarjeta(d, 0, y, clase, filas, proposito=proposito, w=w, izq=izq) + 18
    d.guardar(SAL / archivo)


def glam():
    pila("Glam Eventos: tarjetas CRC de Lugar, Evento y Cita", "glam-crc.svg", [
        ("Lugar", "decir si sirve para la cantidad de personas y la fecha que pide el interesado.", [
            ("Conocer su nombre, su dirección y su capacidad", None),
            ("Conocer las fechas en que está ocupado", None),
            ("Determinar si entra una cantidad de personas", None),
            ("Determinar si está libre en una fecha", None),
        ]),
        ("Evento", "reunir lo que el interesado quiere organizar.", [
            ("Conocer su fecha y la cantidad de personas", None),
            ("Conocer su tipo", "TipoEvento"),
            ("Agregar un servicio pedido", "Servicio"),
            ("Agregar un lugar como alternativa", "Lugar"),
        ]),
        ("Cita", "dejar registrado el pedido y cuándo se reúne el interesado con los organizadores.", [
            ("Conocer su número, la fecha de solicitud y su estado", None),
            ("Conocer quién la pidió", "Interesado"),
            ("Conocer el evento que se quiere organizar", "Evento"),
            ("Ocupar el turno elegido", "Turno"),
        ]),
    ])


def grow():
    pila("GrowStronger: tarjetas CRC de Solicitud, Tratamiento y FichaMedica", "grow-crc.svg", [
        ("Solicitud", "reunir todo lo que el profesional necesita para evaluar al cliente.", [
            ("Conocer su número, su fecha y su estado", None),
            ("Conocer quién la hizo", "Cliente"),
            ("Conocer el tratamiento pedido", "Tratamiento"),
            ("Conocer los datos médicos y la forma de pago", "FichaMedica, FormaPago"),
            ("Quedar pendiente de evaluación al registrarse", None),
        ]),
        ("Tratamiento", "que el cliente compare las opciones y elija una.", [
            ("Conocer su nombre, sus insumos y su forma de uso", None),
            ("Informar el precio según sea mensual o trimestral", None),
        ]),
        ("FichaMedica", "guardar lo que el cliente informa sobre su salud.", [
            ("Conocer los antecedentes médicos", None),
            ("Conocer los detalles de la caída del cabello", None),
            ("Determinar si está completa", None),
        ]),
    ])


def biblio():
    pila("BiblioUTN: tarjetas CRC de Estudiante, Prestamo y Ejemplar", "biblio-crc.svg", [
        ("Estudiante", "saber si puede llevarse ejemplares.", [
            ("Conocer su legajo, su nombre y su correo", None),
            ("Conocer sus préstamos y sus sanciones", "Prestamo, Sancion"),
            ("Determinar si está habilitado: sin vencidos ni sanción vigente", "Prestamo, Sancion"),
            ("Determinar si puede llevar una cantidad: hasta 3 en total", "Prestamo"),
        ]),
        ("Prestamo", "registrar qué se llevó el estudiante y hasta cuándo.", [
            ("Conocer su número, su fecha y quién lo pidió", "Estudiante"),
            ("Agregar un ejemplar con su fecha límite", "LineaPrestamo, TipoPrestamo"),
            ("Determinar si tiene ejemplares vencidos sin devolver", "LineaPrestamo"),
        ]),
        ("Ejemplar", "saber si se puede prestar y dejarlo como prestado.", [
            ("Conocer su código de inventario y su estado", None),
            ("Conocer de qué libro es", "Libro"),
            ("Determinar si está disponible", None),
            ("Pasar a prestado", None),
        ]),
    ])


def biblio_devolucion():
    pila("BiblioUTN: tarjetas CRC de Prestamo, LineaPrestamo y Estudiante para registrar una devolución", "biblio-dev-crc.svg", [
        ("Prestamo", "decir de quién es lo que se devuelve y qué falta.", [
            ("Conocer quién lo pidió", "Estudiante"),
            ("Informar qué ejemplares faltan devolver", "LineaPrestamo"),
        ]),
        ("LineaPrestamo", "dejar registrado cuándo volvió cada ejemplar y con cuánto atraso.", [
            ("Conocer su fecha límite y su fecha de devolución", None),
            ("Registrar la devolución y liberar el ejemplar", "Ejemplar"),
            ("Calcular los días de atraso", None),
        ]),
        ("Estudiante", "recibir una sanción si devuelve tarde.", [
            ("Conocer su legajo, su nombre y su correo", None),
            ("Conocer su historial de sanciones", "Sancion"),
            ("Agregar una sanción, con su motivo y sus días", "Sancion"),
        ]),
    ])


def biblio_renovacion():
    pila("BiblioUTN: tarjetas CRC de Prestamo, LineaPrestamo y Renovacion para renovar un préstamo", "biblio-ren-crc.svg", [
        ("Prestamo", "calcular la fecha nueva de cada ejemplar que se renueva.", [
            ("Conocer su tipo, que dice cuántos días dura", "TipoPrestamo"),
            ("Renovar una de sus líneas", "LineaPrestamo"),
        ]),
        ("LineaPrestamo", "decidir si su ejemplar se puede renovar y guardar la fecha nueva.", [
            ("Conocer su fecha límite", None),
            ("Determinar si se puede renovar: no venció y tiene menos de dos renovaciones", "Renovacion"),
            ("Registrar una renovación y cambiar la fecha límite", "Renovacion"),
        ]),
        ("Renovacion", "dejar constancia de cada extensión.", [
            ("Conocer la fecha anterior y la nueva", None),
            ("Conocer quién la hizo", "Bibliotecario"),
        ]),
    ])


def leonas():
    pila("Leonas del Sur: tarjetas CRC de Jugadora, HistoriaJugadora y Categoria", "leonas-crc.svg", [
        ("Jugadora", "quedar registrada en el club, con su tutor y su categoría.", [
            ("Conocer sus datos personales y de contacto", None),
            ("Conocer a su tutor", "Tutor"),
            ("Empezar a participar en una categoría", "HistoriaJugadora, Categoria"),
        ]),
        ("HistoriaJugadora", "recordar en qué categoría jugó, desde cuándo y con qué datos.", [
            ("Conocer desde y hasta cuándo vale", None),
            ("Conocer la camiseta, la posición y si es refuerzo", None),
            ("Conocer a qué jugadora y a qué categoría une", "Jugadora, Categoria"),
            ("Determinar si está vigente", None),
        ]),
        ("Categoria", "que el tutor elija dónde va a jugar.", [
            ("Conocer su nombre", None),
            ("Conocer el paso de cada jugadora por la categoría", "HistoriaJugadora"),
        ]),
    ])


def guia5():
    pila("Consultar resultados: tarjetas CRC de Docente, Cursada y Resultado", "g5-resultados-crc.svg", [
        ("Docente", "saber de qué cursadas puede ver los resultados.", [
            ("Conocer su legajo y su nombre", None),
            ("Conocer las cursadas que dicta", "Cursada"),
            ("Armar la lista de las que ya fueron evaluadas", "Cursada"),
        ]),
        ("Cursada", "juntar lo que contestaron los alumnos de una edición de la materia.", [
            ("Conocer su año, su cuatrimestre y su materia", "Materia"),
            ("Determinar si ya recibió evaluaciones", "EvaluacionRealizada"),
            ("Armar sus resultados", "EvaluacionRealizada, Resultado"),
        ]),
        ("Resultado", "resumir las respuestas sin decir quién contestó cada una.", [
            ("Conocer cuántas evaluaciones se contaron", None),
            ("Contar cada vez que se eligió una respuesta", "Respuesta"),
            ("Informar cuántas veces se eligió una respuesta", "Respuesta"),
        ]),
    ])
    pila("Sacar turno: tarjetas CRC de Turno, Tarea y PasarelaRNA", "g5-turno-crc.svg", [
        ("Turno", "reunir el automóvil, el taller y el trabajo, y decir cuánto lleva y cuánto cuesta.", [
            ("Conocer su número, su fecha y su hora", None),
            ("Conocer para qué automóvil es y en qué taller", "Automovil, Taller"),
            ("Calcular el total de horas", "Tarea"),
            ("Calcular el presupuesto aproximado", "Tarea"),
        ]),
        ("Tarea", "estimar un trabajo de la lista predefinida.", [
            ("Conocer su descripción y sus horas hombre", None),
            ("Conocer los repuestos que usa", "Repuesto"),
            ("Calcular su costo: mano de obra más repuestos", "Repuesto"),
        ]),
        ("PasarelaRNA", "que el resto del sistema no sepa cómo se consulta el Registro.", [
            ("Pedirle al Registro los datos de una patente", None),
            ("Crear el automóvil con la respuesta", "Automovil"),
        ]),
    ])
    pila("Armar hoja de ruta: tarjetas CRC de HojaDeRuta, Tarea y Seccion", "g5-hoja-crc.svg", [
        ("HojaDeRuta", "reunir el trabajo que hay que hacer para un pedido.", [
            ("Conocer su número, su fecha y su pedido", "Pedido"),
            ("Cargar las tareas estándar de cada mueble", "Pedido, ItemPedido, TipoMueble, Tarea"),
            ("Agregar y quitar tareas", "Tarea"),
            ("Calcular el tiempo total estimado", "Tarea"),
        ]),
        ("Tarea", "decir qué hay que hacer, dónde y quién lo hace.", [
            ("Conocer su descripción, su duración y si está completada", None),
            ("Conocer la sección donde se hace", "Seccion"),
            ("Quedar asignada a uno o más operarios", "Operario"),
        ]),
        ("Seccion", "saber quién puede hacer una tarea.", [
            ("Conocer su nombre y sus operarios", "Operario"),
            ("Armar la lista de los disponibles en una fecha", "Operario"),
        ]),
    ])
    pila("Confeccionar evaluación semestral: tarjetas CRC de Evaluacion, Item y Empresa", "g5-confeccionar-crc.svg", [
        ("Evaluacion", "reunir los ítems con que se mide a todo el personal en un semestre.", [
            ("Conocer su semestre, su año y si está publicada", None),
            ("Conocer sus ítems y agregar uno", "Item"),
            ("Quedar publicada: desde ahí no cambia", None),
        ]),
        ("Item", "describir algo que se evalúa, para poder repetirlo en otro semestre.", [
            ("Conocer su nombre y su descripción", None),
        ]),
        ("Empresa", "administrar las evaluaciones de todos los semestres.", [
            ("Conocer la última evaluación", "Evaluacion"),
            ("Publicar una evaluación y guardarla", "Evaluacion"),
            ("Conocer a todo el personal, para avisarle", "Empleado"),
        ]),
    ])
    pila("Evaluar empleado: tarjetas CRC de EvaluacionRealizada, Area y Empleado", "g5-evaluar-crc.svg", [
        ("EvaluacionRealizada", "guardar cómo le fue a un empleado en un semestre.", [
            ("Conocer su fecha, su estado y sus observaciones", None),
            ("Conocer a quién se evaluó y quién lo hizo", "Empleado"),
            ("Agregar el valor de un ítem", "Nota"),
            ("Determinar si tiene un valor para cada ítem", "Evaluacion, Nota"),
        ]),
        ("Area", "saber a quién le falta la evaluación del semestre.", [
            ("Conocer su nombre y quiénes trabajan ahí", "Empleado"),
            ("Armar la lista de empleados pendientes", "Empleado"),
        ]),
        ("Empleado", "ser evaluado y, si dirige un área, evaluar.", [
            ("Conocer su legajo, su nombre y su correo", None),
            ("Conocer las evaluaciones que recibió", "EvaluacionRealizada"),
            ("Determinar si ya fue evaluado en un semestre", "EvaluacionRealizada"),
            ("Conocer el área que dirige, si dirige una", "Area"),
        ]),
    ])


if __name__ == "__main__":
    glam()
    grow()
    biblio()
    biblio_devolucion()
    biblio_renovacion()
    leonas()
    guia5()
