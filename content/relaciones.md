---
title: "Relaciones entre temas"
subtitle: "Lo que más se pregunta en el oral"
---

> [!IMPORTANT] Por qué esta página es la más importante
> En los relatos del oral casi siempre hay un «**¿cómo se relaciona…?**». Cada unidad por separado no te lo enseña. Acá está cada relación en **una frase para decir** y lo que hay detrás.

![Mapa de relaciones entre los temas](../assets/diagramas/mapa-relaciones.svg)

*En gris, los temas que aparecieron en los relatos del oral.*

## Las que ya preguntaron

### State, la máquina de estados y la vista estática

> «La **máquina de estados** muestra **cómo** cambia de comportamiento un objeto. El patrón **State** es la forma de **implementarla**: cada estado pasa a ser una clase. En la **vista estática** eso se ve como una **asociación** del contexto hacia un estado abstracto y una **generalización** de ese estado hacia los concretos.»

| En la máquina de estados | En el patrón State |
|:---|:---|
| Cada estado | Una subclase de `Estado` |
| Cada evento | Una operación de `Estado` |
| Una transición | El contexto cambia su objeto estado |
| El objeto modelado | La clase `Contexto` |

**Y con SOLID:** agregar un estado es agregar una clase, sin tocar las otras: **abierto/cerrado**. El contexto depende de la abstracción `Estado`: **inversión de dependencias**. Cada estado tiene una sola razón de cambio: **responsabilidad única**.

*Seguí en: [patrones](teoria/6.1-patrones-de-diseno.md) y [máquina de estados](teoria/3.2c-maquina-de-estados-y-actividades.md).*

### GRASP y los patrones GoF

> «Los dos hablan de **asignar responsabilidades**. GRASP da los **principios**: a quién le toca cada cosa y por qué. GoF da **soluciones concretas** a problemas que se repiten. Un patrón GoF se puede explicar con los GRASP que aplica.»

| Patrón GoF | GRASP que lo explican |
|:---|:---|
| **Strategy, State** | Polimorfismo, Variaciones protegidas |
| **Factory Method, Abstract Factory** | Creador (lo amplían), Fabricación pura, Bajo acoplamiento |
| **Adapter** | Indirección, Polimorfismo, Variaciones protegidas |
| **Facade** | Indirección, Variaciones protegidas |
| **Observer** | Bajo acoplamiento, Variaciones protegidas, Polimorfismo |
| **Composite** | Polimorfismo |

**¿Para qué sirven?** Para la **mantenibilidad**: que cambiar algo cueste poco. **No** para la eficiencia; a veces agregan objetos y llamadas. Es una repregunta conocida.

*Seguí en: [SOLID y GRASP](teoria/3.3-solid-y-grasp.md).*

### Arquitectura y Proceso Unificado

> «El PUDS está **centrado en la arquitectura**. Los casos de uso dicen **qué** tiene que hacer el sistema, la **función**; la arquitectura le da la **forma**. Se desarrollan **juntos**: los casos de uso más importantes guían la arquitectura, y la arquitectura condiciona qué casos se pueden hacer. La **línea base** de la arquitectura se logra al final de la **elaboración**, y se describe con **vistas** de cada modelo.»

- La **descripción de la arquitectura** tiene una vista de cada modelo: casos de uso, análisis, diseño, despliegue e implementación.
- Se hace con los casos de uso **críticos**, que son una parte chica del total.

*Seguí en: [PUDS](teoria/5.1-proceso-unificado.md) y [arquitectura](teoria/4.1-arquitectura-de-software.md).*

### PUDS y el examen práctico

> «En el práctico hago una **iteración en chico**. El diagrama y la descripción son **requisitos**. Las tarjetas CRC son **análisis**. El diagrama de clases y el de secuencia son la **realización del caso de uso en el diseño**, y la máquina de estados detalla **una** de esas clases. Todo sale del caso de uso: eso es estar **dirigido por casos de uso**.»

*Seguí en: [PUDS y el examen práctico](teoria/5.1-proceso-unificado.md).*

### Clase de análisis y clase de diseño

> «La de **análisis** es conceptual: dice **qué** responsabilidades hay, sin tecnología, y es de tres tipos: frontera, control y entidad. La de **diseño** es el plano del código: atributos con tipo, operaciones con parámetros y visibilidad, en el lenguaje elegido. Una clase de análisis puede terminar en **varias** de diseño.»

*Seguí en: [PUDS](teoria/5.1-proceso-unificado.md).*

### Factory Method y Abstract Factory

> «**Factory Method** es **un método** que las subclases redefinen para decidir **qué producto** crear: usa **herencia**. **Abstract Factory** es **un objeto** que crea **familias** de productos que van juntos: usa **composición**. Una fábrica abstracta suele estar hecha con varios Factory Method.»

*Seguí en: [patrones](teoria/6.1-patrones-de-diseno.md).*

### De los principios de POO a SOLID y a los patrones

> «Los **principios de POO** son las herramientas del lenguaje: abstracción, encapsulamiento, herencia, polimorfismo. **SOLID** dice cómo usarlas **bien**. Los **patrones** son ejemplos probados de haberlas usado bien.»

| POO | Permite cumplir | Se ve en |
|:---|:---|:---|
| **Polimorfismo** | Abierto/cerrado | Strategy, State |
| **Abstracción** | Inversión de dependencias | Abstract Factory, Observer |
| **Encapsulamiento** | Responsabilidad única | Facade |
| **Herencia**, bien usada | Sustitución de Liskov | Composite, Factory Method |

## Las que pueden preguntarte

### Clase abstracta e interfaz

> «La **clase abstracta** dice **qué es** algo y puede traer comportamiento hecho. La **interfaz** dice **qué sabe hacer** y solo define el contrato. Se hereda de una clase abstracta; se pueden realizar **varias** interfaces.»

*Seguí en: [vista estática](teoria/3.2a-uml-y-vista-estatica.md).*

### Usabilidad, experiencia de usuario y calidad

> «La **usabilidad** es que se pueda usar con eficacia, eficiencia y satisfacción. La **experiencia de usuario** la incluye y suma lo que la persona siente antes, durante y después. Las dos son parte de la **calidad**, y en **arquitectura** la usabilidad es un atributo de calidad que se logra con tácticas, como *deshacer* o *cancelar*.»

*Seguí en: [interfaces](teoria/2.2-interfaces-graficas.md), [UX](teoria/2.3-web-y-ux.md) y [calidad](teoria/7-calidad-y-seguridad.md).*

### Cohesión y acoplamiento, en todos los niveles

La misma idea aparece con distinto tamaño. Es una respuesta que impresiona:

| Nivel | Alta cohesión | Bajo acoplamiento |
|:---|:---|:---|
| **Módulo** (de ahí viene la idea) | Hace una sola cosa | Pasar datos, no banderas de control |
| **Clase** (GRASP) | Una responsabilidad clara | Conocer pocas clases |
| **Capa** (arquitectura) | Cada capa, un nivel de abstracción | Solo usa la de abajo |
| **Microservicio** | Una capacidad del negocio | Base propia y comunicación por mensajes |

*Seguí en: [SOLID y GRASP](teoria/3.3-solid-y-grasp.md) y [arquitecturas distribuidas](teoria/4.2-arquitecturas-distribuidas.md).*

### Casos de uso y pruebas

> «Del **caso de uso** salen las pruebas de caja **negra**: se verifica el resultado visible, sin mirar adentro. De la **realización** del caso de uso en el diseño salen las de caja **blanca**: se verifica la interacción entre los componentes.»

Cuidado: un cuestionario de 2024 dio por correcta la versión contraria. Está explicado en [discrepancias](discrepancias.md).

### XP, diseño simple y patrones

> «XP no hace un gran diseño al principio: busca el **diseño más simple** y lo mejora con **refactorización**. Los patrones aparecen como **destino** de esa refactorización, no como punto de partida.»

*Seguí en: [agilidad y XP](teoria/5.2-agilidad-y-xp.md).*

### Seguridad y arquitectura

> «La seguridad es un **atributo de calidad** de la arquitectura. No se agrega al final: se diseña con **tácticas** para detectar, resistir, reaccionar y recuperarse de los ataques.»

*Seguí en: [calidad y seguridad](teoria/7-calidad-y-seguridad.md).*

*Fuentes: relatos del oral en [los apuntes de Deni](../material/deni/presentacion.pdf), p. 1-2; Larman c. 17 y 25 (relación entre GRASP y GoF); Gamma et al.; Jacobson c. 1, 3, 4, 8 y 9; Bass c. 11 y 13.*
