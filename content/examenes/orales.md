---
title: "Qué tomaron en los orales"
subtitle: "Relatos y finales escritos, de 2009 a 2022"
---

> [!IMPORTANT] Lo que muestran los relatos
> - Los orales de **2026** están en [Cómo es el final](../00-como-es-el-final.md#finales-de-2026). Acá está todo lo anterior.
> - Se repiten el **Proceso Unificado**, los **nueve pasos**, la **disciplina de diseño**, **Liskov**, **cohesión y acoplamiento** y la **máquina de estados**.
> - Las preguntas vienen **en cadena**: lo que contestás abre la siguiente.
> - Cada una lleva a la respuesta para decir en voz alta o a la teoría.

## Cómo pregunta

- **Te da un rato y una hoja.** Anotá títulos y un dibujo antes de hablar. En una mesa pidió directamente un «cuadro sintético» del Proceso Unificado.
- **Se detiene donde dudás.** «Se detiene en preguntas en las cuales el alumno muestra poca claridad o incertidumbre.»
- **Cuida las palabras** de las definiciones: «es puntual en las palabras».
- **Reformula si te equivocás.** Alguien dijo que cohesión y acoplamiento no existen en objetos. Le pidió un ejemplo en objetos, lo dio y siguió adelante.
- **Espera la respuesta general**, no la marca. A «¿cómo implementás la persistencia?» le contestaron *Hibernate*. Estaba bien, pero esperaba *con un ORM*.
- A veces suma **opción múltiple y verdadero o falso**. Están en [Exámenes de teoría](teoricos.md).

## Las cadenas de preguntas

### Proceso Unificado

En estos relatos lo llaman **RUP**. Las fases y las tres características son las mismas.

| Pregunta | Qué contestar |
|:---|:---|
| ¿Qué es y cuáles son sus principios? | [La respuesta para el oral](#oral-puds) |
| ¿Cómo es el ciclo de vida completo? | Ciclos, cuatro **fases** por ciclo, **iteraciones** dentro de cada fase y un **hito** al final |
| ¿Cómo se relacionan las fases? | El resultado de una es la base de la siguiente: arquitectura candidata, línea base, sistema completo, versión en uso |
| ¿Qué disciplinas hay en cada fase? | **Las cinco en todas**, con distinto peso. Hacé [el dibujo](../teoria/5.1-proceso-unificado.md#ciclos-fases-iteraciones-e-hitos) |
| ¿Cuánto dura una fase? | Hasta que se cumple su **hito** |
| Si crece el proyecto, ¿crecen las fases? | **Sí** |
| ¿Y las iteraciones? | **No**: hay más. Cada una dura de **dos a cuatro semanas** |
| ¿Por qué es iterativo e incremental? | Para atacar primero los **riesgos** y tener retroalimentación temprana |
| ¿Por qué está dirigido por casos de uso? | Porque guían todo, de los requisitos a las pruebas. A alguien le funcionó contarlo con los **nueve pasos** |
| ¿Por qué está centrado en la arquitectura? | [La respuesta para el oral](#oral-arquitectura-y-puds) |
| ¿En qué se diferencia su planificación de la de cascada? | En cascada se planifica **todo al principio**. Acá hay un plan general de fases y el detalle se hace **para la iteración que sigue** |
| ¿Con qué artefactos termina la elaboración? | **Línea base ejecutable** de la arquitectura, el 80 % de los casos de uso especificados, los riesgos grandes resueltos y el plan de la construcción |

### Disciplina de diseño

La pidieron **completa** en seis mesas: introducción, cuadro comparativo con análisis, artefactos, trabajadores, quién responde por cada artefacto y flujo de trabajo. Está armada en [una respuesta para el oral](#oral-disciplina-de-diseno).

En una siguió con dos repreguntas. Qué es lo principal al **diseñar un caso de uso**: la **colaboración**. Y qué es un **subsistema** y qué tipos hay: [la respuesta](#oral-subsistemas).

En otra mesa pidió lo mismo de la disciplina de **análisis**: objetivo, trabajadores, artefactos, actividades y flujo de trabajo. [La respuesta](#oral-disciplina-de-analisis).

### De los casos de uso a los objetos

- **¿Qué es la realización de un caso de uso? ¿Cómo se compone? ¿En qué disciplina y flujo se hace?** [Respuesta](#oral-realizacion-de-caso-de-uso).
- **Los nueve pasos**, todos y con ejemplos. [La lista](../practico/guia.md#los-nueve-pasos-de-la-realizacion).
- **¿Cómo conseguís los primeros objetos y clases?** Le gustó una respuesta con dos caminos: del **modelo del negocio o del dominio**, y del **análisis gramatical** de la descripción, buscando sustantivos y verbos. [Más](../teoria/3.1-orientacion-a-objetos.md#1-identificar-clases).

### Sustitución de Liskov

Entre 2017 y 2022 era casi siempre la primera pregunta. «Ese tema es el filtrador.» La cadena completa: definición → qué permite → en qué tipo de lenguajes importa y por qué → ejemplo en pseudocódigo → diagrama de clases → relación con el polimorfismo.

[La respuesta para el oral](#oral-liskov) sigue ese orden.

### Cohesión y acoplamiento

- Definición de cada una y **todos los tipos**, con ejemplos. Pidieron en detalle la secuencial, la de comunicación y la funcional.
- **Cómo se mide** la cohesión y qué **factores** influyen en el acoplamiento.
- Acoplamiento por **entorno común**.
- **¿Existen en objetos?** Sí. Tené un ejemplo listo: un `Pedido` que calcula su total es cohesivo; si además se imprime y se guarda en la base, deja de serlo.

[Para el oral](#oral-cohesion-y-acoplamiento), [teoría del programa](../teoria/3.3-solid-y-grasp.md#cohesion-y-acoplamiento) y [los factores y niveles del diseño estructurado](diseno-estructurado.md#acoplamiento). Para practicar con casos: [quince módulos](../guias/cohesion-y-acoplamiento.md#cohesion-1-quince-modulos) y [cuatro llamadas](../guias/cohesion-y-acoplamiento.md#acoplamiento-6-cuatro-llamadas).

### Máquina de estados

«Siempre toma.» Concepto, estado, evento, transición; **qué modela**, **cuándo conviene** y **a qué categoría de modelos pertenece**: es dinámica, o de comportamiento. También preguntó por los **estados inaccesibles**, con el ejemplo de un ascensor en el último piso.

[Para el oral](#oral-maquina-de-estados) y [teoría](../teoria/3.2c-maquina-de-estados-y-actividades.md).

### Preguntas sueltas

| Pregunta | Respuesta corta | Más |
|:---|:---|:---|
| ¿Cómo implementás la persistencia de los objetos? | Con un **ORM**: traduce entre objetos y tablas. *Hibernate* es un ejemplo | [5.1](../teoria/5.1-proceso-unificado.md#otros-artefactos) |
| ¿Qué es la responsabilidad de un objeto? | Lo que **sabe** y lo que **hace** | [Oral](#oral-responsabilidades) |
| ¿Qué diferencia hay entre enlace y asociación? | La asociación es entre **clases**, en diseño. El enlace es su instancia entre **objetos**, en ejecución | [3.2](../teoria/3.2a-uml-y-vista-estatica.md#asociacion) |
| ¿Para qué sirven los subsistemas y cómo se dividen? | Para partir el sistema en piezas con **especificación y realización separadas**. En **horizontal**, por capas, o en **vertical**, por funcionalidad | [Oral](#oral-subsistemas) |
| ¿Cómo se capturan los requisitos? | Cuatro pasos, cada uno con su artefacto | [Oral](#oral-captura-de-requisitos) |
| ¿Modelo del negocio o del dominio? | El del **negocio** describe procesos; el del **dominio**, los conceptos y sus relaciones | [5.1](../teoria/5.1-proceso-unificado.md#requisitos) |
| ¿Qué tipos de prueba hay? | **Unidad**, **integración** y **sistema** | [7](../teoria/7-calidad-y-seguridad.md#ejecutando-las-pruebas) |
| ¿Cómo se pasa del modelo de tareas al de programas? | Para **cada tarea** se desarrolla un modelo de programa | [Fuera del programa](diseno-estructurado.md#los-modelos-del-sistema) |
| ¿Para qué sirve el análisis de transformación y cuál es su idea principal? | Para obtener estructuras **balanceadas**. La idea es **aislar las transformaciones centrales** | [Fuera del programa](diseno-estructurado.md#analisis-de-transformacion) |

## Relatos de 2017 a 2022

Siguen la numeración de [Cómo es el final](../00-como-es-el-final.md#finales-anteriores), que tiene del 1 al 7.

> **Relato 8.** Liskov: definición, relación con el polimorfismo y ejemplos. Cohesión: definición, tipos, y con detalle la secuencial, la de comunicación y la funcional. Morfología de sistemas, con la justificación de amplitud y profundidad. Disciplina de diseño: actividades, trabajadores y artefactos. Los nueve pasos, todos, con ejemplos.

> **Relato 9.** Disciplina de diseño completa, desde la introducción. Los nueve pasos. Cohesión: qué es, los tipos «explicado y con ejemplos», cómo se mide. Cómo implementar la persistencia de objetos.

> **Relato 10.** Proceso Unificado: qué es y cómo se componen los ciclos. Cuánto dura una fase. Si crece el proyecto, qué crece. Por qué es iterativo, guiado por casos de uso y basado en la arquitectura. Máquina de estados.

> **Relato 11.** «Me pidió que saque una hoja y haga un cuadro sintético, un machete para mí, del proceso unificado.» Qué es, principios, ciclo de vida, diferencia con cascada, artefactos con que termina la elaboración. Después, acoplamiento y acoplamiento por entorno común.

> **Relato 12.** Modelo de implementación, a todos los de esa mesa. Cómo se pasa del modelo de tareas al de programas. Cohesión con **todos** los niveles o, a quienes no les tocó, acoplamiento con sus factores y tipos. Análisis de transacción y de transformación, con esquema. Liskov: «si no se lo decías sin que te pregunte, te lo preguntaba».

> **Relato 13.** Liskov, con lo mismo de siempre. Después, la disciplina de diseño: trabajadores, responsable de cada artefacto y flujo de trabajo.

> **Relato 14**, septiembre de 2022. Liskov: definición, para qué sirve, tipo de lenguaje y ejemplo en pseudocódigo. Disciplina de **análisis**: objetivo, trabajadores, artefactos, actividades y flujo de trabajo. Los nueve pasos.

> **Relato 15**, octubre de 2022. Liskov: definición, para qué sirve, ejemplo en código y el diagrama de clases de ese ejemplo. Disciplina de diseño: artefactos, actividades, flujo de trabajo y trabajadores, con el cuadro completo. «Después de toda mi explicación, preguntó específicamente por diseño de un caso de uso: lo principal que se hace ahí es la colaboración.» Siguió con subsistemas: qué son y los tipos que existen. Los nueve pasos: «solamente nombrarlos estaba bien».

El modelo de tareas, la morfología y los análisis de transformación y de transacción son de [diseño estructurado](diseno-estructurado.md), que **no está** en el programa 2026.

## Finales teóricos escritos

Tres que se conservan. Marcá lo que ya sepas contestar en voz alta.

### Noviembre de 2019

- [ ] Cohesión: todo lo que sepas. [Oral](#oral-cohesion-y-acoplamiento)
- [ ] Los nueve pasos para derivar clases de un caso de uso. [Guía](../practico/guia.md#los-nueve-pasos-de-la-realizacion)
- [ ] Liskov: qué es y qué concepto de la orientación a objetos permite implementar. [Oral](#oral-liskov)
- [ ] Realización de un caso de uso: qué es, cómo se compone, en qué disciplina y flujo de trabajo. [Oral](#oral-realizacion-de-caso-de-uso)
- [ ] Principios del diseño estructurado que permiten la mantenibilidad. [Fuera del programa](diseno-estructurado.md#que-es)

### 4 de marzo de 2009

Original: [las hojas del examen](../../material/examenes/teoria-modelos-viejos.pdf#page=15).

- [ ] Principios del diseño estructurado. [Fuera del programa](diseno-estructurado.md#que-es)
- [ ] Brecha semántica (*gap*) y cómo la reduce el diseño estructurado. [Fuera del programa](diseno-estructurado.md#la-brecha-semantica)
- [ ] Fase, iteración, disciplina y dirigido por casos de uso. [Oral](#oral-puds)
- [ ] Liskov y su relación con el polimorfismo. [Oral](#oral-liskov)
- [ ] Factores que influyen en el acoplamiento. [Fuera del programa](diseno-estructurado.md#acoplamiento)
- [ ] Cohesión y su relación con el acoplamiento. [Oral](#oral-cohesion-y-acoplamiento)
- [ ] Beneficios del desarrollo iterativo e incremental. [5.1](../teoria/5.1-proceso-unificado.md#iterativo-e-incremental)
- [ ] ¿Qué modela la máquina de estados? ¿Cuándo debe utilizarse? ¿A qué categoría de modelos pertenece? [Oral](#oral-maquina-de-estados)
- [ ] Objeto, responsabilidad y colaboración, y la relación entre ellos. [Oral](#oral-responsabilidades)
- [ ] Restricciones del modelo entidad-relación. *Es de Bases de Datos*

La misma hoja trae **«otro final»**, de opción múltiple: qué es el diagrama de transición de estados, qué es el polimorfismo, qué es la herencia y por qué puede ser reemplazado un objeto de una clase. Son las cuatro primeras preguntas del [modelo de tercer parcial](#examen-mc-3p), con sus opciones.

### Febrero de 2009

Original: [la hoja del examen](../../material/examenes/teoria-modelos-viejos.pdf#page=14).

- [ ] Enunciar y explicar los principios del diseño estructurado. [Fuera del programa](diseno-estructurado.md#que-es)
- [ ] Qué es la brecha semántica y cómo el diseño estructurado ayuda a reducirla. [Fuera del programa](diseno-estructurado.md#la-brecha-semantica)
- [ ] Factores que inciden en el acoplamiento. [Fuera del programa](diseno-estructurado.md#acoplamiento)
- [ ] Relación entre acoplamiento y cohesión. [Oral](#oral-cohesion-y-acoplamiento)
- [ ] Enumerar y explicar las restricciones del modelo entidad-relación. *Es de Bases de Datos*
- [ ] Objeto, responsabilidad, colaboración y las relaciones entre ellos. [Oral](#oral-responsabilidades)
- [ ] Ley de sustitución de Liskov y relación con el polimorfismo. [Oral](#oral-liskov)
- [ ] Qué modela la máquina de estados, cuándo se usa y a qué categoría de modelos pertenece. [Oral](#oral-maquina-de-estados)
- [ ] Qué es el desarrollo iterativo e incremental. Beneficios. [5.1](../teoria/5.1-proceso-unificado.md#iterativo-e-incremental)
- [ ] Fase, iteración, disciplina y conducido por casos de uso. [Oral](#oral-puds)

## La lista de temas que circulaba

Un [«preguntero» compartido](../../material/apuntes/preguntero-de-teoria.pdf) ordenaba el oral en 26 temas. Los que **siguen en el programa**:

| Tema | Qué pedía | Dónde está |
|:---|:---|:---|
| Orientación a objetos | Beneficios, los tres métodos para comprender el mundo, qué es un sistema orientado a objetos, objeto, clase, mensaje, responsabilidad y colaboración | [3.1](../teoria/3.1-orientacion-a-objetos.md) |
| Principios | Abstracción, encapsulamiento, herencia y polimorfismo | [Oral](#oral-principios-poo) |
| Estereotipos | Interfaz, entidad y control | [Oral](#oral-frontera-control-entidad) |
| Nueve pasos | En qué disciplina se hacen y qué nombre tiene la actividad | [Oral](#oral-realizacion-de-caso-de-uso) |
| UML | Visión general y vistas: estática, casos de uso, estados, actividades, interacción | [Oral](#oral-uml) |
| Proceso Unificado | Tres características, fases, hitos y disciplinas | [Oral](#oral-puds) |
| Las cinco disciplinas | Objetivo, flujo, trabajadores, artefactos y actividades de cada una | [5.1](../teoria/5.1-proceso-unificado.md#flujos-de-trabajo-trabajadores-actividades-y-artefactos) |
| Acoplamiento y cohesión | Definición, factores, niveles, medición | [Oral](#oral-cohesion-y-acoplamiento) |

Los que **ya no están**: objetivos, principios y estrategias del diseño estructurado; módulo e interfaz; morfología; análisis de transformación y de transacción. El propio preguntero marcaba los dos últimos como «tema viejo». Están en [diseño estructurado](diseno-estructurado.md).

Quien fue auxiliar en 2020 ordenaba lo práctico así: primero la **realización de casos de uso**, clases y secuencia, «lo que más vale»; después navegación entre pantallas y diagrama de estados; después Warnier; cohesión y acoplamiento; y patrones.

*Fuentes: «Práctica para final 2022», «Preguntero de teoría con respuestas» y «Respuestas al ranking de preguntas», del material que comparten los estudiantes; fotos de los finales de 2009 y de «Temas que pide en el final oral».*
