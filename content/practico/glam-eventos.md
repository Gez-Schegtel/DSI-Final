---
title: "Final de noviembre de 2021: Glam Eventos"
corto: "Glam Eventos, 2021"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Cómo usar esta página
> 1. Leé el enunciado y resolvelo **vos**, en papel, sin mirar.
> 2. Compará punto por punto con esta solución.
> 3. Anotá qué te faltó y repetilo al día siguiente.
>
> El enunciado es literal. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial y hay otras válidas.

## Enunciado

Original: [enunciado](../../material/examenes/final-glam-eventos.pdf), [una entrega de estudiantes](../../material/examenes/final-glam-eventos.pdf#page=2), [la misma con las correcciones](../../material/examenes/final-glam-eventos.pdf#page=8) y [otra resolución](../../material/examenes/finales-resueltos-en-grupo.pdf#page=4).

La empresa Glam Eventos solicita implementar la solicitud de sus servicios vía web. Esta empresa se dedica a la organización de grandes eventos los cuales pueden clasificarse en:

- Corporativos: convenciones, inauguraciones, ferias, workshops, etc.
- Privados: fiestas para empresas, cumpleaños, casamientos, celebraciones, etc.

La solicitud de servicio se inicia cuando se solicita una cita con los organizadores, cuya fecha deberá seleccionarse de las disponibles. El formulario que debe llenarse requiere que se complete la siguiente información: datos de la persona de contacto, el tipo de evento, la cantidad de personas para el evento, la fecha, el tipo de servicio que quiere contratarse (full, de lunch, ornamentación, DJ, sesión de fotos etc). En el caso del lugar del evento la empresa cuenta con varios lugares en los cuales puede realizarse el evento (solo organiza los eventos en estos lugares). De acuerdo con la cantidad de personas ingresada y la fecha deberá mostrarse los lugares disponibles y seleccionarse al menos una alternativa.

Al realizarse la cita, el representante de la empresa deberá completar los detalles de los servicios que el cliente solicita y le informará sobre las credenciales de acceso al sitio para realizar el seguimiento del servicio que contrata, como así también el estado de pago de lo contratado.

Luego de esto, el contrato será confeccionado por la empresa y enviado por correo electrónico para la lectura y posterior aceptación o modificaciones por parte de los interesados.

La empresa busca destacarse brindando servicios, por ejemplo, por medios digitales, por lo cual los interesados en realizar eventos podrán elegir si quieren realizar el envío de las invitaciones vía correo electrónico, donde la confirmación de asistencia o no al evento podrá realizarse a través de un formulario, cuyo enlace está disponible en el correo. De esta manera, tanto los organizadores como los interesados en realizar eventos con la empresa podrán realizar el seguimiento de los avances.

**Consigna.** Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de uso pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso «Solicitar cita», incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso «Solicitar cita»:

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(28)**

**Ejercicio 2.** Diseñe la página de seguimiento de los servicios solicitados por el usuario. **(16)**

## La trampa del enunciado

> [!WARNING] Hay dos fechas
> Una es la **fecha de la cita** con los organizadores (se elige de las disponibles). La otra es la **fecha del evento** (se escribe en el formulario y define qué lugares están libres). Si las mezclás, el diagrama no cierra. Acá la primera es un **turno** y la segunda, un atributo del **evento**.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Glam Eventos](../../assets/diagramas/glam-cu.svg)

**Decisiones**

- **Organizador** reúne a «los organizadores», «el representante» y «la empresa»: es el mismo **rol**.
- **Servicio de correo** es un actor porque es un **sistema externo** con el que el nuestro interactúa.
- **Registrar pago**, **Registrar avance** y **Administrar agenda y lugares** no están en el enunciado. Salen de preguntar «¿quién actualiza lo que otros consultan?».
- *Solicitar cita* **no** exige autenticarse: las credenciales se entregan recién en la cita.
- No hace falta `«include»` ni `«extend»`. Si querés mostrar uno: *Enviar invitaciones* es opcional, pero es un objetivo propio del interesado, así que va como caso aparte.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Solicitar cita»**

**Actor:** Interesado.

**Precondición:** hay turnos, lugares, tipos de evento y servicios cargados en el sistema.

**Poscondición:** la cita queda registrada con los datos del evento y los lugares elegidos, y el turno deja de estar disponible.

**Camino estándar**

1. El interesado indica que quiere solicitar una cita.
2. El sistema muestra las fechas disponibles para reunirse con los organizadores.
3. El interesado elige una fecha.
4. El sistema solicita los datos de contacto, el tipo de evento, la cantidad de personas, la fecha del evento y los servicios deseados.
5. El interesado ingresa los datos.
6. El sistema muestra los lugares disponibles para esa cantidad de personas y esa fecha.
7. El interesado elige uno o más lugares.
8. El sistema muestra el resumen de la solicitud y pide confirmación.
9. El interesado confirma.
10. El sistema registra la cita e informa su número y su fecha.

**Caminos alternativos**

**2.a No hay fechas disponibles para la cita**

1. El sistema informa que no hay fechas y muestra cómo contactar a la empresa.
2. Finaliza el caso de uso.

**6.a No hay lugares para esa cantidad de personas y esa fecha**

1. El sistema lo informa y propone las fechas más cercanas con lugar.
2. El interesado cambia la fecha o la cantidad de personas.
3. Ir a 6.

**10.a La fecha de la cita fue tomada por otro interesado**

1. El sistema informa que esa fecha ya no está disponible y conserva los datos ingresados.
2. El sistema muestra las fechas que quedan disponibles.
3. El interesado elige otra.
4. Ir a 8.

> [!TIP] Por qué estos alternativos
> Los tres cambian **cómo sigue el negocio**. El 10.a muestra que pensaste en dos personas usando el sistema al mismo tiempo. «Falta el teléfono» también es válido, pero aporta menos.

## 2a. Tarjetas CRC

Sustantivos de la descripción y qué se hizo con cada uno:

| Sustantivo | Decisión |
|:---|:---|
| Interesado | Es actor **y** clase: hay que guardar sus datos |
| Cita, evento, lugar, servicio, tipo de evento | Clases |
| Fecha de la cita | Clase **Turno**: se ofrece, se elige y se ocupa |
| Fecha del evento, cantidad de personas, número | Atributos |
| Organizador, contrato, pago, invitación | Fuera de **este** caso de uso |

![Tarjetas CRC de Lugar, Evento y Cita](../../assets/diagramas/glam-crc.svg)

**Por qué estas tres:** son las que tienen algo para **hacer**. *Servicio* y *TipoEvento* solo conocen datos.

## 2b. Diagrama de clases

![Clases que realizan «Solicitar cita»](../../assets/diagramas/glam-clases.svg)

**Decisiones**

- **`GlamEventos`** es la clase principal: tiene una **composición** con lo que administra.
- **`Cita` ◆— `Evento`**: el evento nace con la cita y no existe sin ella.
- **`Evento` — `Lugar`** es `*` a `1..*`: el enunciado pide «al menos una alternativa».
- **`Turno` — `Cita`** es `1` a `0..1`: un turno puede estar libre.
- **`Lugar` responde si está libre** porque conoce sus fechas ocupadas. Es **Experto en información** ([GRASP](../teoria/3.3-solid-y-grasp.md)).
- Las fechas del lugar se ocupan al **firmar el contrato**, no al pedir la cita: acá son solo alternativas.
- Los `create()` figuran como operaciones, igual que en el ejemplo de la cátedra. Los `get` que no aparecen en la secuencia se omiten.

> [!NOTE] ¿Y corporativo o privado?
> Es la `categoria` de `TipoEvento`. **No** hace falta herencia: los dos tipos se comportan igual en este caso de uso. Heredar solo para clasificar es un error típico.

## 2c. Diagrama de secuencia

**Camino estándar completo**

![Secuencia del camino estándar de «Solicitar cita»](../../assets/diagramas/glam-secuencia.svg)

**`ref` Buscar turnos disponibles** (paso 2)

![Buscar turnos disponibles](../../assets/diagramas/glam-ref-turnos.svg)

**`ref` Buscar lugares disponibles** (paso 6)

![Buscar lugares disponibles](../../assets/diagramas/glam-ref-lugares.svg)

**`ref` Registrar cita** (paso 10)

![Registrar cita](../../assets/diagramas/glam-ref-registrar.svg)

**De los pasos a los mensajes**

| Paso | Mensajes | Acuerdo que se aplica |
|:---:|:---|:---|
| 1 | `create()` del controlador y de la interfaz | — |
| 2 | `getTurnosDisponibles()`, `mostrarTurnos(LTD)` | Lista **filtrada**: `loop` |
| 3 | `elegirTurno(t)` | — |
| 4 | `getTiposEvento()`, `getServicios()`, `pedirDatos(LTE, LS)` | Listas **completas**: las da el sistema |
| 5 | `ingresarDatos(contacto, datos)` | — |
| 6 | `getLugaresDisponibles(fecha, cantidad)`, `mostrarLugares(LLD)` | Lista **filtrada**: `loop` |
| 7 | `elegirLugares(LE)` | — |
| 8 | `mostrarResumen(resumen)` | — |
| 9 | `confirmar()` | — |
| 10 | `agregarCita(…)`, `mostrarConfirmacion(c)` | **Alta**: pasa por el sistema |

> [!NOTE] Las siglas
> `LTD`: lista de turnos disponibles. `LTE`: lista de tipos de evento. `LS`: lista de servicios. `LLD`: lista de lugares disponibles. `LE`: lugares elegidos. `LI`: lista de interesados. `LC`: lista de citas. Ponelas al pie de tu diagrama.

**Si te preguntan por qué `GlamEventos` crea la cita:** contiene la lista de citas y tiene los datos para inicializarla. Es el patrón **Creador**. Que la cita reserve su turno es **Experto**: es ella quien lo conoce.

## Ejercicio 2. Página de seguimiento

No es un formulario: es una página de **consulta**. La persona entra a contestar tres preguntas: *¿cómo va mi evento?*, *¿tengo que hacer algo?*, *¿cuánto debo?*

![Página de seguimiento con las decisiones numeradas](../../assets/diagramas/glam-pantalla.svg)

| N.º | Decisión | Por qué |
|:---:|:---|:---|
| 1 | Logo arriba a la izquierda, menú igual en todas las páginas y sección actual marcada | Navegación coherente (rec. 6) y convenciones (rec. 3) |
| 2 | El título es el evento del usuario, con sus palabras | Habla su lenguaje; se entiende de un vistazo (rec. 1) |
| 3 | Etapas con lo hecho, lo actual y lo que falta | Retroalimentación informativa (Shneiderman, regla 3): se ve en qué anda el pedido |
| 4 | Una sola tarea destacada, con fecha límite y **un** botón principal | Jerarquía visual (rec. 3); el botón dice qué hace (rec. 1) |
| 5 | Tabla con servicio, estado y qué sigue | Se hojea en columnas (rec. 2). El estado lleva **forma y texto**, no solo color (rec. 12) |
| 6 | Pagos e invitaciones resumidos, con enlace al detalle | Zonas definidas (rec. 3) y poco texto (rec. 5). El saldo a la vista da confianza (rec. 11) |
| 7 | Persona de contacto, horario y última actualización | Soporte accesible y sinceridad (rec. 11) |

*«rec.» es el número de recomendación de la guía de usabilidad de la cátedra. Está resumida en la [guía del práctico](guia.md).*

**En el celular** todo pasa a una columna, en este orden: tarea pendiente, etapas, servicios, pagos, invitaciones.

**Diagrama de navegación** (no lo piden, pero suma)

![Navegación entre las pantallas del interesado](../../assets/diagramas/glam-navegacion.svg)

## Qué le corrigió la cátedra a un examen real

Son las observaciones de una entrega de noviembre de 2021 sobre este mismo final:

| Observación | Qué hacer |
|:---|:---|
| «¿Qué formularios? Mejorar la redacción y ser más claro definiendo el CU» | El nombre del caso de uso dice **qué** se logra: *Solicitar cita*, no *Completar formulario* |
| «Hay dos CU con el mismo nombre» | Dejar uno solo y que **los dos actores** apunten a él |
| «Si tienen los mismos miembros, ¿por qué hace herencia?» | Corporativo y privado no agregan nada propio: va una clase `TipoEvento` |
| «Hay dos tipos de reserva: una es para la cita, que aquí no fue tenida en cuenta, y otra para el evento en sí mismo» | Son las **dos fechas** de la trampa. Para las dos recomiendan espacios de tiempo que digan si están usados o no |
| «¿Qué muestra de los salones?» | Aclarar qué datos ve la persona, por ejemplo con una nota |
| «Cuando se envía un mensaje a las colecciones por convención son tres: get, add y rem» | No inventar `buscar()` ni `agregarCita()` sobre una lista |
| «Debe enviar mensaje para obtenerlo» | Ningún objeto aparece solo: alguien lo tiene que haber devuelto |

Más observaciones, de todos los años, en [qué descuenta la cátedra](../examenes/que-descuentan.md).

## Autocorrección

- [ ] Distinguí la fecha de la cita de la fecha del evento.
- [ ] Mis alternativos cambian el curso del negocio y dicen adónde vuelven.
- [ ] No nombré atributos ni controles de pantalla en la descripción.
- [ ] Tengo interfaz, controlador y clase principal, con cardinalidades.
- [ ] Cada mensaje de la secuencia es una operación del diagrama de clases.
- [ ] Las listas filtradas se recorren con `loop` y la nueva cita se agrega a la lista.
- [ ] Mi página tiene al menos cinco decisiones justificadas.

*Fuentes: final del 9 de noviembre de 2021 («Modelo de Final 1») y una entrega corregida por la cátedra, del material que comparten los estudiantes; convenciones de la guía «Realización de casos de uso» y las diapositivas de la cátedra (2026); guía de usabilidad de la cátedra (guía 1, 2026).*
