---
title: "«Agregar análisis», el ejemplo de las diapositivas"
corto: "Agregar análisis"
subtitle: "El modelo más nuevo de la cátedra: descripción, CRC, clases y secuencia"
---

> [!IMPORTANT] Por qué mirarlo primero
> - Es de las diapositivas de **2026**: lo más nuevo que mostró la cátedra sobre cómo quiere la realización de un caso de uso.
> - Es **corto**: tiene el tamaño de lo que te piden en el examen. [Evaluar docente](evaluar-docente.md) es el mismo recorrido, más largo.
> - Trae los **acuerdos**: qué pasa por la clase principal y qué puede ir directo.
> - Al final hay un ejercicio: **encontrar lo que no cierra** entre un diagrama y otro.

El original: [diapositivas «Realización de CU», en PDF](../../material/2026/diapositivas-realizacion-de-casos-de-uso.pdf).

## Enunciado

El Laboratorio de Análisis Clínicos «CliLab» ha comenzado el desarrollo de un sistema para la registración de los análisis realizados por sus pacientes y el profesional que los solicita.

Entre los datos personales deben registrarse nombre y apellido de la persona, DNI, dirección (la dirección estará formada por la calle, el número y el barrio), localidad, provincia. Es importante conocer el diagnóstico presuntivo por el cual se realiza el análisis actual, además se deberá resguardar el tipo de análisis, la fecha de realización y entrega del análisis. Considerar que los tipos de análisis pueden ser los siguientes: Hemograma completo, Uroanálisis completo, Colesterol, LDL, HDL, triglicérido, etc. Del médico solicitante se requiere registrar el nombre y apellido, la especialidad y número de matrícula.

«¿Qué efectivamente debemos hacer?» Tarjetas CRC, diagrama de clases y diagrama de secuencia del caso de uso **Agregar análisis**.

## La descripción del caso de uso

Las diapositivas parten de una descripción ya hecha. Escribí la tuya: actor, precondición, poscondición y camino estándar.

### Resolución de la cátedra

- **Actor**: Personal.
- **Precondición**: el personal de la clínica debe estar logueado.
- **Poscondición**: análisis agregado al sistema.

**Camino estándar**

1. El personal elige la opción «Agregar análisis».
2. El sistema solicita ingrese DNI del paciente.
3. El personal ingresa DNI.
4. El sistema muestra el paciente solicitado.
5. El sistema solicita la matrícula del profesional que solicita el análisis.
6. El personal ingresa la matrícula solicitada.
7. El sistema muestra el profesional.
8. El sistema muestra los tipos de análisis.
9. El personal selecciona el tipo de análisis.
10. El sistema registra análisis y muestra fecha probable de entrega.
11. El personal confirma.
12. Fin del CU.

#### Qué mirar

- El sistema **muestra a quién encontró** antes de seguir. Así el personal se da cuenta si escribió mal el DNI.
- Nombra la opción que se elige, pero no un botón ni un menú.
- **No tiene caminos alternativos**, y en el examen te piden al menos dos. Acá salen solos: **4.a** el paciente no está registrado y **7.a** el médico no está registrado.

## La interfaz y el controlador

Antes del diagrama de clases, las diapositivas avisan:

> «Cada realización de CU tiene una clase **controlador** e **interfaz**. En general los nombres utilizados tienen que ver con el CU que se está realizando.»

Para este caso son `UIAgregarAnalisis` y `CTRLAgregarAnalisis`.

## Las clases

Subrayá los sustantivos del enunciado y pasalos por las [cuatro preguntas](../practico/guia.md#2a-tarjetas-crc).

### Resolución de la cátedra

CliLab, Paciente, Médico, Especialidad, Análisis y TipoAnálisis.

#### Qué mirar

- En el enunciado también marcan *persona* y *diagnóstico*, y ninguna de las dos quedó. El diagnóstico es un **atributo** del análisis.
- **`Especialidad` y `TipoAnálisis` son clases**, no un `string`: sus valores salen de una lista. Es lo que más se corrige [en los exámenes](../examenes/que-descuentan.md#diagrama-de-clases).
- Falta una, que recién aparece en el diagrama: `Linea_analisis`. Un pedido puede incluir varios estudios, y cada uno tiene su resultado y sus valores normales. Es la misma forma que factura y renglón.

## Las tarjetas CRC

Hacé las de `CliLab` y `Análisis`: propósito, responsabilidades y colaboraciones.

### Resolución de la cátedra

| Clase | Propósito | Responsabilidades | Colaboraciones |
|:---|:---|:---|:---|
| **CliLab** | Representa la clase principal que gestiona el sistema | Conoce información sobre médicos y pacientes involucrados en la gestión de análisis. Conoce los tipos de análisis predeterminados. Conoce los médicos que indican análisis. Conoce los pacientes que solicitan estudios. Conoce las especialidades de los médicos. Conoce los análisis solicitados y realizados | Medico, Paciente, TipoAnalisis, Especialidad, Analisis, Línea_analisis, CTRLAgregarAnalisis |
| **Analisis** | Representa un análisis solicitado por un paciente indicado por un médico | Conoce la fecha y hora de solicitud del análisis. Conoce el paciente que solicitó el análisis. Conoce el médico que indicó el análisis. Conoce los tipos de análisis | Medico, Paciente, TipoAnalisis |
| **CTRLAgregarAnalisis** | Representa a la clase encargada de conocer las acciones necesarias para agregar un nuevo análisis | Crear la UI. Enviar mensajes al sistema sobre las acciones que fueron seleccionadas por el actor. Recibir los resultados de las operaciones realizadas por el sistema | UIAgregarAnalisis, Sistema |
| **UIAgregarAnalisis** | Representa a la clase interfaz que posibilita la interacción entre el actor y el sistema para agregar un nuevo análisis | Recibir mensajes del nuevo análisis solicitado por el paciente. Recibir y enviar mensajes de confirmación. Mostrar en el formato adecuado los datos necesarios para agregar un nuevo análisis | CTRLAgregarAnalisis |

#### Qué mirar

- El propósito «debe indicar cuál es el fin para el cual esa clase será utilizada **en el CU que se está realizando**». Por eso el de `Analisis` habla de quién lo solicita y quién lo indica.
- «Responsabilidad **no es lo mismo que un método**, pero los métodos se implementan para llevar a cabo una responsabilidad.»
- Todas son de **conocer**. En tu examen sumá al menos una de **hacer**, como «crear el análisis y agregarlo».

## El diagrama de clases

Dibujalo con atributos, operaciones, multiplicidades y nombre en las asociaciones.

### Resolución de la cátedra

![Diagrama de clases de «Agregar análisis»](../../assets/diagramas/ana-clases.svg)

#### Qué mirar

- **`CTRLAgregarAnalisis` 1 — 1 `CliLab` está dibujada.** En la guía 5 esa línea se omite. Acá está, y es lo más nuevo: [por qué conviene ponerla](../discrepancias.md#el-controlador-lleva-una-linea-a-la-clase-principal).
- **`CliLab` compone** a médicos, pacientes y análisis: el rombo negro va de su lado.
- **`Analisis` compone** a sus líneas, y cada línea es de un tipo.
- Las asociaciones tienen un **verbo**: trabaja con, realiza, atiende, solicita, tiene.
- No lleva flechas. La consigna del TPI 2026 sí pide **navegabilidad**: ponelas en el tuyo.

## La secuencia

Hacé la del camino estándar.

### Resolución de la cátedra

![Diagrama de secuencia de «Agregar análisis»](../../assets/diagramas/ana-sec.svg)

#### Qué copiar de acá

| Situación | Cómo lo resuelve |
|:---|:---|
| Arranca el caso de uso | El actor crea el controlador y el controlador crea la interfaz, con flecha punteada |
| Hay que pedir un dato | Siempre las mismas cuatro flechas: el control a la interfaz, la interfaz al actor, el actor contesta con línea punteada y la interfaz le avisa al control |
| Se busca por una clave | Un `ref` con nombre, que **toca** las líneas de vida que usa: `buscarPaciente`, `buscarMedico` |
| Se muestra una lista completa | La pasa directamente la clase principal: `mostrarTipoAnalisis(LTTA)` |
| Se da el alta | `AgregarAnalisis(p, m, tA)` va a la clase principal. Ella crea el objeto, lo carga con `set…` y lo **agrega** a la lista |

## Los acuerdos de la cátedra

La última diapositiva junta tres reglas para la secuencia. Son literales:

> - «Cuando debemos devolver una **lista completa** (como en el ejemplo de los tipos de análisis), **sin filtro**, es posible que directamente lo pase SISTEMA, ya que conoce todas las clases.»
> - «**Búsquedas indexadas**, por ejemplo por DNI, lo podemos hacer directamente con un método GET(lo que quiero buscar) con el valor como parámetro, sin necesidad de recorrer toda la lista.»
> - «CTRL puede **consultar directamente** a las clases sin pasar por la clase SISTEMA. Solo debe hacerlo **sí o sí cuando se realiza un ABM**.»

En la [guía del práctico](../practico/guia.md#cuatro-recetas) está cada una dibujada.

## Encontrá lo que no cierra

Compará la descripción, las CRC, las clases y la secuencia. **Hay por lo menos siete cosas que no coinciden.** El modelo está bien pensado: son las que se escapan cuando un diagrama cambia y el otro no, y las que te pueden marcar en el tuyo.

Pistas: los nombres de las operaciones, qué pasa con `tA`, los pasos 10 y 11, los atributos que nadie carga y las multiplicidades.

### Resolución

| | Qué pasa | Cómo quedaría |
|:---:|:---|:---|
| 1 | La interfaz manda `BuscarMedico(matricula)`, y en el controlador la operación se llama `BuscarMatricula(matricula)` | Un solo nombre en los dos diagramas |
| 2 | El tipo elegido, `tA`, llega hasta `AgregarAnalisis(p, m, tA)` y **ahí se pierde**. Nadie crea la `Linea_analisis` ni llama a `addLinea_analisis()` | `CliLab` crea la línea con ese tipo y la agrega al análisis |
| 3 | El paso 10 muestra la fecha probable de entrega y en el 11 el personal confirma. **No hay mensajes** para ninguno de los dos | `mostrarFechaEntrega(fecha)` a la interfaz, y la respuesta del personal |
| 4 | `diagnostico_presuntivo` y `fecha_entrega` son atributos que nadie carga, y la descripción nunca pide el diagnóstico | Un paso más en la descripción, y sus `set…` |
| 5 | `Especialidad` 1..* — 1..1 `Medico` dice que cada especialidad es de **un solo** médico | `*` del lado del médico |
| 6 | Todos los `1..*` obligan a que haya al menos uno: un paciente recién registrado **ya** tendría un análisis | `*` del lado de `Analisis` |
| 7 | La CRC de `CliLab` dice que conoce los tipos de análisis y la secuencia hace que los muestre, pero en el diagrama no hay una línea entre los dos | `CliLab` 1 ◆— * `Tipo_analisis` |

> [!TIP] Si sumás los dos alternativos
> Después de cada búsqueda va un `break`: si no lo encontró, se avisa y termina. Está dibujado, con este mismo caso, en [Si lo que buscás puede no estar](../practico/guia.md#si-lo-que-buscas-puede-no-estar).

## Seguí con

- [Evaluar docente](evaluar-docente.md): el otro ejemplo completo de la cátedra, con sesión, listas filtradas y un `ref` dibujado aparte.
- CliLab con más detalle, en resoluciones propias: [las clases](2-clases.md#ejercicio-1-laboratorio-de-analisis-clinicos-clilab) y [buscar y registrar](3-secuencias.md#ejercicio-1-buscar-y-registrar-en-clilab).
- [Glam Eventos](../practico/glam-eventos.md), un final completo.

*Fuentes: diapositivas «Realización de CU» (cátedra, 2026). Los dos diagramas están vueltos a dibujar sin cambiar su contenido. «Qué mirar», «Qué copiar de acá» y «Encontrá lo que no cierra» son propios.*
