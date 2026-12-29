---
title: "Segundo parcial 2023: solicitudes de compra"
corto: "2.º de 2023: Compras"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> La **estructura del final** (casos de uso, descripción, CRC, clases y secuencia) con el ciclo de vida de un objeto en lugar de la página: **el mismo formato que el final de [octubre de 2026](bicicletas.md)**. El enunciado es literal, con sus errores de tipeo. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [foto del enunciado](../../material/examenes/2p-2023-compras.pdf) y [una resolución de estudiantes](../../material/examenes/2p-2023-compras.pdf#page=2).

Desde la Secretaría de Ciencia y Tecnología, se requiere informatizar el proceso de solicitudes de compra de insumos y equipamiento que los distintos centros y grupos de la facultad requieren para el normal desarrollo de sus proyectos de investigación. Las solicitudes de compras se realizan a partir de que la secretaria notifica a los responsables de los centros/grupos que están habilitados para cargar las correspondientes solicitudes. Para cada solicitud se debe indicar cuál es Grupo y el proyecto para el cual se realiza la solicitud. Por ejemplo: si el Centro CInApTIC (Centro de Investigación Aplicada a las Tecnologías de la Información y la Comunicación) quiere realizar una solicitud además de indicar el centro debe indicar cuál es el proyecto para el que se efectúa la solicitud. Cada proyecto tiene un código que podría ser, por ejemplo: 8613 y el nombre es "Diseño de Modelos Inteligentes de IOT aplicados a salud y ambiente (DIMIASA)". Esa solicitud debe contar con una fecha en la cual se realizó y el área de patrimonio al cual se le imputará el gasto (esto es cada secretaría o dependencia de la facultad tiene un código que lo identifica, por ejemplo: 1: Secretaría de Ciencia y Tecnología, 5: Dirección Departamento de Sistemas). Luego, se debe cargar en detalle cada uno de los artículos que se requiere. Para ello se carga el código del sitio Comprar.gob.ar (si se quiere comprar una notebook, el código de comprar es 4.3.6-6160.264), la descripción (Ej: Notebook HP 15-ef2514la, memoria 8GB de RAM DDR4-3200 MHz (1 x 8 GB), cantidad solicitada, precio unitario solicitada, total solicitada, el rubro del artículo (5: equipamiento informático, 16: instrumentos menores de laboratorio, 28: elementos de protección personal, entre otros), el código del artículo (cada rubro tiene artículo, entonces si se selecciona rubro 5 el código de artículo será 6: notebook porque es lo que se quiere comprar siguiendo el ejemplo), luego se cargan al menos 3 proveedores sugeridos.

Una vez realizada la carga de todos los grupos y que la secretaria de ciencia y tecnología realiza el control de los solicitado se habilita al responsable del área de compras a iniciar el proceso de licitación. Para el ello este responsable, debe agrupar los artículos solicitados teniendo en cuenta los proveedores y si los mismos son inventariables o no. Una vez realizada esta agrupación, se envía las invitaciones a los proveedores. Los proveedores envían sus ofertas para los artículos que comercializa.

Una vez finalizado el periodo de recepción de ofertas, el responsable de compras genera el cuadro comparativo con todos los artículos solicitados y las ofertas recibidas. Una vez finalizado el cuadro notifica a la secretaria de ciencia y tecnología que el pedido se encuentra listo para que los responsables de los centros/grupos de investigación realicen la pre adjudicación de las ofertas. La secretaria de ciencia y tecnología controla que estén todos los artículos solicitados y asignados a los centros/grupos correspondientes y luego notifica los responsables.

Los responsables de los centros/grupos realizan la pre adjudicación teniendo en cuenta la descripción de la oferta y los precios presentados por los proveedores. Una vez efectuada la pre adjudicación se notifica al responsable de compra para que genere y envíe la correspondiente orden de compra. Los proveedores tienen 10 días para entregar los artículos adjudicados. En la secretaria de ciencia y tecnología se reciben los artículos de los proveedores y se notifica al responsable de compras de la recepción para que se genere la correspondiente orden de pago. Luego de emitida y enviada la orden de pago la solicitud de compra se da por finalizada.

**Consigna**

1. Modelado de casos de uso.

   a. Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso "Solicitar compra", incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(10)**

2. Realización del caso de uso "Solicitar compra".

   a. Confeccionar 3 tarjetas CRC (clases entidad y significativas para la realización del caso de uso). **(10)**

   b. Desarrollar el diagrama de clases UML, especificando sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(30)**

3. Desarrollar el modelo de ciclo de vida del objeto "solicitud". **(20)**

## Las trampas del enunciado

> [!WARNING] Leelo dos veces antes de dibujar
> - **Hay dos códigos distintos.** El de Comprar (4.3.6-6160.264) se escribe en cada renglón del pedido. El de la facultad (rubro 5, artículo 6) es del `Articulo` y se elige de una lista.
> - **«Al menos 3 proveedores»** es de **cada artículo**, no de la solicitud. Es una multiplicidad: `3..*`.
> - **La Secretaría aparece tres veces**: es el actor que controla, es la clase principal y es una de las áreas de patrimonio («1: Secretaría de Ciencia y Tecnología»). Son tres papeles distintos.
> - **Comprar.gob.ar no es un actor.** El enunciado dice que se carga el código, no que los dos sistemas se hablen.
> - **El total se calcula.** No es un dato que se cargue, aunque esté en la lista.

El formulario de papel que este sistema reemplaza está en la guía de ese mismo año. Mirarlo aclara casi todo: es la [solicitud Nº 398](../guias/anteriores.md#ejercicio-10-tres-documentos-de-la-facultad).

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de las solicitudes de compra](../../assets/diagramas/com-cu.svg)

- **Notificar no es un caso de uso.** Es el último paso del anterior: al terminar de controlar, el sistema avisa.
- **Los dos «Administrar»** responden a la pregunta de siempre: ¿de dónde salen esas listas?
- La recepción la registra la **Secretaría**, porque los artículos se reciben ahí. El proveedor los lleva, pero no usa el sistema para eso.
- La **agrupación** de artículos no va aparte: es parte de *Iniciar licitación*.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Solicitar compra»**

**Actor:** Responsable del centro o grupo. **Precondición:** está autenticado y la Secretaría habilitó la carga de su grupo. **Poscondición:** la solicitud queda registrada con su fecha, sus artículos y los proveedores sugeridos, a la espera del control.

1. El responsable indica que quiere solicitar una compra.
2. El sistema muestra los grupos que tiene a cargo y las áreas de patrimonio.
3. El responsable elige el grupo que solicita y el área a la que se imputa el gasto.
4. El sistema muestra los proyectos de ese grupo.
5. El responsable elige el proyecto.
6. El sistema muestra los rubros.
7. El responsable elige un rubro.
8. El sistema muestra los artículos de ese rubro.
9. El responsable elige uno e indica el código de Comprar, la descripción, la cantidad y el precio unitario.
10. El sistema calcula el total del artículo y muestra los proveedores.
11. El responsable sugiere tres proveedores o más.
12. El sistema suma el artículo a la solicitud y muestra el total. *(Los pasos 7 a 12 se repiten por cada artículo.)*
13. El responsable indica que terminó.
14. El sistema muestra el resumen y pide que confirme.
15. El responsable confirma.
16. El sistema registra la solicitud con la fecha del día e informa su número.

Alternativos: **4.a El grupo no tiene proyectos**, **11.a Sugirió menos de tres proveedores**, **11.b Falta un proveedor en la lista** y **15.a Quiere cambiar un artículo**.

**11.a Sugirió menos de tres proveedores**

1. El sistema informa cuántos faltan.
2. Ir a 11.

**15.a Quiere cambiar un artículo**

1. El responsable elige el artículo que quiere cambiar.
2. El sistema muestra lo que había cargado.
3. El responsable corrige los datos o lo quita.
4. El sistema recalcula el total.
5. Ir a 14.

> [!TIP] Qué es un alternativo «significativo»
> El que sale del enunciado (al menos tres proveedores) o el que cambia el recorrido (corregir un artículo). «Dejó un campo vacío» es una validación: no gastes uno de los dos en eso.
>
> «La Secretaría no habilitó al grupo» tampoco va: ya está en la **precondición**, así que el caso ni empieza.

## 2a. Tarjetas CRC

![Tarjetas CRC de Solicitud, ItemSolicitud y Grupo](../../assets/diagramas/com-crc.svg)

La consigna pide clases **entidad**: no van la interfaz ni la controladora.

## 2b. Diagrama de clases

![Clases que realizan «Solicitar compra»](../../assets/diagramas/com-clases.svg)

- `Rubro` **contiene** sus artículos: el código 6 solo quiere decir «notebook» adentro del rubro 5.
- `inventariable` no se usa en este caso, pero está en el enunciado y lo necesita *Iniciar licitación* para agrupar. Va en `Articulo`, no en el ítem: una notebook es inventariable la pida quien la pida.
- La flecha de `Solicitud` a `Grupo` se podría deducir del proyecto, que es de un solo grupo. Queda porque el enunciado pide indicar los dos.
- `getTotal()` está en las dos clases: la solicitud suma lo que le responde cada ítem. **El total no es un atributo.**

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Solicitar compra»](../../assets/diagramas/com-secuencia.svg)

**`ref` Registrar solicitud**

![Registrar la solicitud con sus artículos](../../assets/diagramas/com-ref-registrar.svg)

- **Dos listas dependen de lo que se eligió antes**: los proyectos se le piden al **grupo**, y los artículos, al **rubro**. Responde quien tiene los datos: es el patrón [Experto](../teoria/3.3-solid-y-grasp.md).
- Los rubros y los proveedores se piden **una** vez, antes del `loop`. No cambian entre un artículo y otro.
- `d` son los datos que escribe la persona: código de Comprar, descripción, cantidad y precio. `LPS` son los proveedores que sugirió y `LI`, lo que lleva cargado.
- La solicitud se crea **recién al confirmar**. Hasta ahí el total lo lleva la controladora, y si la persona abandona no queda nada a medias.
- `Solicitud` crea sus ítems porque los contiene: patrón **Creador**.

## 3. Ciclo de vida de «solicitud»

![Máquina de estados de la solicitud de compra](../../assets/diagramas/com-estados.svg)

- **El orden sale del texto.** La trampa es la preadjudicación: va **antes** de la orden de compra, y la hace el grupo, no Compras.
- **Las notificaciones son efectos** de una transición, no estados.
- `[cargaron todos los grupos]` es una condición sobre **otras** solicitudes: la licitación arranca para todas juntas. Por eso va como guarda.
- Recibir ofertas y recibir una entrega parcial son transiciones **internas**: pasa algo, pero sigue en el mismo estado.
- `after(10 días)` es un **evento de tiempo**.

> [!NOTE] Lo que el enunciado no dice
> Qué pasa si el proveedor no entrega en diez días, y qué hace la Secretaría si encuentra un error al controlar. Acá se reclama la entrega y no se modela el rechazo. Si ponés otra cosa, por ejemplo un estado *Observada* que vuelve a *Cargada*, está bien: **escribí el supuesto** al lado.

## Autocorrección

- [ ] Los proveedores sugeridos están en cada ítem, con `3..*`
- [ ] El código de Comprar está en el ítem y el del artículo, en el artículo
- [ ] El total no aparece como atributo
- [ ] Las tres tarjetas son de clases entidad
- [ ] Los artículos se piden después de elegir el rubro
- [ ] La carga de artículos está en un `loop`
- [ ] La preadjudicación está antes de la orden de compra
- [ ] Ningún estado es una acción («controlando», «notificar»)

*Fuentes: segundo parcial práctico 2023 (enunciado en un dibujo del material de otros años); solicitud de suministro de la guía 1 de 2023; convenciones de la cátedra (guías 3, 4 y 6, 2026).*
