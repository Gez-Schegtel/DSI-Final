---
title: "Guía 5: realización de casos de uso"
corto: "Guía 5: realización"
subtitle: "De la descripción a las tarjetas CRC, las clases y la secuencia"
---

> [!IMPORTANT] Cómo usarla
> - Es el corazón del final: tarjetas CRC, clases y secuencia de **un** caso de uso suman **60 puntos** en el modelo.
> - Antes de abrir una resolución, hacé las tres cosas en papel. Compará después, artefacto por artefacto.
> - Si te alcanza para uno solo, hacé el **ejercicio 4**. Es un enunciado completo, como el del examen.
> - Las resoluciones son **propias**. El ejercicio desarrollado de la guía es [«Evaluar docente»](evaluar-docente.md), y el de las diapositivas de 2026, [«Agregar análisis»](agregar-analisis.md).

Para resolver sin ver las respuestas, bajá el original: [guía 5, en PDF](../../material/2026/guia-5-realizacion-de-casos-de-uso.pdf).

## Antes de empezar: en qué orden te conviene

La guía da [nueve pasos](evaluar-docente.md). En el examen, este orden ahorra tiempo:

1. **Descripción.** Es corta, y los otros tres artefactos salen de ahí.
2. **Clases en borrador**: nombres y relaciones, sin operaciones.
3. **Secuencia.** Cada mensaje que dibujás es una operación que falta en el borrador.
4. **Clases en limpio**, con esas operaciones, y nada más.
5. **Tarjetas CRC.** Elegí las tres clases que más hicieron en la secuencia: calcular, verificar, armar una lista.

Y antes de entregar, el [control final](../practico/guia.md#control-final-que-todo-cierre).

## Ejercicio 1. Consultar resultados

Considere el ejercicio 1 de la guía «Modelado de CU», haga la realización del caso de uso «Consultar resultados», realice sólo el camino estándar.

*La descripción está en la [guía 4](4-casos-de-uso.md#ejercicio-1-consultar-resultados).*

### Resolución

![Tarjetas CRC de Docente, Cursada y Resultado](../../assets/diagramas/g5-resultados-crc.svg)

![Diagrama de clases de «Consultar resultados»](../../assets/diagramas/g5-resultados-clases.svg)

**Primera parte: de quién es la consulta y qué cursadas puede ver** (pasos 1 a 3)

![Secuencia de «Consultar resultados», hasta que el docente elige una cursada](../../assets/diagramas/g5-resultados-sec-1.svg)

**Segunda parte: contar las respuestas** (paso 4)

![Secuencia de «Consultar resultados», desde que se eligió la cursada](../../assets/diagramas/g5-resultados-sec-2.svg)

| Qué mirar | Por qué |
|:---|:---|
| `Resultado` no está en el enunciado | Hace falta algo donde guardar las cuentas. Lo crea `Cursada`, que es quien tiene los datos: el [Creador](../teoria/3.3-solid-y-grasp.md#creador) |
| No hay clase principal | Es una **consulta**: puede ir directo. El docente ya lo da `CTRLSesion` |
| `Docente` filtra sus cursadas | Es el [Experto](../teoria/3.3-solid-y-grasp.md#experto-en-informacion): nadie más las conoce |
| Un `loop` adentro de otro | Por cada evaluación realizada, por cada respuesta que tiene |
| `Resultado` no conoce al alumno | Así, aunque alguien lo intente, el docente no puede saber quién contestó qué |

## Ejercicio 2. Sacar turno

Considere el ejercicio 3 de la guía «Modelado de CU», haga la realización del caso de uso «Sacar turno», realice sólo el camino estándar.

*El enunciado y la descripción están en la [guía 4](4-casos-de-uso.md#ejercicio-3-sacar-turno). La cátedra avisó que es un escenario **de final**.*

### Resolución

![Tarjetas CRC de Turno, Tarea y PasarelaRNA](../../assets/diagramas/g5-turno-crc.svg)

![Diagrama de clases de «Sacar turno»](../../assets/diagramas/g5-turno-clases.svg)

**Primera parte: el automóvil y el taller** (pasos 1 a 9)

![Secuencia de «Sacar turno», hasta que se elige el taller](../../assets/diagramas/g5-turno-sec-1.svg)

**Segunda parte: las tareas, el presupuesto y la confirmación** (pasos 10 a 16)

![Secuencia de «Sacar turno», desde las tareas hasta el comprobante](../../assets/diagramas/g5-turno-sec-2.svg)

| Qué mirar | Por qué |
|:---|:---|
| `PasarelaRNA` y `PasarelaTaller` | Un sistema ajeno entra detrás de una clase propia. Si el Registro cambia la forma de consultarlo, cambia **una** clase: [Fabricación Pura](../teoria/3.3-solid-y-grasp.md#fabricacion-pura) |
| El turno se **crea** antes de que el cliente acepte | Hace falta para calcular: conoce las tareas. Se **guarda** recién al final, con `agregarTurno(tu)`. Si no acepta, no quedó en ninguna lista |
| `Turno` suma las horas y los costos | Es el Experto. Y cada `Tarea` sabe el suyo |
| Primero se confirma con el taller y después se guarda | Si el taller falla, no queda registrado un turno que nadie reservó |
| `esDeLaMarca(au)` va a `ServicioTecnico` | Es una regla de la empresa, no del automóvil |

## Ejercicio 3. Armar hoja de ruta

Considere el ejercicio 6 de la guía «Modelado de CU», haga la realización del caso de uso «Armar hoja de ruta», realice sólo el camino estándar.

*El enunciado y la descripción están en la [guía 4](4-casos-de-uso.md#ejercicio-6-fabrica-de-muebles).*

### Resolución

![Tarjetas CRC de HojaDeRuta, Tarea y Seccion](../../assets/diagramas/g5-hoja-crc.svg)

![Diagrama de clases de «Armar hoja de ruta»](../../assets/diagramas/g5-hoja-clases.svg)

**Primera parte: del pedido a las tareas estándar** (pasos 1 a 4)

![Secuencia de «Armar hoja de ruta», hasta que se cargan las plantillas](../../assets/diagramas/g5-hoja-sec-1.svg)

**Segunda parte: ajustar, asignar y registrar** (pasos 5 a 10)

![Secuencia de «Armar hoja de ruta», desde los cambios hasta la impresión](../../assets/diagramas/g5-hoja-sec-2.svg)

| Qué mirar | Por qué |
|:---|:---|
| `TareaEstandar` y `Tarea` son **dos** clases | Una es la plantilla y la otra, lo que se hace ese día. Si mañana cambia la plantilla, las hojas viejas no |
| `cargarPlantillas()` lo resuelve la hoja | Le pide los ítems al pedido, a cada ítem su tipo y a cada tipo sus tareas. El controlador no se entera |
| Los disponibles los arma `Seccion` | «Cada operario pertenece a una de estas secciones»: es quien los conoce |
| El `ref` | Es la lista filtrada de siempre, la [receta 3](../practico/guia.md#cuatro-recetas): `loop`, `opt` y `add`. Se dibuja aparte y acá queda el nombre |
| El tiempo total es la **suma** | Supone que las tareas van una después de la otra. Si pueden ir en paralelo, hay que preguntar: es un supuesto y conviene escribirlo |

## Ejercicio 4. Evaluación de desempeño

Una importante empresa realiza semestralmente la evaluación de desempeño de su personal, que requiere que se informatice para una mejor gestión de esta parte del proceso de la empresa. El gerente (aprobador, el que aprueba la evaluación) es quien confecciona esta evaluación semestral. Para ello define una serie de ítems a cumplir por los empleados (evaluados), que son notificados al inicio del semestre. Estos ítems pueden ser los mismos de evaluaciones anteriores, incorporarse nuevos y/o eliminarse otros. Todo depende de los objetivos a nivel empresarial. Algunos de los ítems a evaluar son: creatividad e innovación, comunicación, responsabilidad, asistencia y puntualidad, cooperación, logros, formación, etc. Los valores para cada uno de los ítems van del 0 al 3 (donde 0 es que no aporta en ese ítem o no cuenta con esa actitud/valor y el 3 es que lo realiza y lo hace de la mejor manera).

Una vez definidos todos los ítems a evaluar, publica la evaluación que deberá ser completada por los evaluadores. Cada empleado es evaluado por su director de área (evaluador). Al momento de evaluar a un empleado, debe seleccionar el empleado que desea evaluar, donde se le mostrará la evaluación disponible compuesta por el listado de ítems a evaluar (previamente seleccionados por el gerente), y debe elegir el valor para cada uno de los ítems. Una vez finalizado debe publicar la evaluación realizada.

En esta instancia el evaluado puede acceder a ver su evaluación y también completar alguna observación o aclaración para luego notificarse de dicha evaluación. En ese momento el evaluador y el evaluado solo pueden visualizar la evaluación. El aprobador revisa la evaluación, completa con comentarios u observaciones si lo cree necesario y aprueba o rechaza la evaluación.

El evaluador debe tener la posibilidad al ingresar de visualizar las evaluaciones que tiene pendiente. También debe poder visualizar todas las evaluaciones que realizó a cada empleado en cada uno de los semestres. El evaluado al ingresar debe visualizar si tiene una evaluación pendiente de notificación, luego poder acceder a todas las evaluaciones anteriores. El aprobador también debe poder visualizar todas las evaluaciones realizadas hasta una fecha dada. En ocasiones puede solicitar una lista de aquellos empleados que han tenido 2 evaluaciones consecutivas rechazadas.

**Consignas**

1. Realizar el DCU completo.
2. Realizar la descripción del CU «Confeccionar evaluación semestral», con al menos 2 caminos alternativos significativos.
3. Realización de CU «Confeccionar evaluación semestral»: tarjetas CRC, diagrama de clases y diagrama de secuencia.
4. Realizar la descripción del CU «Evaluar empleado», con al menos 2 caminos alternativos significativos.
5. Realización de CU «Evaluar empleado»: tarjetas CRC, diagrama de clases y diagrama de secuencia.

### Resolución de la consigna 1

![Diagrama de casos de uso de la evaluación de desempeño](../../assets/diagramas/desempeno-cu.svg)

- El enunciado nombra a cada quien de dos formas: por su cargo (gerente, director de área, empleado) y por su papel (aprobador, evaluador, evaluado). Es **el mismo actor**: elegí un nombre y usalo siempre.
- Lo que cada uno ve «al ingresar» (sus pendientes) no es un caso de uso aparte: es el **primer paso** de «Evaluar empleado» y de «Notificarse de la evaluación».
- «Listar empleados con dos rechazos seguidos» sí es otro: es otro objetivo.
- **Supuestos**: la notificación va por correo, y los empleados y las áreas los carga Recursos Humanos. El enunciado no dice quién.

### Resolución de la consigna 2

- **Actor**: Gerente. **Actor secundario**: Servicio de correo.
- **Precondición**: el gerente está autenticado.
- **Poscondición**: la evaluación del semestre quedó publicada, y el personal, notificado.

**Camino estándar**

1. El gerente indica que quiere confeccionar la evaluación del semestre.
2. El sistema muestra los ítems de la última evaluación.
3. El gerente elige cuáles siguen.
4. El gerente agrega los ítems nuevos, con su nombre y su descripción.
5. El sistema muestra la evaluación completa.
6. El gerente confirma la publicación.
7. El sistema publica la evaluación, notifica a los empleados e informa que quedó publicada.

**Caminos alternativos**

**2.a Es la primera evaluación**

1. El sistema informa que no hay ítems anteriores.
2. Ir a 4.

**2.b Ya hay una evaluación publicada para este semestre**

1. El sistema la muestra e informa que no se puede modificar.
2. Finaliza el caso de uso.

**6.a El gerente prefiere seguir en otro momento**

1. El sistema guarda la evaluación sin publicarla.
2. Finaliza el caso de uso.

«Significativos» quiere decir que cambien lo que pasa. «El gerente cancela» existe en todos los casos de uso y no le agrega nada a este.

### Resolución de la consigna 3

![Tarjetas CRC de Evaluacion, Item y Empresa](../../assets/diagramas/g5-confeccionar-crc.svg)

Un solo diagrama de clases sirve para los dos casos de uso: comparten casi todo. Si en el examen te piden uno, dejá afuera lo que ese caso no usa.

![Diagrama de clases de la evaluación de desempeño](../../assets/diagramas/g5-desempeno-clases.svg)

![Secuencia de «Confeccionar evaluación semestral»](../../assets/diagramas/g5-confeccionar-sec.svg)

| Qué mirar | Por qué |
|:---|:---|
| `Evaluacion` y `EvaluacionRealizada` | Otra vez la **plantilla** y **cada vez** que se usa. Es el mismo par que en «Evaluar docente» |
| `Evaluacion` y `Item` se **asocian**, no hay composición | El mismo ítem puede estar en la evaluación de varios semestres |
| No hay clases `Gerente`, `Director` ni `Evaluado` | Son papeles de un `Empleado`: el director también es evaluado. Los papeles van como nombre de la relación: *evaluado*, *evaluador*, *dirige* |
| `Nota` | El valor no es del ítem ni del empleado. Es de ese ítem **en** esa evaluación |

### Resolución de la consigna 4

- **Actor**: Director de área.
- **Precondición**: el director está autenticado y hay una evaluación publicada para el semestre.
- **Poscondición**: la evaluación del empleado quedó publicada.

**Camino estándar**

1. El director indica que quiere evaluar a un empleado.
2. El sistema muestra los empleados de su área que todavía no evaluó.
3. El director elige uno.
4. El sistema muestra los ítems a evaluar.
5. El director le da un valor a cada ítem.
6. El director publica la evaluación.
7. El sistema verifica que no falte ningún valor, la registra e informa que quedó publicada.

**Caminos alternativos**

**2.a No quedan empleados pendientes**

1. El sistema informa que ya evaluó a toda su área.
2. Finaliza el caso de uso.

**6.a El director prefiere seguir en otro momento**

1. El sistema guarda los valores cargados, sin publicar.
2. Finaliza el caso de uso.

**7.a Hay ítems sin valor**

1. El sistema informa cuáles son.
2. Ir a 5.

### Resolución de la consigna 5

![Tarjetas CRC de EvaluacionRealizada, Area y Empleado](../../assets/diagramas/g5-evaluar-crc.svg)

*El diagrama de clases es el de la consigna 3.*

**Primera parte: a quién le falta la evaluación** (pasos 1 a 3)

![Secuencia de «Evaluar empleado», hasta que se elige el empleado](../../assets/diagramas/g5-evaluar-sec-1.svg)

**Segunda parte: los valores y la publicación** (pasos 4 a 7)

![Secuencia de «Evaluar empleado», desde los ítems hasta la confirmación](../../assets/diagramas/g5-evaluar-sec-2.svg)

| Qué mirar | Por qué |
|:---|:---|
| El director sale de `CTRLSesion`, y su área, de él | Nunca le preguntes al actor quién es ni qué dirige |
| Los pendientes se filtran con `[no ya]` | Es la lista filtrada de siempre, con la condición al revés |
| `create(ev, e, d)` | La evaluación realizada nace sabiendo **qué** se evalúa, a **quién** y **quién** lo hace |
| `er` se agrega en dos lugares | En `Empresa`, para el listado del gerente, y en el empleado, para que vea las suyas |
| `estaCompleta()` va antes de guardar | Es la verificación del paso 7 |

> [!TIP] Seguí con este mismo caso
> En la [guía 6](6-estados.md) está el ciclo de vida de la evaluación: de *en definición* a *aprobada* o *rechazada*.

*Fuentes: guía de trabajos prácticos 5, «Realización de casos de uso» (cátedra, 2026). Las resoluciones y los supuestos son propios.*
