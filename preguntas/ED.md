---
unidad: "ED"
titulo: "Fuera del programa: diseño estructurado y bases de datos"
fuera: true
---

## [ED-01] Un módulo «Inicializar» abre los archivos, pone los contadores en cero y lee los parámetros. ¿Qué cohesión tiene?
tipo: unica
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [ ] Funcional
- [x] Temporal
- [ ] Secuencial
- [ ] De comunicación
> Lo único que une esas tareas es que se hacen en el **mismo momento**. Es el ejemplo clásico de cohesión temporal.

## [ED-02] ¿Cuál es el orden correcto de los niveles de cohesión, de peor a mejor?
tipo: unica
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [ ] Lógica, casual, temporal, secuencial, de procedimiento, de comunicación, funcional
- [x] Casual, lógica, temporal, de procedimiento, de comunicación, secuencial, funcional
- [ ] Casual, temporal, lógica, de comunicación, de procedimiento, funcional, secuencial
- [ ] Funcional, secuencial, de comunicación, de procedimiento, temporal, lógica, casual
> La que empieza por «funcional» es la misma escala, pero de **mejor a peor**. Leé bien el sentido que piden.

## [ED-03] Un módulo superior le pasa a otro una bandera que define qué rama ejecutar. ¿Qué acoplamiento es?
tipo: unica
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [ ] De datos
- [x] De control
- [ ] De entorno común
- [ ] Mínimo
> La bandera no es un dato que se procesa: **gobierna** la ejecución del otro. El orden es datos < control < híbrido.

## [ED-04] Un módulo lee un registro y pasa el resultado a la validación, dentro del mismo módulo. ¿Qué cohesión tiene?
tipo: unica
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [ ] De comunicación
- [ ] Lógica
- [x] Secuencial
- [ ] Temporal
> La **salida** de una parte es la **entrada** de la siguiente. Sería de comunicación si las dos usaran el mismo dato de entrada.

## [ED-05] ¿Qué afirmaciones sobre las heurísticas son correctas?
tipo: multiple
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [x] Un fan-in alto suele ser bueno porque evita repetir código
- [x] Todo lo afectado por una decisión debería estar subordinado al módulo que decide
- [ ] Conviene partir un módulo siempre que supere cierta cantidad de líneas
- [x] Un fan-out muy alto indica que falta delegar en niveles intermedios
> Son heurísticas y no reglas «religiosas», según el propio apunte. Partir un módulo solo por su tamaño, perdiendo su significado, no es una buena estrategia.

## [ED-06] Un sistema recibe altas, bajas y modificaciones por la misma entrada, y cada una sigue un camino distinto. ¿Qué estrategia conviene?
tipo: unica
fuente: Propia, sobre el apunte de diseño estructurado de la cátedra
- [ ] Análisis de transformación
- [x] Análisis de transacción
- [ ] Refinamiento de la interfaz
- [ ] Ligado en tiempo de ejecución
> El centro de transacción obtiene la entrada, analiza su tipo y la **despacha** al módulo que corresponde.

## [ED-07] Siempre que se divide un problema en partes menores se disminuye la complejidad
tipo: vf
examen: t2-2021#4
fuente: Cátedra, segundo parcial 2021
- [ ] Verdadero
- [x] Falso
> El **siempre** la hace falsa: también crecen las **conexiones** entre las partes. Conviene dividir mientras las partes sean relativamente independientes.

## [ED-08] Un sistema es normalmente conectado cuando no se usan variables globales
tipo: vf
examen: t2-2021#13, t2-2020#1
fuente: Cátedra, segundo parcial 2021
- [ ] Verdadero
- [x] Falso
> Es normalmente conectado cuando las conexiones pasan por la **interfaz** de cada módulo. Las variables globales son otro tema: acoplamiento de **entorno común**.

## [ED-09] Cuando analizamos la complejidad de la interfaz de un módulo evaluamos los siguientes aspectos (marque lo que corresponda)
tipo: multiple
examen: t2-2021#14
fuente: Cátedra, segundo parcial 2021
- [ ] El tiempo de ligado de la conexión
- [x] La estructura de la información
- [x] La cantidad de información
- [ ] El tipo de conexión
> Son tres: **cantidad, accesibilidad y estructura** de la información. El tipo de conexión y el momento del ligado son **otros** factores del acoplamiento.

## [ED-10] Una conexión patológica entre módulos es aquella en la que se utilizan flujos de control como parámetros
tipo: vf
examen: t2-2021#20, t2-2020#6, examen-diseno#14, modelos-viejos#38
fuente: Cátedra, segundo parcial 2021
- [ ] Verdadero
- [x] Falso
> Patológica es la que se refiere a algo **dentro** de otro módulo, salteando su interfaz. Pasar una bandera es acoplamiento **de control**.

## [ED-11] Un módulo muy grande siempre debe factorizarse sin importar su nivel de cohesión
tipo: vf
examen: t2-2020#2
fuente: Segundo parcial 2020; clave propia, sobre el apunte de la cátedra
- [ ] Verdadero
- [x] Falso
> Si es **funcional**, partirlo solo por tamaño le quita significado. Se factoriza cuando adentro hay más de una función.

## [ED-12] El diseño estructurado recomienda maximizar la amplitud de entrada de un módulo
tipo: vf
examen: t2-2020#5
fuente: Segundo parcial 2020; clave propia, sobre el apunte de la cátedra
- [x] Verdadero
- [ ] Falso
> Es el ***fan-in***: cuantos más lo llaman, menos código repetido. Siempre que no baje la cohesión.

## [ED-13] El criterio central de la estructura centrada en la transformación es…
tipo: unica
examen: t2-2020#9
fuente: Segundo parcial 2020; clave propia, sobre el apunte de la cátedra
- [ ] Factorizar lo máximo posible los módulos de la estructura de programa
- [x] Separar las transformaciones centrales de los procesos de entrada y salida
- [ ] Asignar un módulo para cada tipo de transacción a procesar
- [ ] Subdividir el problema en problemas menores
> Quedan tres ramas: **aferente, transformación y eferente**. Un módulo por tipo de transacción es la otra estrategia.

## [ED-14] El diseño estructurado recomienda que, para una decisión dada, el alcance de efecto de la decisión esté dentro de los límites del alcance de control del módulo
tipo: vf
examen: t2-2020#10, modelos-viejos#25
fuente: Segundo parcial 2020; clave propia, sobre el apunte de la cátedra
- [x] Verdadero
- [ ] Falso
> Lo afectado por una decisión tiene que estar **por debajo** de quien decide. Si no, la decisión viaja como bandera.

## [ED-15] Para una decisión dada, es recomendable que el alcance de efecto **exceda** los límites del alcance de control
tipo: vf
examen: examen-diseno#18
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Es la misma regla, dada vuelta.

## [ED-16] El criterio central del análisis de **transacción** consiste en aislar las transformaciones centrales de los procesos aferentes y eferentes
tipo: vf
examen: mc-2p#10, examen-diseno#11, modelos-viejos#20
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Eso es el análisis de **transformación**. El de transacción reparte según el **tipo** de entrada.

## [ED-17] Una transacción es un elemento de datos de alto nivel
tipo: vf
examen: mc-2p#20, modelos-viejos#24
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Es una entrada, un control o un evento que **dispara** una secuencia de acciones.

## [ED-18] Una abstracción de datos es una determinada colección de datos que describen un objeto
tipo: vf
examen: mc-2p#21, modelos-viejos#42
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [x] Verdadero
- [ ] Falso
> La otra es la **procedural**: una secuencia de instrucciones con una función determinada.

## [ED-19] La forma de un diagrama de estructura es buena si es *output-driven*
tipo: vf
examen: mc-2p#30
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Lo mejor es que esté **balanceado**, sin quedar pegado ni a las entradas ni a las salidas.

## [ED-20] El diseño estructurado requiere que la etapa de análisis sea desarrollada con el enfoque estructurado también
tipo: vf
examen: examen-diseno#10
fuente: Modelos de parcial sin fecha; respuesta de un estudiante, sin confirmar
- [x] Verdadero
- [ ] Falso
> El punto de partida es un **diagrama de flujo de datos**, que sale del análisis estructurado.

## [ED-21] ¿Cuáles son los pasos para llevar a cabo el análisis de transformación, en orden?
tipo: unica
examen: examen-diseno#12
fuente: Modelos de parcial sin fecha, adaptada: la hoja no copió los pasos
- [x] Plantear el DFD; identificar los datos aferentes y eferentes; factorizar el primer nivel; factorizar cada rama
- [ ] Factorizar cada rama; factorizar el primer nivel; plantear el DFD; identificar los datos aferentes y eferentes
- [ ] Identificar los tipos de transacción; definir el módulo despachador; escribir un módulo por transacción
> De arriba hacia abajo: primero el **mapa** (DFD), después los **límites** y recién ahí los módulos. Lo del despachador es análisis de transacción.

## [ED-22] Un diagrama de estructura pone de manifiesto la estructura de control jerárquica entre los módulos
tipo: vf
examen: examen-diseno#13
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [x] Verdadero
- [ ] Falso
> Muestra **quién llama a quién**, no en qué orden.

## [ED-23] Un diagrama de estructura modular modela la secuencia de ejecución de los módulos que conforman el programa
tipo: vf
examen: modelos-viejos#34
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Modela la **jerarquía**. El orden en que están dibujados no significa nada.

## [ED-24] Los flujos aferentes son un subconjunto de los elementos aferentes de datos
tipo: vf
examen: modelos-viejos#18
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> El **elemento** aferente es el punto más abstracto de cada flujo de entrada: el elemento está en el flujo, no al revés. En 2002 la corrigieron como verdadera; en 2008, como falsa.

## [ED-25] Los módulos de transformación se factorizan en módulos aferentes y eferentes
tipo: vf
examen: modelos-viejos#19
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Se factorizan en **transformaciones** más simples. Aferentes y eferentes son las otras dos ramas.

## [ED-26] Cada módulo de transacción necesita de un módulo despachador
tipo: vf
examen: modelos-viejos#21
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [x] Verdadero
- [ ] Falso
> El **despachador** recibe la transacción, mira de qué tipo es y activa el módulo que corresponde.

## [ED-27] La estrategia de análisis de transformación produce una estructura modular que no necesita ser reorganizada
tipo: vf
examen: modelos-viejos#22
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Da un **primer borrador**, que se mejora con acoplamiento, cohesión y heurísticas.

## [ED-28] El análisis de transformación se basa en el flujo procedural
tipo: vf
examen: modelos-viejos#23
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Se basa en el flujo **de datos**.

## [ED-29] Los conceptos de cohesión y acoplamiento se encuentran…
tipo: unica
examen: modelos-viejos#26
fuente: Modelos de parcial sin fecha; clave confirmada por un cuestionario de la cátedra de 2024
- [ ] Directamente relacionados
- [x] Inversamente relacionados
- [ ] No están relacionados
> A mayor cohesión adentro de cada módulo, **menos** conexiones hacen falta entre ellos.

## [ED-30] La cohesión de un módulo se aproxima a…
tipo: unica
examen: modelos-viejos#27
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Las otras opciones son propias
- [x] El mayor grado de cohesión que puede ser aplicado a todos los pares de elementos de procesamiento del módulo
- [ ] El promedio de la cohesión de todos sus elementos
- [ ] La cantidad de módulos que lo llaman
> La clave es **todos los pares**: si dos elementos solo comparten el momento en que se ejecutan, el módulo es temporal.

## [ED-31] Cuando analizamos la complejidad de la interfaz según si es positiva, negativa, anidada o lineal, estamos enfocándonos en…
tipo: unica
examen: modelos-viejos#28
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Las otras opciones son propias
- [ ] La cantidad de información
- [ ] La accesibilidad de la información
- [x] La estructura de la información
> **Cómo** está presentada. Se entiende mejor lo lineal que lo anidado, y lo afirmativo que lo negativo.

## [ED-32] Cuando analizamos el acoplamiento en relación con el tiempo de ligado, decimos que…
tipo: unica
examen: modelos-viejos#29
fuente: Modelos de parcial sin fecha. La hoja solo conserva la respuesta, «ninguna es correcta»: las otras opciones son propias
- [ ] Es menor cuando se liga al escribir el código
- [ ] Es menor al compilar que en la ejecución
- [ ] El momento en que se liga no influye
- [x] Ninguna es correcta
> Cuanto **más tarde** se decide el valor, menos hay que tocar para cambiarlo: el acoplamiento es menor si se liga **en ejecución**. De ahí va subiendo: carga, link-edición, compilación y codificación.

## [ED-33] Enumere los factores que influencian al acoplamiento
tipo: multiple
examen: modelos-viejos#31
fuente: Modelos de parcial sin fecha; apunte de la cátedra. Era para desarrollar
- [x] Tipo de conexión entre módulos
- [x] Complejidad de la interfaz
- [x] Tipo de flujo de información en la conexión
- [x] Momento en que se produce el ligado
- [ ] Cantidad de líneas de cada módulo
- [ ] Nivel en la jerarquía
> Son **cuatro**. Para desarrollar, de cada uno decí qué lo hace subir: conexión patológica, interfaz enredada, flujo de control o híbrido, y ligado temprano.

## [ED-34] Se puede definir a un módulo como una secuencia contigua de sentencias
tipo: vf
examen: modelos-viejos#32
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Le falta que tenga **límites** y un **identificador** con el que se lo pueda invocar.

## [ED-35] Una secuencia cualquiera de sentencias puede ser considerada un módulo
tipo: vf
examen: modelos-viejos#33
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> No **cualquiera**: tiene que estar delimitada y tener nombre.

## [ED-36] El diseño produce las representaciones de software de las que puede evaluarse su calidad
tipo: vf
examen: modelos-viejos#41
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [x] Verdadero
- [ ] Falso
> Es una idea de **Pressman**: en el diseño se establece la calidad, porque ahí hay algo que se puede revisar antes de codificar.

## [ED-37] El costo de **modificación** de un sistema está relacionado con partes fácilmente relacionables con la aplicación, manejablemente pequeñas y corregibles separadamente
tipo: vf
examen: modelos-viejos#43
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [ ] Verdadero
- [x] Falso
> Esas son las condiciones del costo de **mantenimiento**. El de modificación pide partes relacionables con la aplicación y **modificables** por separado.

## [ED-38] ¿Cuáles son objetivos que persigue el diseño estructurado?
tipo: multiple
examen: modelos-viejos#44
fuente: Modelos de parcial sin fecha; apunte de la cátedra. Era para desarrollar
- [x] Eficiencia
- [x] Confiabilidad
- [x] Mantenibilidad
- [x] Modificabilidad
- [x] Flexibilidad y generalidad
- [x] Utilidad
- [ ] Polimorfismo
- [ ] Herencia
> Son **atributos de calidad**. Los que sobran son mecanismos de la orientación a objetos.

## [ED-39] Enuncie los ocho principios del diseño estructurado
tipo: multiple
examen: modelos-viejos#47
fuente: Modelos de parcial sin fecha; apunte de la cátedra. Era para desarrollar
- [x] Abstracción
- [x] Refinamiento sucesivo
- [x] Modularidad
- [x] Arquitectura del software
- [x] Jerarquía de control
- [x] Estructura de datos
- [x] Procedimiento del software
- [x] Ocultamiento de la información
- [ ] Análisis de transformación
- [ ] Accesibilidad
> El análisis de transformación es una **estrategia**; la accesibilidad, un aspecto de la interfaz.

## [ED-40] Marque los factores que intervienen en la complejidad de la interfaz
tipo: multiple
examen: modelos-viejos#48
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes
- [x] Cantidad de información
- [x] Estructura de la información
- [ ] Tiempo de ligado
- [ ] Todas las anteriores
- [ ] Ninguna de las anteriores
> Falta en la lista el tercero, la **accesibilidad**. El tiempo de ligado es un factor del acoplamiento, no de la interfaz.

## [ED-41] Un acoplamiento por entorno común se da por…
tipo: unica
examen: modelos-viejos#49
fuente: Modelos de parcial sin fecha; apunte de la cátedra
- [ ] Variables globales
- [ ] Archivos de datos
- [x] Ambas cosas
- [ ] Ninguna de las dos
> Cualquier área que **varios módulos** comparten. No siempre es malo: depende de cuántos la usen a la vez.

## [ED-42] Marcar las afirmaciones verdaderas acerca de la cohesión y el acoplamiento en el contexto del diseño estructurado
tipo: multiple
examen: c-2024#40
fuente: Cátedra, cuestionario 2024
- [ ] La cohesión se ve impactada por la complejidad en la interfaz del módulo
- [x] El acoplamiento se mide entre módulos, mientras que la cohesión se mide dentro del módulo
- [x] El acoplamiento es inversamente proporcional a la cohesión
- [ ] Ambas son medidas cuantitativas de la calidad de un programa
> La interfaz influye en el **acoplamiento**. Las dos son medidas **cualitativas**: se ubican en una escala, no se calculan.

## [ED-43] ¿Cuál de las siguientes es la definición más acertada del objetivo de modificabilidad?
tipo: multiple
examen: c-2024#41
fuente: Cátedra, cuestionario 2024
- [ ] Una medida de la calidad de un programa o sistema, a veces expresada como tiempo medio entre fallos
- [ ] Es el grado en que un sistema puede corregirse fácilmente cuando se descubren errores durante la vida productiva del sistema
- [ ] Es la capacidad de un sistema de poder utilizarse ampliamente y que se adapta fácilmente a muchas variaciones y/o que funcionará en muchos entornos diferentes
- [x] Es la capacidad de un sistema de ser cambiado o mejorado para satisfacer las necesidades de un usuario durante la vida productiva del sistema
> Tiempo entre fallos es **confiabilidad**; corregir errores, **mantenibilidad**; servir en muchos entornos, **flexibilidad y generalidad**.

## [ED-44] Dados los siguientes diagramas, marcar las afirmaciones correctas
tipo: multiple
examen: c-2024#42
fuente: Cátedra, cuestionario 2024
![Dos diagramas de estructura con los mismos módulos y las mismas llamadas, dibujados en distinto orden](../assets/diagramas/teo-modulos.svg)
- [ ] El diagrama 1 contiene los mismos módulos que el diagrama 2, pero se ejecutan en diferente orden
- [ ] Tanto A1 como B1 están mal modelados porque un módulo no puede ser invocado por distintos módulos
- [x] El diagrama 1 es totalmente equivalente al diagrama 2
- [ ] El *fan-in* del módulo C en ambos diagramas es dos
> El **orden** del dibujo no dice nada. Que varios llamen a A1 es bueno: es *fan-in*. A C lo llama solo MAIN: su *fan-in* es **uno**, y dos es su *fan-out*.

## [ED-45] Cualquier clave candidata puede ser primaria
tipo: vf
examen: mc-2p#11, modelos-viejos#6
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> Las candidatas identifican sin repetirse. La **primaria** es la que se elige entre ellas.

## [ED-46] La clave primaria de una entidad débil está formada por la clave primaria de la entidad fuerte de la que depende su existencia
tipo: vf
examen: mc-2p#12, modelos-viejos#7
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> Se completa con un **discriminante** propio, como el número de renglón de una factura.

## [ED-47] Una entidad débil es una entidad en la cual no puede identificarse una…
tipo: unica
examen: mc-2p#31
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Había que completar: las otras opciones son propias. Bases de datos
- [x] Clave primaria
- [ ] Relación
- [ ] Cardinalidad
> Con sus propios atributos no alcanza: necesita la clave de la entidad **fuerte**.

## [ED-48] La cardinalidad de relaciones indica la cantidad de **conjuntos de entidades** que se pueden relacionar
tipo: vf
examen: mc-2p#13, modelos-viejos#8
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> Indica cuántas **entidades** se asocian con otra a través de la relación. La cantidad de conjuntos es el **grado**, u orden.

## [ED-49] Orden de la relación: cantidad de entidades que participan de la relación
tipo: vf
examen: examen-diseno#19
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> También se llama **grado**: binaria, ternaria…

## [ED-50] Un dato secundario es un dato obtenido y actualizado a partir de movimientos **externos**
tipo: vf
examen: mc-2p#22
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> De movimientos **internos**. Los que vienen de afuera son primarios.

## [ED-51] Un dato secundario es un dato obtenido y actualizado a partir de movimientos **internos**
tipo: vf
examen: examen-diseno#15
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> La misma frase aparece con «externos» en otros exámenes: ahí es falsa.

## [ED-52] El nivel de visión es el nivel más alto de abstracción que describe sólo partes de la base de datos completa
tipo: vf
examen: mc-2p#23
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> Los tres niveles son **físico, conceptual y de visión**, de abajo hacia arriba.

## [ED-53] El nivel conceptual describe qué datos son los realmente almacenados en la base de datos y las relaciones que existen entre los datos
tipo: vf
examen: examen-diseno#16
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> **Qué** se guarda. **Cómo** se guarda es el nivel físico.

## [ED-54] Los modelos lógicos basados en registros se utilizan para describir datos en los modelos conceptual y de visión
tipo: vf
examen: mc-2p#24
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> Se usan en los niveles conceptual y **físico**. Los basados en **objetos**, como entidad-relación, son los de los niveles conceptual y de visión.

## [ED-55] Si la cardinalidad mínima de un atributo es **cero**, indica que el atributo es opcional
tipo: vf
examen: mc-2p#25
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> Mínimo cero: puede no tener valor.

## [ED-56] Si la cardinalidad mínima de un atributo es **uno**, indica que el atributo es opcional
tipo: vf
examen: mc-2p#29
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> Mínimo uno es **obligatorio**.

## [ED-57] La agregación es una abstracción a través de la cual las relaciones se tratan como entidades de nivel más alto
tipo: vf
examen: mc-2p#26
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [x] Verdadero
- [ ] Falso
> Es la agregación del modelo **entidad-relación**. En UML la palabra significa otra cosa: todo y parte.

## [ED-58] El modelo relacional no permite atributos opcionales
tipo: vf
examen: mc-2p#27
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> Los permite: son los que aceptan **nulos**.

## [ED-59] El modelo de entidad-relación siempre está en tercera forma normal
tipo: vf
examen: mc-2p#28, examen-diseno#17
fuente: Modelos de parcial sin fecha, con respuesta de estudiantes. Bases de datos
- [ ] Verdadero
- [x] Falso
> La normalización se verifica sobre las **tablas**. Un MER mal hecho da tablas sin normalizar.

## [ED-60] ¿Cómo se pasa del modelo de tareas al modelo de programas?
tipo: unica
fuente: Relato de un final; «Apunte Diseño (Final)»
- [x] Para cada tarea se desarrolla un modelo de programa
- [ ] Todas las tareas se juntan en un único programa principal
- [ ] Cada proceso del DFD se convierte en un programa
- [ ] Cada procesador ejecuta un solo programa
> La estructura de módulos de cada programa se diseña con análisis de **transformación** o de **transacción**, y se mejora con acoplamiento, cohesión y heurísticas. Los procesos del DFD ya se habían repartido antes, primero entre procesadores y después entre tareas.

## [ED-61] ¿Cuál es la relación ideal entre el alcance de control y el alcance de efecto en el diseño estructurado?
tipo: multiple
examen: t2-2024#7
fuente: Cátedra, segundo parcial de teoría 2024
- [ ] El alcance de control debe ser mayor que el alcance de efecto
- [ ] El alcance de control debe estar contenido dentro del alcance de efecto
- [ ] El alcance de efecto debe ser siempre mayor que el alcance de control
- [ ] El alcance de efecto y el alcance de control son inversamente proporcionales
- [x] El alcance de efecto debe estar contenido dentro del alcance de control
> **Efecto**: los módulos que dependen de una decisión. **Control**: el módulo que decide y todos sus subordinados. Los afectados tienen que estar **por debajo** de quien decide. «Mayor que» no alcanza: podría ser más grande y no contenerlo.

## [ED-62] Dado el siguiente diagrama marcar las afirmaciones verdaderas
tipo: multiple
examen: r2-2024#15
fuente: Cátedra, segundo recuperatorio de teoría 2024. El diagrama está vuelto a dibujar
![Diagrama de estructura: Actualizar Archivo llama a Ingresar línea de pantalla, a Obtener Campo Editado y a Actualizar Registro. Obtener Campo Editado llama a Formatear Campo y a Editar Campo](../assets/diagramas/teo-editar-campo.svg)
- [x] El módulo «Actualizar Archivo» es el que se ejecutará primero
- [ ] El *fan out* del módulo «Obtener Campo Editado» es 3
- [x] «otra línea» es un flujo de control
- [ ] El alcance de control de «Obtener campo editado» es «Formatear campo» y «Editar Campo»
> El *fan out* cuenta a cuántos módulos **llama**: son 2. «Otra línea» tiene el círculo **lleno**, que es control; vacío es dato. Al alcance de control le falta **el propio módulo**: es él más sus subordinados.
