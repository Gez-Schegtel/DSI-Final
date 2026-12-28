---
title: "«Evaluar docente», el ejemplo de la cátedra"
corto: "Evaluar docente"
subtitle: "Un caso de uso llevado de punta a punta, paso por paso"
---

> [!IMPORTANT] Por qué empezar por acá
> - Es el caso que la cátedra publica **resuelto entero**: descripción, tarjetas CRC, clases y secuencia. Así se ve la entrega que esperan.
> - Sigue los **nueve pasos** de la guía 5. Hacé cada uno en papel y recién después abrí el de la cátedra.
> - Al final hay un ejercicio más: **encontrar lo que no cierra** entre un diagrama y otro. Es lo mismo que conviene hacer con tu examen antes de entregarlo.

El original está al principio de la [guía 5, en PDF](../../material/2026/guia-5-realizacion-de-casos-de-uso.pdf).

## Enunciado

La Facultad solicita un sistema de información que permita realizar la evaluación de los docentes en las diferentes cátedras que tienen a cargo. Cada uno de los alumnos cuenta con un usuario y contraseña para ingresar al sistema, luego debe seleccionar la materia de la cual debe llenar la evaluación del docente, teniendo en cuenta que le aparecerán las encuestas de las materias que está cursando. Una vez que se respondieron las preguntas de una encuesta correspondiente a una materia, la misma ya no es accesible para el alumno.

Un docente puede acceder a consultar las evaluaciones, en las materias en las cuales está a cargo. Así mismo, hay un encargado, Director de Departamento, que debe habilitar las evaluaciones docentes correspondientes al cuatrimestre, además de poder obtener informes de las evaluaciones realizadas por curso y materia.

**Consigna.** Modele la realización del caso de uso «Evaluar docente».

## Antes de empezar: el diagrama de casos de uso

La guía 5 parte del diagrama que se hizo en la guía 4. Poné el **límite** del sistema, listá los **actores** y anotá qué **objetivo** tiene cada uno.

### Resolución de la cátedra

**El límite:** solo lo que hace falta para evaluar docentes. El resto del sistema académico queda afuera.

| Actor | Quién es | Qué quiere |
|:---|:---|:---|
| **Alumno** | Cursa al menos una materia y completa una o más evaluaciones de sus docentes | Evaluar docente |
| **Docente** | Enseña en una cursada y lo evalúan al final del dictado | Consultar resultados |
| **Director de Departamento** | Dirige una carrera y asegura que la evaluación funcione | Habilitar evaluación. Obtener informes por curso y materia |

![Diagrama de casos de uso de la evaluación docente](../../assets/diagramas/edoc-cu.svg)

La guía lo llama «una primera versión» y termina con tres preguntas: ¿los actores se autentican?, ¿de dónde sale su información?, ¿quién la actualiza? Están contestadas en la [guía 4](4-casos-de-uso.md).

## Paso 1. Describir el flujo de eventos

Escribí actor, precondición, poscondición, camino estándar y dos alternativos. «Deberá tenerse especial cuidado de no mencionar en la descripción del caso de uso atributos, operaciones y asociaciones de los objetos.»

### Resolución de la cátedra

- **Actor**: Alumno.
- **Precondición**: el alumno debe estar autenticado y al menos una evaluación habilitada.
- **Poscondición**: evaluación guardada y marcada como realizada.

**Camino estándar**

1. El sistema muestra las opciones disponibles para el alumno.
2. El alumno selecciona la opción «Realizar evaluaciones».
3. El sistema muestra la lista de evaluaciones activas que tiene pendientes. De cada evaluación muestra el nombre de la materia y el nombre del docente.
4. El alumno selecciona la evaluación que desea realizar.
5. El sistema muestra todas las preguntas y las respuestas posibles que están definidas para esa evaluación.
6. El alumno selecciona una a una las respuestas para las preguntas.
7. El alumno confirma guardado.
8. El sistema verifica que se haya dado una respuesta para las preguntas que son obligatorias, guarda la información y muestra un mensaje de confirmación.

**Caminos alternativos**

**2.a No hay evaluaciones pendientes**

1. El sistema informa que no se encuentran evaluaciones pendientes para el alumno.
2. Finaliza el caso de uso.

**7.a Preguntas obligatorias sin responder**

1. El sistema informa que hay preguntas obligatorias que no fueron respondidas.
2. Ir a 5.

#### Qué mirar

- Se alternan «El alumno…» y «El sistema…». Cada renglón dice **quién** hace **qué**.
- La precondición no se verifica adentro: se da por cierta.
- El último paso cumple la **poscondición**.
- Dice **qué** se muestra («el nombre de la materia y el nombre del docente») y no **cómo**: no hay listas desplegables ni botones.

## Pasos 2 y 3. Crear la realización y extender la descripción

No hay nada que dibujar en el examen. En el **paso 2** se le asigna al caso de uso su realización, con el mismo nombre: `Evaluar docente` ← *realiza* — `Realización Evaluar docente`. Es la **trazabilidad** del [Proceso Unificado](../teoria/5.1-proceso-unificado.md): del requisito al diseño.

En el **paso 3**, si a la descripción le falta detalle para poder diseñar, se lo agregás. La cátedra lo hizo acá: en la guía 4 la descripción tenía siete pasos, y en la guía 5 sumó el primero, «El sistema muestra las opciones». Acordate de eso para el final de la página.

## Paso 4. Encontrar las clases

Subrayá los **sustantivos** de la descripción. Después pasá cada uno por las cuatro preguntas de la guía: ¿está dentro de los límites del sistema?, ¿tiene comportamiento?, ¿tiene estructura?, ¿se relaciona con otras clases?

### Resolución de la cátedra

Alumno, Docente, Materia, Evaluación, Pregunta, Director, Respuesta, Cursada y Persona.

#### Qué mirar

- **`Cursada` no está en el enunciado.** Aparece porque hace falta algo que junte a un docente, una materia y sus alumnos en un año.
- **`Persona` tampoco.** Es la generalización de Alumno, Docente y Director.
- «Nombre de la materia» y «nombre del docente» no son clases: son **atributos**.
- Todavía falta una: `EvaluaciónRealizada`. Aparece al repartir responsabilidades, en el paso que sigue.

## Paso 5. Describir las responsabilidades

Hacé las tarjetas CRC de `Evaluación`, `Alumno` y `Cursada`: propósito, responsabilidades y colaboraciones. En el examen te piden **tres** y no cuentan la interfaz ni el controlador.

### Resolución de la cátedra

La cátedra hizo las trece.

| Clase | Propósito | Responsabilidades | Colaboraciones |
|:---|:---|:---|:---|
| **Sistema** | Representa a la clase principal que gestiona el sistema | Conoce a los docentes y alumnos involucrados en la gestión de evaluaciones. Conoce las evaluaciones predeterminadas y las realizadas. Conoce los directores de las carreras | Evaluación, EvaluaciónRealizada, Alumno, Docente, Director |
| **Evaluación** | Representa a la evaluación genérica que se realiza periódicamente a los docentes de la facultad | Almacenar información acerca de las evaluaciones genéricas. Conocer los docentes que están involucrados. Gestionar las preguntas que forman parte de la evaluación | Alumno, Docente, Pregunta |
| **Pregunta** | Representa una pregunta que compone una evaluación | Almacenar preguntas. Conocer la evaluación a la que pertenece. Conocer las respuestas posibles | Evaluación, Respuesta |
| **Respuesta** | Representa una respuesta posible y efectiva correspondiente a una pregunta | Almacenar la respuesta que forma parte de una evaluación y la dada por los alumnos | Evaluación, Respuesta, EvaluaciónRealizada |
| **Persona** | Representa la persona que asiste a la facultad en sus diferentes roles | Gestionar los diferentes roles de personas dentro del sistema | Sistema |
| **Docente** | Representa a una persona que imparte clases en la facultad y puede ser evaluado | Almacenar información de los docentes involucrados. Conocer las evaluaciones y las cursadas en las que estuvo involucrado | Persona, Evaluación, Cursada |
| **Alumno** | Representa a la persona que asiste a clases en la facultad y puede evaluar | Almacenar información de los alumnos. Conocer las evaluaciones que respondió. Conocer las cursadas a las que se inscribió | Persona, EvaluaciónRealizada, Cursada |
| **Cursada** | Representa una edición de una materia en particular a la que el alumno está inscripto | Almacenar información de una cursada. Conocer sus alumnos, los docentes que estuvieron a cargo, la materia que se desarrolla y las evaluaciones realizadas | Alumno, Docente, Materia, EvaluaciónRealizada |
| **Materia** | Representa la materia que un alumno puede cursar | Almacenar información de las materias. Conocer las cursadas en las cuales fue dada | Cursada |
| **EvaluaciónRealizada** | Representa la clase que contiene una evaluación efectivamente completa | Conoce la fecha y hora de realización, la cursada a la que corresponde, el alumno que la completó y las respuestas que dio | Cursada, Sistema, Alumno, Respuesta |
| **UIEvDoc** | Representa a la clase interfaz que posibilita la interacción entre el actor y el sistema para realizar la evaluación de un docente | Recibir mensajes de la evaluación que el alumno seleccionó. Recibir y enviar mensajes de confirmación. Mostrar en el formato adecuado las evaluaciones que deben ser completadas | CTRLEvDoc |
| **CTRLEvDoc** | Representa a la clase encargada de conocer las acciones necesarias para llevar a cabo las evaluaciones docentes | Crear la UI. Enviar mensajes al sistema sobre las acciones que seleccionó el actor. Recibir los resultados de las operaciones del sistema | UIEvDoc, Sistema |
| **CTRLSesion** | Representa a la clase encargada de realizar las acciones necesarias para identificar la sesión actual | Permite conocer el usuario autenticado en cada momento | CTRLEvDoc |

#### Qué mirar

- El **propósito** habla del caso de uso: el docente es quien «puede **ser evaluado**» y el alumno, quien «puede **evaluar**». Copiar la definición del diccionario no suma.
- Las responsabilidades están en palabras. No hay ninguna con paréntesis.
- Casi todas son de **conocer**. Para tu examen elegí tres clases que también **hagan** algo: las que tienen que calcular, verificar o armar una lista.

> [!TIP] La idea que más se repite en los finales
> `Evaluación` es la **plantilla** y `EvaluaciónRealizada` es **cada vez que alguien la completa**. Es el mismo par que libro y ejemplar, producto y línea de venta, plantilla de tareas y hoja de ruta. Si una cosa se define una vez y ocurre muchas, son dos clases.

## Pasos 6 y 8. Relaciones, atributos y asociaciones

En el **paso 6** dibujás las clases y cómo se relacionan. En el **8**, después de hacer la secuencia, completás atributos, operaciones, cardinalidad y nombres. Acá están juntos.

### Resolución de la cátedra

![Diagrama de clases de «Evaluar docente»](../../assets/diagramas/edoc-clases.svg)

#### Qué mirar

- **Arriba, lo fijo:** `UIEvDoc` 1 — 1 `CTRLEvDoc` 1 — 1 `CTRLSesion`.
- **`Sistema` compone** a las clases que administra, con la flecha hacia ellas: `Sistema` las conoce y ellas a él, no.
- **`Cursada` está en el medio** de alumno, docente y materia. Por eso el docente se alcanza desde la cursada y no desde la materia.
- **`EvaluaciónRealizada`** sabe quién la hizo, de qué cursada es, qué contestó y **a partir de** qué evaluación.
- Las operaciones son las que usa la secuencia: `GetCursadasSinEvaluacion(año)`, `VerificarCompletitud()`, `NuevaRta(…)`.

## Paso 7. Distribuir el comportamiento

Hacé la secuencia del camino estándar. Te conviene partirla en tres: mostrar las evaluaciones pendientes, mostrar una con sus preguntas, y guardar.

### Resolución de la cátedra

**Primera parte: de las opciones a la cursada elegida** (pasos 1 a 4)

![Secuencia de «Evaluar docente», hasta que el alumno elige la cursada](../../assets/diagramas/edoc-sec-1.svg)

**Segunda parte: se crea la evaluación, se completa y se guarda** (pasos 5 a 8)

![Secuencia de «Evaluar docente», desde que se crea la evaluación realizada hasta la confirmación](../../assets/diagramas/edoc-sec-2.svg)

**Lo que está adentro del `ref`** (pasos 5 y 6)

![Fragmento «Mostrar evaluación y recolectar respuestas»](../../assets/diagramas/edoc-ref.svg)

#### Qué copiar de acá

| Situación | Cómo lo resuelve |
|:---|:---|
| Hay que saber **quién** está usando el sistema | Se lo pide a `CTRLSesion`: `GetAlumnoAutenticado()`. Nunca le pregunta al actor su nombre |
| Hay que mostrar **solo algunas** cursadas | `Alumno` crea una lista vacía (`LCEvPend`), recorre las suyas con `loop`, pregunta en cada una y agrega con `opt` + `Add` |
| Hay que saber si una cursada ya fue evaluada | `Alumno` se manda un **mensaje a sí mismo**: `EstaEvalRealizada(…)` |
| La pantalla necesita datos **para mostrar** | La interfaz se los pide a las entidades: `GetDescMateriaDocente()`, `GetPreguntas()`. Nunca les pide que **cambien** algo |
| El dibujo se hace muy largo | La parte larga va a un `ref` con nombre y se dibuja aparte |
| Se crea un objeto nuevo | Se carga con sus `Set…` y se **engancha en tres lugares**: en la cursada, en el alumno y en el sistema |
| Se terminó | `ConfirmarGuardado()`, y el controlador destruye la interfaz y se destruye |

> [!NOTE] ¿Por qué en tres lugares?
> Porque hay tres preguntas para contestar después: qué evaluaciones tiene esta **cursada** (lo consulta el docente), cuáles hizo este **alumno** (para no ofrecérsela de nuevo) y cuáles hay **en total** (el informe del director). Cada asociación navegable es una lista que alguien tiene que actualizar.

## Paso 9. Determinar los mecanismos

La guía los enumera y aclara que en general «se difieren hasta el diseño detallado»: persistencia, comunicación, manejo de errores, manejo de eventos, distribución, seguridad e interfaz con sistemas legados. En el práctico no se piden. En el oral alcanza con saber que **existen**, qué son y que van **después**.

## Encontrá lo que no cierra

Un modelo también se revisa. Compará los cuatro artefactos de más arriba: la descripción, las CRC, las clases y la secuencia. **Hay por lo menos ocho cosas que no coinciden entre sí.** Ninguna hace que el modelo esté mal pensado: son las que se escapan cuando un diagrama cambia y el otro no.

Pistas: mirá los números de los alternativos, qué mensaje corresponde a cada paso, de dónde sale cada parámetro, los tipos y las multiplicidades.

### Resolución

| | Qué pasa | Cómo quedaría |
|:---:|:---|:---|
| 1 | Al sumar el paso 1, los alternativos no se renumeraron. La lista de pendientes ahora se muestra en el **3** y la verificación se hace en el **8** | **3.a** y **8.a** |
| 2 | El paso 7, «El alumno confirma guardado», **no tiene mensaje** en la secuencia | Un `confirmar` del alumno a la interfaz, antes de `VerificarCompletitud()` |
| 3 | `SetDocente(docente)`: el controlador nunca **obtuvo** a ese docente | Pedírselo a la cursada elegida: `curSel.GetDocente()` |
| 4 | `MostrarEvaluacionesPendientes` recibe y devuelve `Evaluación` en el diagrama de clases; en la secuencia recibe y devuelve **cursadas** | Los tipos, `Cursada` |
| 5 | Dos multiplicidades: un docente tiene **muchas** evaluaciones realizadas, y una misma respuesta posible la eligen **muchos** alumnos | `*` del lado de `EvaluaciónRealizada` en las dos |
| 6 | Hay operaciones que nadie llama: `BuscarPyREval`, `mostrarEvaluaciones` y `create` de `Respuesta`. Y nadie carga la asociación «a partir de» | Sacar las primeras y agregar `SetEvaluacion(evalGenerica)` |
| 7 | `GetPreguntas(): Pregunta` y `GetRespuestasPosibles(): Respuesta` devuelven **varias** | `List<Pregunta>`, o `Pregunta [*]` |
| 8 | La CRC de `Evaluación` colabora con `Alumno` y `Docente`, y no están asociadas. La de `Respuesta` se nombra a sí misma | Que cada colaboración sea una línea del diagrama |

En el original, además, las listas `LTER` y `LERxA` dicen que guardan `Evaluacion`. Acá ya están con su tipo, `EvaluaciónRealizada`.

> [!NOTE] Parece un error y no lo es
> El controlador le manda mensajes a `Sistema`, su CRC lo nombra, y en el diagrama de clases **no hay una línea** entre los dos. En una clase de 2024 le preguntaron por esto a la cátedra: es una convención suya, la dejan afuera para que no se crucen las líneas. En las diapositivas de 2026, en cambio, [sí la dibujan](agregar-analisis.md#el-diagrama-de-clases). Dibujala: es lo más nuevo y cierra con la secuencia.

> [!TIP] Cómo usarlo en el examen
> Dejá diez minutos para el [control final](../practico/guia.md#control-final-que-todo-cierre): paso con mensaje, mensaje con operación, colaboración con asociación. Las diferencias entre diagramas son lo más fácil de encontrar al corregir, y también lo más fácil de evitar.

## Seguí con

- [Consultar resultados](5-realizacion.md), el otro caso de uso de este mismo enunciado: lo inicia el docente y es una consulta.
- [Glam Eventos](../practico/glam-eventos.md), un final completo con la misma forma.

*Fuentes: guías de trabajos prácticos 4, «Modelado de casos de uso», y 5, «Realización de casos de uso» (cátedra, 2026). Los diagramas están vueltos a dibujar. «Qué mirar», «Qué copiar de acá» y «Encontrá lo que no cierra» son propios.*
