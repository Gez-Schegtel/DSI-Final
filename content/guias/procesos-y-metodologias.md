---
title: "Guía de estudio: procesos, modelos y metodologías"
corto: "Procesos y metodologías"
subtitle: "Las nueve preguntas de la guía 2026, contestadas"
---

> [!IMPORTANT] Cómo usarla
> - Es la guía de investigación que la cátedra dio en 2026 para la primera unidad: nueve preguntas para contestar con la bibliografía.
> - Decí cada respuesta **en voz alta** antes de abrirla. Sirve para el oral tanto como para el cuestionario 01.
> - Acá está lo justo para contestar. La explicación completa está en [Metodologías de desarrollo](../teoria/1.1-metodologias.md).
> - Las respuestas son **propias**, armadas con los textos que recomienda la guía.

Para resolver sin ver las respuestas, bajá el original: [guía de estudio, en PDF](../../material/2026/guia-de-estudio-procesos-y-metodologias.pdf).

La misma guía avisa que los autores no coinciden en todo: «existen distintos matices en la interpretación de conceptos fundamentales de la disciplina». Por eso conviene decir **de quién** es cada definición.

## 1. ¿Qué es un proceso?

### Resolución

Un **conjunto de actividades interrelacionadas que transforman entradas en salidas**. Es la definición de la norma ISO/IEC 12207. Pfleeger agrega lo que usa y lo que lo limita: **recursos** y **restricciones**.

Pressman lo define por sus partes, de la más grande a la más chica:

| Parte | Qué es | Ejemplo |
|:---|:---|:---|
| **Actividad** | Persigue un objetivo amplio. Está en cualquier proyecto | Comunicarse con los interesados |
| **Acción** | Reúne las tareas que dan un producto importante | Diseño arquitectónico |
| **Tarea** | Un objetivo chico y bien definido, con un resultado concreto | Hacer una prueba unitaria |

> [!TIP] El ejemplo de Pfleeger
> Hacer una torta: entran ingredientes, hay un orden, hacen falta un horno y tiempo, y sale una torta. Si el proceso está escrito, otra persona puede **repetirlo**. Eso separa a la ingeniería de la artesanía.

## 2. El proceso de software y el proceso de desarrollo

¿Qué es un proceso de software, existe diferencia con un proceso de desarrollo de SW?

### Resolución

**Proceso de software**: las actividades necesarias para convertir lo que alguien necesita en un producto de software **y mantenerlo en uso**. Sommerville las resume en cuatro: especificación, desarrollo, validación y **evolución**.

**Sí, hay diferencia: uno contiene al otro.**

| | Proceso de software | Proceso de desarrollo |
|:---|:---|:---|
| **Qué abarca** | Todo lo que le pasa al software: comprarlo, proveerlo, desarrollarlo, operarlo y mantenerlo | Solo construirlo |
| **En la norma 12207** | Los 17 procesos del ciclo de vida | **Uno** de los cinco principales |
| **Hasta cuándo** | Hasta que se retira | Hasta que se entrega |

> [!WARNING] No todos los separan
> Muchos libros dicen «proceso de software» y hablan solo del desarrollo. Contestá la diferencia y aclaralo.

## 3. El *process framework* de Pressman

¿A qué se refiere Pressman con el Process framework? ¿Cuál es la organización que presenta? ¿Cuáles son las actividades que incluye y de qué se trata cada una?

### Resolución

**Qué es.** El **marco de trabajo** del proceso: la base sobre la que se arma uno completo. Identifica un número chico de actividades que sirven para **cualquier** proyecto de software, sin importar su tamaño ni su complejidad.

**Cómo se organiza**

![Marco de trabajo del proceso según Pressman: actividades paraguas, cinco actividades, acciones y conjuntos de tareas](../../assets/diagramas/proc-marco.svg)

Cada **actividad** tiene **acciones**, y cada acción se define con un **conjunto de tareas**: qué hay que hacer, qué productos salen, dónde se controla la calidad y con qué hitos se mide el avance.

**Las cinco actividades**

| Actividad | De qué se trata |
|:---|:---|
| **Comunicación** | Hablar con el cliente y los demás interesados para entender sus objetivos y reunir los requisitos |
| **Planificación** | Armar el «mapa» del proyecto: tareas, riesgos, recursos, productos y cronograma |
| **Modelado** | Hacer modelos para entender los requisitos, y el diseño que los va a cumplir |
| **Construcción** | Generar el código **y probarlo** |
| **Despliegue** | Entregar el software, entero o una parte, para que el cliente lo evalúe y opine |

**Las actividades paraguas** acompañan todo el proyecto: seguimiento y control, gestión del riesgo, aseguramiento de la calidad, revisiones técnicas, medición, gestión de la configuración, gestión de la reutilización, y preparación de los productos de trabajo.

**El orden no lo da el marco**: lo da el **flujo del proceso**. Las cinco actividades son siempre las mismas y cambia cómo se recorren.

| Flujo | Cómo se recorren |
|:---|:---|
| **Lineal** | Una después de la otra |
| **Iterativo** | Se repite una o varias antes de pasar a la siguiente |
| **Evolutivo** | En círculo: cada vuelta deja una versión más completa |
| **Paralelo** | Varias a la vez: se modela una parte mientras se construye otra |

El Proceso Unificado también se presenta como un *process framework*. Está en [su página](../teoria/5.1-proceso-unificado.md#metodologia-o-process-framework).

## 4. Ciclo de vida del software y ciclo de vida de desarrollo

¿Cuál es la diferencia entre el ciclo de vida del software y el ciclo de vida de desarrollo de software?

### Resolución

| | Ciclo de vida del software | Ciclo de vida de desarrollo |
|:---|:---|:---|
| **Empieza** | Cuando se **concibe** el producto | Cuando se **decide desarrollarlo** |
| **Termina** | Cuando **deja de usarse** | Cuando se **entrega** |
| **Fases** | Requisitos, diseño, implementación, pruebas, instalación, **operación y mantenimiento** y, a veces, **retirada** | Requisitos, diseño, implementación, pruebas y, a veces, instalación |

El de desarrollo es **una parte** del otro. En una frase: uno termina con la entrega; el otro, cuando ya nadie lo usa.

## 5. ¿Qué es un modelo de proceso?

¿Qué es un modelo de proceso de software (o modelo de ciclo de vida de desarrollo de software)?

### Resolución

Una **representación simplificada** de un proceso de software, vista desde una perspectiva (Sommerville). Dice **qué** actividades hay y **cómo se recorren**. No dice con qué técnicas hacerlas: eso lo pone la metodología.

Pressman llama **prescriptivos**, o tradicionales, a los que fijan de antemano los elementos y un flujo de trabajo predecible. Todos pueden contener las cinco actividades del marco. Cambian el **énfasis** y el **flujo**.

**Para qué sirve escribirlo**, según Pfleeger: para que todo el equipo entienda lo mismo, para encontrar lo que falta, lo que sobra y lo que se contradice, y para saber dónde hay que adaptarlo.

## 6. Los cuatro modelos y sus autores

Considerando los modelos en cascada, de prototipos, en espiral e iterativo e incremental; investigue: quiénes fueron sus autores, cuando fueron propuestos, artículos de referencia si están disponibles. Cuáles son sus características principales, diagrama que lo representa, en qué situaciones se puede aplicar, ventajas y desventajas.

### Resolución

**Quién, cuándo y dónde**

| Modelo | Autores y fecha | Artículo de referencia |
|:---|:---|:---|
| **Cascada** | Winston **Royce**, 1970 | «Managing the Development of Large Software Systems», *IEEE WESCON* |
| **Prototipos** | No tiene un autor único. **Brooks** lo recomienda en 1975: «planeá tirar uno». **Gomaa y Scott** (1981) y **Naumann y Jenkins** (1982) lo describen como forma de trabajo | «Prototyping as a Tool in the Specification of User Requirements», *ICSE* 1981. «Prototyping: The New Paradigm for Systems Development», *MIS Quarterly* 6(3) |
| **Espiral** | Barry **Boehm**, 1986. La versión que se cita es la de 1988 | «A Spiral Model of Software Development and Enhancement», *Computer* 21(5) |
| **Iterativo e incremental** | Tampoco tiene un autor único: hay proyectos desde mediados de los años 50. **Basili y Turner** lo describen en 1975 | «Iterative Enhancement: A Practical Technique for Software Development», *IEEE Transactions on Software Engineering* 1(4). La historia está en Larman y Basili, *Computer* 36(6), 2003 |

> [!TIP] Dos datos que suman sobre la cascada
> - Royce **no usó esa palabra**. Aparece después, en un artículo de Bell y Thayer de 1976.
> - Tampoco defendía hacerlo de una sola pasada: decía que era **riesgoso**, dibujó vueltas atrás y recomendó hacerlo dos veces.

**Cómo es cada uno**

| Modelo | Características | Conviene cuando | Ventajas | Desventajas |
|:---|:---|:---|:---|:---|
| **Cascada** | Secuencial: una etapa termina antes de que empiece la otra | Los requisitos se conocen bien y no van a cambiar | Simple; fácil de planificar y documentar | El cliente ve algo recién al final; los errores aparecen tarde |
| **Prototipos** | Se construye rápido una parte, se muestra y se corrige | No está claro qué se quiere, sobre todo en la **interfaz** | Aclara los requisitos; el cliente participa desde el principio | Se confunde con el sistema terminado; quedan decisiones apuradas |
| **Espiral** | Evolutivo y **guiado por el riesgo**: en cada vuelta se lo evalúa antes de seguir | El sistema es grande, crítico o con mucha incertidumbre | Los riesgos se atacan temprano; sirve durante toda la vida del software | Exige saber evaluar riesgos; es caro para un proyecto chico |
| **Iterativo e incremental** | Entregas sucesivas: cada una **agrega** algo y **mejora** lo anterior | Los requisitos van a cambiar o hace falta algo útil pronto | Entregas tempranas; la opinión del cliente llega a tiempo | El avance cuesta de ver; sin buena arquitectura, la estructura se degrada |

**Los diagramas** están en la teoría, uno por modelo: [cascada](../teoria/1.1-metodologias.md#cascada), [prototipos](../teoria/1.1-metodologias.md#prototipos), [espiral](../teoria/1.1-metodologias.md#espiral) e [iterativo e incremental](../teoria/1.1-metodologias.md#iterativo-e-incremental). Practicá dibujarlos de memoria: la pregunta los pide.

## 7. ¿Qué son los métodos y las metodologías?

¿Qué son los métodos (o metodologías) de desarrollo de software?

### Resolución

- **Método**: indica **cómo** hacer una tarea técnica, paso por paso. *Ejemplo*: el análisis gramatical para encontrar las clases.
- **Metodología**: una **colección de métodos** organizados que cubre el desarrollo entero. Para Rumbaugh es un proceso para producir software de forma organizada, con técnicas y una notación ya definidas.

Una metodología tiene que contestar seis preguntas (Maddison, 1983):

1. ¿En qué **etapas** se divide el proyecto?
2. ¿Qué **tareas** se hacen en cada una?
3. ¿Qué **salidas** se producen, y cuándo?
4. ¿Qué **restricciones** se aplican?
5. ¿Qué **herramientas** se usan?
6. ¿Cómo se **gestiona y controla** el proyecto?

> [!WARNING] La diferencia con el ciclo de vida
> El ciclo de vida dice **qué** hay que obtener. La metodología dice, además, **cómo**. Una misma metodología puede seguir uno o varios modelos de ciclo de vida.

## 8. ¿Estructuradas u orientadas a objetos?

¿Qué diferencia hay entre las metodologías estructuradas y orientadas a objetos?

### Resolución

**La de fondo**: las estructuradas miran **por separado** los procesos y los datos. Las orientadas a objetos los **juntan** en el objeto.

| | Estructuradas | Orientadas a objetos |
|:---|:---|:---|
| **Qué es un sistema** | Funciones que transforman datos | Objetos que colaboran mandándose mensajes |
| **Cómo se divide** | De arriba hacia abajo, en funciones cada vez más chicas | Por responsabilidades, en clases |
| **Del análisis al diseño** | Por **transformación**: se cambia de modelo. Los procesos y los datos van por caminos distintos | Por **elaboración**: el mismo modelo de clases se detalla cada vez más |
| **Si cambia un dato** | Hay que revisar todas las funciones que lo usan | Queda encapsulado en su clase |
| **Con qué se modela** | Flujo de datos, entidad-relación, diagrama de estructura | UML |

## 9. Liste algunas metodologías

Liste algunas metodologías de desarrollo de software

### Resolución

| Familia | Metodologías |
|:---|:---|
| **Estructuradas, por procesos** | Análisis y diseño estructurado (Yourdon, DeMarco, Gane y Sarson), SSADM, Merise |
| **Estructuradas, por datos** | Jackson, Warnier-Orr |
| **Orientadas a objetos** | OMT (Rumbaugh), Booch, diseño guiado por responsabilidades (Wirfs-Brock), Objectory (Jacobson) y el **Proceso Unificado**, que reúne a tres de ellas |
| **Ágiles** | **XP** (Beck), Crystal, FDD, DSDM |

> [!WARNING] ¿Y Scrum?
> Es un marco para **gestionar** el trabajo. No dice cómo analizar, diseñar ni programar. Si lo nombrás, aclaralo.

*Fuentes: guía de estudio «Procesos, modelos y metodologías del ciclo de vida de desarrollo de software» (cátedra, 2026); Pressman y Maxim c. 1 y 2; García-Peñalvo et al., «Introducción a la Ingeniería del Software» (2026); UNE 71044:1999; Sommerville c. 2; Pfleeger c. 1 y 2. Las fechas y los artículos de la pregunta 6 se comprobaron en catálogos bibliográficos.*
