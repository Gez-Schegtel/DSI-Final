---
title: "Cómo es el final"
subtitle: "Diseño de Sistemas de Información, UTN FRRe"
---

> [!IMPORTANT] En cinco líneas
> - Son **dos partes**: un **práctico** escrito y un **teórico oral** con Germán Gaona.
> - En el práctico te dan un escenario y llevás **un** caso de uso hasta el diseño. El último, de **octubre de 2026**, pidió además una **máquina de estados** en lugar de la página web.
> - En el oral hay que **hablar**, **dibujar** y **relacionar** temas de unidades distintas.
> - Lo que más se repite: **patrones**, **PUDS**, **máquina de estados**, **usabilidad**, **GRASP** y la **realización de un caso de uso**.
> - Leer no alcanza: practicá **en voz alta** y con **lápiz y papel**.

## El práctico

Hay **doce finales** de 2014 a 2026, todos resueltos. El corazón es siempre el mismo: casos de uso, descripción, clases y secuencia de **un** caso de uso. Lo que cambia es el resto y cuánto vale:

| Qué piden | Octubre de 2026 | 2021 y 2022 | Abril de 2023 |
|:---|:---:|:---:|:---:|
| Diagrama de casos de uso | 16 | 10 a 12 | 15 |
| Descripción de un caso de uso | 12, solo el camino estándar | 14, con dos alternativos | 15, con dos alternativos |
| Tarjetas CRC, sin el CTRL ni la interfaz | 12, las que intervienen | 12, tres | No pidieron |
| Diagrama de clases con atributos y operaciones | 24 | 20 | 25 |
| Diagrama de secuencia del camino estándar | 18 | 28 a 30 | 30 |
| **Máquina de estados** | **18** | No pidieron | No pidieron |
| Una página web, una pantalla o un informe | No pidieron | 12 a 16 | 15, con Warnier |

La [parte práctica de 2026](practico/nodocircular.md), que se tomó un día después, tampoco pidió pantallas: dio la descripción ya escrita y pidió **pseudocódigo** y un **patrón** justificado.

> [!TIP] Qué conviene preparar
> Primero lo que está en **todos**: casos de uso, descripción, clases y secuencia. Después, la **máquina de estados**, que salió en el más nuevo y también se pregunta en el oral. La página web y el informe se tomaron en casi todos los anteriores, así que hacé al menos uno de cada uno.

Los de 2014 traen otro último punto: escribir un **Singleton** o analizar la complejidad de una interfaz. El archivo se entregaba en Moodle, en **un PDF**; el de abril de 2023 fue en papel.

Por dónde seguir:

1. La [guía del práctico](practico/guia.md), con el método paso por paso.
2. [Glam Eventos](practico/glam-eventos.md), [GrowStronger](practico/growstronger.md) y [Bicicletas](practico/bicicletas.md), que es el más nuevo. En papel y **antes** de mirar la solución.
3. [Por qué bajaron puntos](examenes/que-descuentan.md): las correcciones reales de la cátedra.
4. Los demás finales y los **doce parciales** con la misma estructura, en [Exámenes](#examenes).

## El oral

### Finales de 2026

Esto contaron quienes rindieron. Los relatos están en [los apuntes de Deni](../material/deni/presentacion.pdf), junto a dos fechas de mesa: 18/02/2026 y 24/02/2026.

> **Relato 1.** «Me dio a elegir un tema y elegí patrones GRASP y los normales (GoF). De ahí pidió los principios de POO, me hizo relacionar el patrón State con las relaciones de la vista estática y uno de los principios SOLID. Me preguntó para qué servían los GRASP y es para **mantenibilidad** y no para eficiencia.»

> **Relato 2.** «Relacionar PUDS con lo que hacés en el examen práctico. Máquina de estados: explicar y decir cuándo es relevante hacerla. Patrones: qué son, dibujar uno cualquiera y explicarlo. Usabilidad.»

> **Relato 3.** «Primero le hablé de máquina de estados, que le haga un dibujo. Quería que le diga **cuándo me conviene** modelarla. Después, patrones: la definición, la clasificación, Factory Method con el dibujo, en qué se diferencia de Abstract Factory. Cómo relacionar los GRASP con los patrones. Arquitectura: cómo se representa, vistas. Después, cómo se relaciona la arquitectura con el Proceso Unificado.»

> **Relato 4.** «Diferencia entre clase de análisis y clase de diseño, explicar el patrón Composite con el dibujo, explicar usabilidad.»

### Finales anteriores

En un preguntero compartido hay otros tres relatos, de un programa anterior, que incluía diseño estructurado. Solo el 5 tiene fecha: **agosto de 2022**. Lo que contaron y **sigue en el programa**:

- **Relato 5.** La primera pregunta fue **sustitución de Liskov**: definición, qué permite, en qué lenguajes importa, un ejemplo en pseudocódigo y el diagrama. «Ese tema es el filtrador.» Después, **qué es la realización de un caso de uso y cómo se forma**, todo el ciclo de vida del Proceso Unificado con repreguntas, y cohesión y acoplamiento.
- **Relato 6.** Opción múltiple y verdadero o falso. **Los nueve pasos** para llegar de los casos de uso a los objetos. Fases, objetivos e hitos. La disciplina de diseño.
- **Relato 7**, «lo que siempre toma»: todo el Proceso Unificado, en general; de UML, vista estática, casos de uso, actividades, interacción y «**máquina de estados siempre toma**»; los **nueve pasos**.

Ahí al Proceso Unificado lo llaman **RUP**. Para el final, las fases y las tres características son las mismas.

Hay **ocho relatos más** y tres finales teóricos escritos, de 2009 a 2022, en [Qué tomaron en los orales](examenes/orales.md).

### Qué se repite

| Tema | 2026 (de 4) | Antes (de 3) | Dónde estudiarlo |
|:---|:---:|:---:|:---|
| **Patrones GoF**, con dibujo | 4 | — | [6.1](teoria/6.1-patrones-de-diseno.md) |
| **PUDS**: fases, características, relación con el práctico y la arquitectura | 2 | 3 | [5.1](teoria/5.1-proceso-unificado.md) |
| **Máquina de estados** | 2 | 1 | [3.2, parte 3](teoria/3.2c-maquina-de-estados-y-actividades.md) |
| **Usabilidad** | 2 | — | [2.2](teoria/2.2-interfaces-graficas.md) |
| **GRASP** y su relación con los patrones | 2 | — | [3.3](teoria/3.3-solid-y-grasp.md#grasp) |
| **Realización de un caso de uso** y los nueve pasos | — | 3 | [Guía](practico/guia.md#los-nueve-pasos-de-la-realizacion) y [5.1](teoria/5.1-proceso-unificado.md#que-es-la-realizacion-de-un-caso-de-uso) |
| Clase de análisis y clase de diseño | 1 | — | [5.1](teoria/5.1-proceso-unificado.md#clase-de-analisis-y-clase-de-diseno) |
| Vista estática y sus relaciones | 1 | 1 | [3.2, parte 1](teoria/3.2a-uml-y-vista-estatica.md) |
| Arquitectura y vistas | 1 | — | [4.1](teoria/4.1-arquitectura-de-software.md) |
| Principios de POO y SOLID; **Liskov** aparte | 1 | 1 | [3.1](teoria/3.1-orientacion-a-objetos.md) y [3.3](teoria/3.3-solid-y-grasp.md#l-sustitucion-de-liskov-lsp) |
| Cohesión y acoplamiento | — | 2 | [3.3](teoria/3.3-solid-y-grasp.md#cohesion-y-acoplamiento) |

Son **siete** relatos: sirven para ordenar prioridades, no para descartar temas. Pesan más los de 2026. Los otros seis repiten lo mismo: PUDS, nueve pasos, Liskov y cohesión.

> [!TIP] Por qué los nueve pasos importan
> Están en la guía de trabajos prácticos **5**, que en 2026 firma **Germán Gaona**, el mismo que toma el oral.

### Preparate un tema para elegir

Un relato dice que si **vos** elegís el tema te preguntan «lo justo y necesario», y otro que si te fue bien en el práctico el tema lo elige **él**. No hay forma de saber cuál te toca. Entonces:

1. Llevá **un tema fuerte**, que puedas sostener diez minutos sin ayuda.
2. Que sea uno que se conecte con otros. **Patrones + GRASP** es buena opción: es lo más preguntado y abre a POO, SOLID, vista estática y máquina de estados.
3. Tené **mínimo sólido** en todo lo demás: el recuadro «Lo que no podés no saber» de cada unidad.

### Cómo contestar

1. **Definición** en una o dos frases.
2. **Para qué sirve** o qué problema resuelve.
3. **Dibujo**, mientras lo explicás.
4. **Ejemplo** propio, corto.
5. **Relación** con otro tema: es lo que te pueden pedir y suma si lo hacés antes.

> [!TIP] Si no sabés algo
> Decí lo que sí sabés y desde ahí razoná. «No me acuerdo del nombre, pero el problema es este y lo resolvería así» muestra más que el silencio.

## Lo que falta saber

No está en ninguna de las fuentes. Preguntalo en la cátedra:

- **Cuánto dura** el práctico y qué **herramientas** o materiales permiten. Para tener una idea: el parcial práctico de 2021, que era parecido, se hacía a mano y duraba **dos horas**.
- Si hay que **aprobar** el práctico para pasar al oral, y con cuánto. En la escala de 2023, el **6** (de 60 a 69 puntos) es «Aprobado».

*Fuentes: [presentación de los apuntes de Deni](../material/deni/presentacion.pdf), que aprobó este final en el verano de 2026, p. 1-3; finales prácticos de 2014 a 2026 y «Preguntero de teoría» (Bonus tracks); programa 2026.*
