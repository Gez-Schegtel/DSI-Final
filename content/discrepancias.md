---
title: "Discrepancias entre las fuentes"
subtitle: "Dónde los apuntes, los cuestionarios y los libros no coinciden"
---

> [!IMPORTANT] Cómo se decidió qué es «la verdad»
> 1. **Primero, la cátedra**, que es quien toma el examen: diapositivas, guías, clases y las respuestas correctas de los cuestionarios. Entre dos materiales suyos, vale **el más nuevo**: 2026, después 2025, después 2024.
> 2. **Después, la bibliografía** del programa: Rumbaugh y la especificación de UML, Larman, Jacobson, Gamma, Bass, Sommerville, Pressman. Decide cuando la cátedra no lo dice o se contradice.
> 3. **Después, [los apuntes de Deni](originales.md#los-apuntes-de-deni)**, que son la base de casi todo y en general están bien.
>
> Cuando no coinciden, acá está **qué dice cada uno** y **qué te conviene contestar**.

## Las que más importan

### ¿De dónde salen las pruebas de caja blanca?

- **Cuestionario 2024:** marca como correcta «los casos de prueba de caja blanca se derivan de los casos de uso».
- **Jacobson** (c. 3 y 11): del **caso de uso** salen las de caja **negra**; de la **realización** del caso de uso en el diseño, las de caja **blanca**.
- **Qué contestar:** en el **oral**, lo de Jacobson, y nombralo. Si te aparece esa misma opción en un cuestionario, sabé que la cátedra la tomó como válida.

### ¿Los GRASP son ocho o nueve?

- **La cátedra, en clase** (2024): «nueve patrones GRASP, cinco principios SOLID».
- **Larman** (c. 17 y 25): los mismos **nueve**. Experto en información, Creador, Controlador, Bajo acoplamiento, Alta cohesión, Polimorfismo, Fabricación pura, Indirección y Variaciones protegidas.
- **Programa 2026 y apunte de Carmona:** nombran ocho. Les falta **Fabricación pura**.
- **Qué contestar:** nueve. En 2026, Fabricación pura fue la respuesta correcta en el [cuestionario de GRASP](#examen-c-2026) y en la [simulación 5](#examen-s5-2026).

### ¿Cohesión «secuencial» o «de información»?

- **Cátedra** (guía 10, apunte de diseño estructurado y segundo parcial de 2021): entre la de comunicación y la funcional va la **secuencial**: lo que sale de una parte entra en la otra.
- **[Apuntes de Deni](../material/deni/3.3-solid-y-grasp.pdf#page=14):** en ese lugar ponen la **de información**, que es de otra clasificación.
- **Qué contestar:** secuencial. En un oral pidieron esa, la de comunicación y la funcional, con detalle.

### ¿El controlador lleva una línea a la clase principal?

- **Diapositivas de 2026** (*Agregar análisis*): **sí**, `CTRLAgregarAnalisis` 1 — 1 `CliLab`.
- **Guía 5** (*Evaluar docente*): no está dibujada. En una clase de 2024 lo explicaron: la dejan afuera a propósito, para que no se crucen las líneas.
- **Qué contestar:** dibujala. Es lo más nuevo, y además cierra con la secuencia: si le manda mensajes, la conoce.

### Cohesión y acoplamiento, dados vuelta

- **Apuntes de Deni** ([3.3, p. 15](../material/deni/3.3-solid-y-grasp.pdf#page=15)): «bajo acoplamiento implica baja cohesión» y «la cohesión es entre clases».
- **Larman** (c. 17): suelen ir juntos **alta** cohesión y **bajo** acoplamiento. La **cohesión** es **dentro** de una clase; el **acoplamiento**, **entre** clases.
- **Qué contestar:** lo de Larman.

### ¿Una interfaz puede tener atributos?

- **Cátedra y manual de Rumbaugh (UML 1):** no, solo operaciones.
- **UML 2.5.1** (10.4.3): sí, puede declarar propiedades, que la clase que la realiza está obligada a cumplir.
- **Qué contestar:** «no tiene implementación ni estado propio». Si te preguntan más, aclarás la diferencia entre versiones.

### El valor por omisión de una generalización

- **UML 2.0 a 2.4.1:** `{incomplete, disjoint}`.
- **UML 2.5 y 2.5.1** (9.7.4): `{incomplete, overlapping}`.
- **Qué contestar:** escribí **siempre** la restricción en el diagrama y no dependés del valor por omisión.

### ¿El PUDS es ágil?

- **Cátedra:** no. Es un marco genérico y no una guía técnica como Scrum o XP.
- **Otros autores:** existen adaptaciones ágiles, como la que propone Larman.
- **Qué contestar:** la de la cátedra. Que sea **iterativo e incremental** no alcanza para ser ágil.

### Si el proyecto es más grande, ¿se alargan las iteraciones?

- **Tres relatos de orales anteriores:** la respuesta esperada era «las fases pueden crecer; las iteraciones **no**: duran siempre de **dos a cuatro semanas**».
- **Jacobson** (c. 12): lo que crece es sobre todo la **cantidad** de iteraciones. Cada una puede durar entre **una semana y tres meses**.
- **Qué contestar:** «hay **más iteraciones**, de dos a cuatro semanas cada una». Nombrá el rango de Jacobson solo si lo discuten.

## Por unidad

### Unidad 1. Metodologías

| Dice el apunte | Lo correcto |
|:---|:---|
| El modelo en espiral «no es iterativo, solo es incremental» | Pressman lo clasifica como **evolutivo**: iterativo y guiado por **riesgo** |
| La definición de metodología de Pfleeger | Es la definición de **ingeniería de software** de la IEEE |
| «Iterativo e incremental es la metodología más usada» | Es un **modelo de proceso**, no una metodología |
| Booch, *The History of Software Engineering*: UML es estándar de la OMG desde 1987 | Es una errata del artículo: fue en **1997** (Rumbaugh, c. 1) |

### Unidad 2. Interfaces

| Dice | Lo correcto |
|:---|:---|
| Objetivo de salida 4: «que esté disponible cuando se necesita» | El texto habla de **dónde** se necesita; **cuándo** es el objetivo 5 |
| Cuestionario 02, caso John Smith: no acepta «¿en dónde se necesita la salida?» | Es discutible: el enunciado dice «en todo el país» |

### Unidad 3. Objetos y UML

| Dice el apunte | Lo correcto |
|:---|:---|
| Polimorfismo estático es «sobreescritura con distintos parámetros» | Eso es **sobrecarga**. Sobreescribir es redefinir en la subclase, con la **misma** firma |
| Mensaje y método, como sinónimos | **Mensaje** es el pedido; **operación**, el servicio; **método**, la implementación |
| Un tipo de dato «no tiene atributos» | Puede tener estructura (una `Fecha` tiene día, mes y año). Lo que no tiene es **identidad** |
| La definición de dependencia de amistad es igual a la de importación | Es un error de copiado. Amistad: un elemento accede al contenido de otro **sin importar su visibilidad** |
| Las actividades son «una forma especial de máquina de estados» | Era así en **UML 1**. En UML 2 son independientes |
| `«access»` da permiso y obliga a usar el nombre calificado; `«import»`, además, agrega los nombres | Era así en **UML 1**. En UML 2.5.1 (7.4.4), y en la guía de la cátedra de 2026, los dos agregan los nombres: *import* es **pública** y *access*, **privada** |
| Los elementos de un paquete pueden ser públicos, **protegidos** o privados | Era así en **UML 1**. En UML 2.5.1 (12.4), y en la guía de la cátedra de 2026, son **públicos o privados** |
| Una clase asociación admite **un solo enlace** por cada par de objetos (Rumbaugh) | UML 2.5.1 (11.5.3.2) admite **varios**. En el examen seguí con la regla clásica: si el mismo par se puede repetir, hacé una **clase común**, que sirve en las dos versiones |
| El polimorfismo (GRASP) «siempre usa herencia» | También se logra con **interfaces** |
| El cuestionario titula el principio abierto/cerrado como «Single Responsibility Principle» | Es una errata del título: el contenido es de **abierto/cerrado** |

### Unidad 5. Procesos

| Dice el apunte | Lo correcto |
|:---|:---|
| «El hito es un conjunto de actividades» | Es un **punto de control**: se alcanza cuando ciertos **artefactos** llegan a un estado definido |
| En el flujo de diseño, primero se diseña la clase y después el caso de uso (flecha de la figura 9.16 de Jacobson) | El **texto** de esa misma página (221) lo cuenta al revés, y para terminar una clase hace falta la realización del caso de uso. Se va y se viene: **primero el caso de uso**, después sus clases |
| Lean y Kanban «no se consideran ágiles» | Es discutible. Contestá lo de la cátedra y aclará que otros autores los incluyen |
| FDD: autor dudoso | **Jeff De Luca** y **Peter Coad** |
| «Semana de 40 horas» | Así se llamaba en la primera edición de XP. En la segunda es **trabajo energizado** |
| Las 12 prácticas de XP, citando el libro de 2004 | Las **12** son de la primera edición. La segunda las reorganiza en primarias y corolarias |

### Unidad 6. Patrones

| Dice el apunte | Lo correcto |
|:---|:---|
| Composite, con la motivación de Observer | Composite arma **árboles** parte-todo y trata igual a lo simple y a lo compuesto |
| Los patrones «solo se aplican a la orientación a objetos» | Gaona lo da como **discutible**, según el propio apunte. Los **GoF** son de objetos; la idea de patrón es más general (viene de la arquitectura de edificios) |

### Práctico

| Dice | Lo correcto |
|:---|:---|
| Guía «Realización de CU»: los alternativos están numerados 2.a y 7.a | En esa versión de la descripción corresponden a los pasos **3** y **8** |
| DevTrack: «repite los pasos 9 a 13» | El ciclo va del **7** al **11** |
| Las Leonas del Sur: la resolución de la cátedra y su enunciado no coinciden en algunos detalles | Están uno por uno, con el porqué, en [su diagrama de clases](practico/leonas-del-sur.md#diagrama-de-clases) |

### Bibliografía

El programa cita «Fowler, M. (2015)» para microservicios. El artículo *Microservices* es de **James Lewis y Martin Fowler**, del 25 de marzo de **2014**.

## Exámenes viejos con la clave mal

En las hojas que circulan hay respuestas equivocadas o que se contradicen entre sí. Están una por una, con qué contestar, en [Exámenes de teoría](examenes/teoricos.md#claves-que-estan-mal-o-se-contradicen).

## Lo que no está comprobado

- **Calidad (unidad 7).** No se consiguieron los capítulos de calidad de Pressman. Las cinco visiones de Garvin y la definición de calidad están comparadas con **diapositivas** de la 7.ª edición. Las cuatro categorías de costos, con un artículo de ingeniería de la calidad, no con el libro.
- **Práctico.** Las resoluciones son **propias**, con las convenciones de la cátedra: no las corrigió nadie. Las excepciones son cuatro. [Evaluar docente](guias/evaluar-docente.md) y [Agregar análisis](guias/agregar-analisis.md) son de la cátedra. El [segundo parcial 2021](practico/musculo-2p.md) tiene la clave oficial. En [Las Leonas del Sur](practico/leonas-del-sur.md), las clases, el código y el Warnier parten de la resolución de la cátedra.

## Fuentes en la web

- [OMG, *Unified Modeling Language* 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF): la norma oficial, que la cátedra da en 2026 para consultas. Los números entre paréntesis de esta página son sus secciones. Con ella se compararon importación (7.4), generalización (9.7), interfaces (10.4), asociaciones (11.5), paquetes (12), estados (14.2), interacciones (17), casos de uso (18.1) y despliegue (19).
- [Generalización en UML](https://uml-diagrams.org/generalization.html) y [OMG, incidencia UMLR-399](https://issues.omg.org/issues/UMLR-399): el valor por omisión en las versiones anteriores.
- [OMG, incidencia UMLR-560](https://issues.omg.org/issues/UMLR-560): atributos en interfaces.
- [UML, asociaciones y extremos (7.3.3)](https://site.uottawa.ca/~tcl/gradtheses/mnojoumian/ThesisFiles/FinalSpec/UML/7.3.3.html) y [OMG, incidencia UMLR-121](https://issues.omg.org/issues/UMLR-121): navegabilidad y dueño de un extremo en versiones anteriores.
- [Shraim, «A Simple Model for Identifying Costs of Quality»](https://peer.asee.org/34051.pdf): prevención, evaluación y fallas internas y externas.
- Las Leonas del Sur, resolución de la cátedra: [clases y código](https://docs.google.com/document/d/1eX7Bb1exExOYOM2X-CIRzR6psa-IB68YkmtxhV83Tdc) y [pantallas y listados](https://docs.google.com/document/d/1os2QeiN_70En_jMAG-9BvnTB9kQH3llKo23A211nf3I).
- [Diapositivas de calidad de Pressman](https://www.slideshare.net/slideshow/effective-software-process-the-software-quality-dilemma/267647748): visiones de Garvin, costos.
- [Microsoft: STRIDE](https://msdn.microsoft.com/en-us/magazine/cc163519.aspx) y [OWASP: modelado de amenazas](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html).
