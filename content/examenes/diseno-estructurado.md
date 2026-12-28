---
title: "Diseño estructurado"
temas: ED
subtitle: "Fuera del programa 2026. Hace falta para los exámenes viejos"
---

> [!WARNING] ¿Te toca?
> Si rendís con el programa **2026**, no. Estuvo en el de **2023** y apareció en un cuestionario de noviembre de **2024**. Si rendís con un programa anterior, sí.
>
> Está acá porque varios [exámenes de teoría](teoricos.md) y casi todos los [exámenes viejos](viejos.md) lo preguntan.

> [!IMPORTANT] Lo que no podés no saber
> - Es decidir **qué módulos** hay y **cómo se conectan** para resolver un problema bien especificado.
> - Se busca **bajo acoplamiento** (entre módulos) y **alta cohesión** (dentro de cada módulo).
> - La cohesión tiene **siete niveles**: casual, lógica, temporal, de procedimiento, de comunicación, secuencial y **funcional** (la mejor).
> - El **análisis de transformación** convierte un DFD en un diagrama de estructura con tres ramas: aferente, transformación y eferente.

## Qué es

«Diseño estructurado es el proceso de decidir qué **componentes**, y la **interconexión** entre los mismos, para solucionar un problema bien especificado.» La estrategia es **partir** el problema en módulos manejables y **organizarlos** en una jerarquía.

**Ocho principios:** abstracción, refinamiento sucesivo, modularidad, arquitectura del software, jerarquía de control, estructura de datos, procedimiento del software y ocultamiento de la información.

- **Refinamiento sucesivo** y **modularidad** son los que más ayudan a la **mantenibilidad**: el primero es la estrategia para descomponer y la segunda, el resultado.
- **Abstracción**: *procedural*, una secuencia de instrucciones con una función limitada; *de datos*, una colección de datos que describe un objeto.

**Calidad que persigue:** eficiencia, confiabilidad, mantenibilidad, modificabilidad, flexibilidad, generalidad y utilidad.

### Cuándo cuesta menos

| Costo | Se minimiza cuando las partes son |
|:---|:---|
| De **implementación** | Manejablemente pequeñas y **solucionables** por separado |
| De **mantenimiento** | Fáciles de relacionar con la aplicación, manejablemente pequeñas y **corregibles** por separado |
| De **modificación** | Fáciles de relacionar con la aplicación y **modificables** por separado |

> [!WARNING] Trampa que tomaron
> Cambian el nombre del costo y dejan las condiciones de otro. «Corregibles por separado» es de **mantenimiento**, no de modificación.

### La brecha semántica

La **brecha semántica** (*gap*) es la distancia entre el **problema**, como lo entiende la organización, y la **solución**, como queda escrita en el software.

El diseño estructurado la reduce haciendo que **cada módulo corresponda a una parte pequeña y bien definida del problema**, y que las **relaciones** entre módulos correspondan a relaciones entre partes del problema. La orientación a objetos la reduce todavía más: usa los mismos conceptos, clases y objetos, del análisis al código.

**La cuenta que justifica partir**: resolver dos problemas juntos cuesta más que resolverlos por separado, o sea C(P + Q) > C(P) + C(Q). Vale mientras las partes sean **independientes**. Si no, lo que se ahorra adentro de cada una se paga en las conexiones.

## Los modelos del sistema

El enfoque estructurado arma dos, uno detrás del otro.

![Árbol de los modelos del sistema, del esencial al de programas](../../assets/diagramas/de-modelos.svg)

**Modelo esencial**, en análisis: **qué** tiene que hacer el sistema, como si la tecnología fuera **perfecta**, sin límites de memoria, disco ni velocidad.

- **Del ambiente**: declaración de propósitos, **diagrama de contexto** y **lista de acontecimientos**, con lo que responde el sistema a cada uno.
- **De comportamiento**: un DFD y un DER por cada acontecimiento, que después se unen en uno solo.

**Modelo de implementación**, en diseño: **cómo** se hace, con una tecnología concreta. Un mismo modelo esencial admite muchos.

- **Del usuario**: hasta dónde se automatiza, cómo es la interfaz, qué se sigue haciendo a mano, qué restricciones hay de volumen, tiempo de respuesta y seguridad, y cómo se arranca y se apaga.
- **De distribución**: primero los **procesadores**, o sea qué procesos y qué datos van en cada máquina. Después las **tareas**, o sea en qué unidades de trabajo se divide lo de cada máquina: emitir un reporte, un ABM.
- **De programas**: la estructura de módulos de **cada tarea**.

> [!IMPORTANT] «¿Cómo se pasa del modelo de tareas al de programas?»
> Se lo preguntaron a toda una mesa. **Para cada tarea se desarrolla un modelo de programa.** Su estructura se diseña con [análisis de transformación](diseno-estructurado.md#analisis-de-transformacion) o [de transacción](diseno-estructurado.md#analisis-de-transaccion), y se mejora con los criterios de calidad: acoplamiento, cohesión y heurísticas. Esa parte es la que hace el diseño estructurado.

**«¿Cómo se modelan los procesos en el modelo de implementación?»** En dos pasos: cada proceso del DFD se asigna a un **procesador** y, adentro de ese procesador, a una **tarea**. Las tareas pueden correr a la vez, así que a veces hay que agregar control de concurrencia. Todo lo que se agrega solo por la tecnología se llama **distorsión**, y tiene que ser lo mínimo posible.

**Formas de repartir los procesadores**: **centralizada**, uno solo; **descentralizada**, varios que trabajan por su cuenta; **mixta**, uno central que consolida y otros con datos locales; **distribuida**, varios que el usuario ve como uno solo, y **cliente-servidor**, en tres niveles.

## La interfaz de un módulo

Es todo lo que los demás tienen que conocer para usarlo. Cumple hasta **cuatro funciones**: recibir **datos de entrada**, devolver **resultados**, ser el nombre por el que **recibe el control** y ser el nombre por el que lo **transmite**. Un módulo tiene al menos una, y se busca que sean **pocas y simples**.

## Acoplamiento

El grado de **interdependencia entre módulos**: cuánto hay que saber de B para entender A. Depende de cuatro factores.

| Factor | De menor a mayor acoplamiento |
|:---|:---|
| **Tipo de conexión** | Mínima → normal → **patológica** (un módulo se mete en el interior de otro) |
| **Complejidad de la interfaz** | Pocos datos, accesibles y simples → muchos y enredados |
| **Flujo de información** | **Datos** → **control** (banderas) → **híbrido** |
| **Momento del ligado** | En ejecución → al cargar → al compilar → al **escribir** el código |

**Los tres tipos de conexión**

- **Mínima**: todo pasa por **parámetros**, y cada módulo tiene **una sola** interfaz.
- **Normal**: igual, salvo que haya más de un **punto de entrada**, un **retorno** a otro lugar que no sea la sentencia siguiente, o un paso de control sin **llamada explícita**.
- **Patológica**: se nombra algo que está **adentro** de otro módulo, sin pasar por su interfaz. No es lo mismo que pasar una bandera: eso es acoplamiento de **control**.

**Acoplamiento por contenido** es cuando el que se toca es el **código** de los dos módulos. En la **inclusión lexicográfica**, uno está escrito adentro del otro: es la forma leve. En el **solapamiento parcial**, comparten un tramo de código: es el caso extremo.

El **acoplamiento de entorno común** aparece cuando varios módulos usan una misma área de datos, como variables globales o un archivo. No siempre es malo, pero empeora con la cantidad de módulos.

> [!EXAMPLE] El momento del ligado, con un ejemplo de la cátedra
> Escribir `72` líneas por página en cada programa es ligar **al escribir**: para cambiarlo hay que tocar todo. Usar una constante es ligar **al compilar**. Leerlo de una configuración es ligar **en ejecución**: es lo más flexible.

### Complejidad de la interfaz

La dan la **cantidad**, la **accesibilidad** y la **estructura** de la información. Lo tomó el final [CLIVIXA](../practico/clivixa.md).

| Se mira | Menos compleja | Más compleja |
|:---|:---|:---|
| **Cantidad** | Pocos parámetros | Muchos: quizá el módulo hace más de una función |
| **Accesibilidad** | **Directa**: el dato está a la vista | **Indirecta**: hay que ir a ver qué trae un registro |
| | **Local**: todo está en la llamada | **Remota**: usa variables globales |
| | **Estándar**: en la forma de siempre | **Imprevista** |
| | **Obvia**: el nombre dice qué es | **Oscura** |
| **Estructura** | **Lineal**, en **afirmativo** | **Anidada**, en **negativo** |

Pesa más la accesibilidad que la cantidad: `DIST(X0, Y0, X1, Y1, D)` se entiende mejor que `DIST(LINEA, D)`, aunque tenga más parámetros.

### Cómo se baja: desacoplamiento

**Desacoplar** es aplicar cualquier método que haga más independientes a los módulos. Cada tipo de acoplamiento sugiere el suyo.

| Técnica | Qué problema ataca |
|:---|:---|
| Hacer **explícitas** las referencias implícitas | Lo que no se ve en la llamada no se entiende |
| **Estandarizar** las conexiones | Cada módulo se llama de una forma distinta |
| Poner un **buffer** en el medio | La velocidad o la frecuencia de un módulo condicionan al otro |
| **Localizar** el área común: partirla en regiones | Todos ven todo. Así cada módulo accede solo a los datos que le tocan |
| **Ligar más tarde** | Un valor escrito a mano en cada programa |

La regla general: preferí pasar **datos** y, si no alcanza, **control**. Evitá el flujo **híbrido** y las conexiones **patológicas**, y achicá el entorno común todo lo que puedas.

## Cohesión

Qué tan relacionados están los elementos **dentro** de un módulo. De peor a mejor:

| Nivel | Están juntos porque… | Ejemplo |
|:---|:---|:---|
| 1. **Casual** | No hay motivo | Código repetido que se agrupó |
| 2. **Lógica** | Hacen cosas parecidas | Un módulo «Lecturas», con todas las entradas |
| 3. **Temporal** | Se ejecutan al **mismo tiempo** | Inicializar: abrir archivos, poner contadores en cero |
| 4. **De procedimiento** | Son pasos de un mismo **algoritmo** | El cuerpo de un ciclo |
| 5. **De comunicación** | Usan los **mismos datos** | Imprimir y grabar una transacción |
| 6. **Secuencial** | La **salida** de uno es la **entrada** del otro | Leer y validar un registro |
| 7. **Funcional** | Todos hacen falta para **una sola función** | Calcular la raíz cuadrada |

> [!TIP] Para acordarte del orden
> «**Ca**sual, **ló**gica, **tem**poral, **pro**cedimiento, **co**municación, **se**cuencial, **fun**cional.» Desde comunicación en adelante, la relación viene del **problema** y no del código: por eso ahí empieza a ser aceptable.

**Cómo se mide**: describí el módulo en una frase.

| Si la frase… | Es probable que sea |
|:---|:---|
| Tiene una coma o más de un verbo | Secuencial o de comunicación |
| Usa «primero», «después», «al comienzo» | Secuencial o temporal |
| No tiene un objeto concreto: «editar todos los datos» | Lógica |
| Dice «inicializar» o «limpiar» | Temporal |

La cohesión de un módulo es el **mayor** nivel que se puede aplicar a **todos** los pares de elementos. Por eso se dice que un módulo es «solo tan fuerte como sus vínculos más débiles»: un par que no tiene nada que ver lo arrastra hacia abajo. Y cohesión y acoplamiento son **inversos**: si sube una, baja el otro.

La distancia entre niveles **no es pareja**. El apunte les pone puntaje, por experiencia y no como regla fija: casual 0, lógica 1, temporal 3, de procedimiento 5, de comunicación 7, secuencial 9 y funcional 10. O sea: pasar de lógica a temporal mejora más que pasar de casual a lógica, y la secuencial está casi tan bien como la funcional.

## Forma del sistema

| Tipo de módulo | Qué hace con los datos |
|:---|:---|
| **Aferente** | Los recibe de sus subordinados y los pasa hacia **arriba** (entradas) |
| **Eferente** | Los recibe de su superior y los pasa hacia **abajo** (salidas) |
| **De transformación** | Los recibe, los cambia y los devuelve |
| **De coordinación** | Dirige el trabajo de otros |

- **Profundidad**: cuántos **niveles** tiene la jerarquía. **Amplitud**: cuántos módulos tiene de **ancho**.
- **Input-driven**: recibe las entradas crudas cerca de arriba; el procesamiento queda en las ramas **eferentes**. **Output-driven**: al revés. **Balanceada**: ninguna de las dos, con forma de «mezquita». Es la que se busca.
- Un sistema está **completamente factorizado** cuando los módulos de abajo hacen todo el trabajo y los de arriba solo coordinan.

### Heurísticas

- **Tamaño**: que el módulo refleje el problema. Partir solo para achicar es mala idea. Si quedó **demasiado chico** y lo llama uno solo (*fan-in* = 1), conviene **comprimirlo** en su superior. Si lo llaman muchos, no: habría que repetir su código en cada uno.
- **Fan-out**, o amplitud de control: cuántos subordinados inmediatos tiene. Alrededor de **7 ± 2**. Con **1 o 2**, partilo en más subfunciones o comprimilo hacia arriba. Con **más de 10**, suele faltar un nivel intermedio: agrupá subordinados, sin bajar la cohesión.
- **Fan-in**, o ancho de entrada: cuántos lo llaman. Cuanto **más**, mejor, porque evita repetir código, siempre que no baje la cohesión.
- **Alcance de control**: el módulo y todos sus subordinados. **Alcance de efecto**: los módulos que dependen de una decisión. El de **efecto** tiene que quedar **dentro** del de control.

## Del DFD al diagrama de estructura

### Análisis de transformación

Aísla las **transformaciones centrales** de los procesos que traen datos y de los que los sacan. Sirve para obtener estructuras **balanceadas** y, como el centro queda separado de las entradas y las salidas, se lo puede llevar a otro sistema.

1. Plantear el problema como un **diagrama de flujo de datos**.
2. Identificar los **elementos de datos aferentes y eferentes**: los puntos más lejanos de la entrada y la salida físicas que todavía son entrada o salida.
3. Factorizar el **primer nivel**: un módulo principal con una rama por cada tipo.
4. Factorizar cada **rama** hacia abajo.

![Diagrama de estructura centrado en la transformación](../../assets/diagramas/de-estructura.svg)

El resultado es un primer borrador: después se mejora con acoplamiento, cohesión y heurísticas.

### Análisis de transacción

Se usa cuando una entrada puede ser de **varios tipos** y cada una sigue un camino distinto. El **centro de transacción** la obtiene, analiza de qué tipo es, la **despacha** al módulo que corresponde y completa el proceso. Es un menú: alta, baja, modificación.

## Trampas de examen

- **Acoplamiento** es **entre** módulos; **cohesión**, **dentro** de uno. Los apuntes a veces lo dicen al revés.
- Cohesión **temporal** no exige un orden; la **de procedimiento**, sí.
- Compartir los **mismos datos** es *comunicación*; pasarse el resultado de uno a otro es *secuencial*. «De comunicación» no tiene que ver con redes.
- «Aislar las transformaciones centrales» es del análisis de **transformación**, no del de transacción.
- El diagrama de estructura muestra **jerarquía**, no la secuencia de ejecución.
- «Dividir un problema **siempre** baja la complejidad» es falso: también crecen las conexiones.

> [!NOTE] Cómo se relaciona con lo demás
> **Bajo acoplamiento** y **alta cohesión** no murieron con el diseño estructurado: son dos de los [patrones GRASP](../teoria/3.3-solid-y-grasp.md). Si te preguntan de dónde salen, es de acá.
>
> Para practicarlos con casos están las [guías de cohesión y acoplamiento](../guias/cohesion-y-acoplamiento.md), resueltas.

*Fuentes: apunte «Diseño Estructurado de Sistemas», G. Torossi (cátedra, hasta 2023), unidades 1 y 4 a 9; «Apunte Diseño (Final)», de los estudiantes, para los modelos del sistema; «Apunte propio Diseño Estructurado» (material de Deni); programa 2023.*
