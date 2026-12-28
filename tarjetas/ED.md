---
unidad: "ED"
titulo: "Fuera del programa: diseño estructurado y bases de datos"
fuera: true
---

### Los siete niveles de cohesión, de peor a mejor
**Casual, lógica, temporal, de procedimiento, de comunicación, secuencial, funcional.**

### ¿Qué cuatro factores influyen en el acoplamiento?
1. El **tipo de conexión** (mínima, normal, patológica).
2. La **complejidad de la interfaz**.
3. El **flujo de información** (datos, control, híbrido).
4. El **momento del ligado**.

### ¿Cómo se reduce el acoplamiento?
Referencias **explícitas**, conexiones **estándar**, un **buffer** en el medio, **localizar** el área común y **ligar más tarde**. Eso es *desacoplar*.

### ¿Cuándo conviene comprimir un módulo en su superior?
Cuando es muy chico y lo llama **uno solo** (*fan-in* = 1). Si lo llaman muchos, se duplica el código.

### Módulo aferente y módulo eferente
**Aferente**: pasa datos hacia **arriba** (entradas). **Eferente**: los pasa hacia **abajo** (salidas).

### Pasos del análisis de transformación
1. DFD.
2. Identificar datos aferentes y eferentes.
3. Factorizar el primer nivel.
4. Factorizar cada rama.

### Fan-in y fan-out
**Fan-out**: cuántos subordinados tiene un módulo (7 ± 2). **Fan-in**: cuántos módulos lo llaman; alto es bueno si no baja la cohesión.

### Los ocho principios del diseño estructurado
Abstracción, refinamiento sucesivo, modularidad, arquitectura del software, jerarquía de control, estructura de datos, procedimiento del software y ocultamiento de la información.

### Alcance de control y alcance de efecto
**De control**: el módulo y todos sus subordinados. **De efecto**: los módulos que dependen de una decisión. El de efecto tiene que quedar **dentro** del de control.

### ¿De qué depende la complejidad de una interfaz?
De la **cantidad**, la **accesibilidad** y la **estructura** de la información que pasa.

### Input-driven, output-driven y balanceada
**Input-driven**: las entradas llegan crudas cerca de la cima. **Output-driven**: al revés, las salidas se arman cerca de la cima. **Balanceada**: ninguna de las dos, y es la que se busca.

### ¿Análisis de transformación o de transacción?
**Transformación**: los datos entran, se transforman y salen. **Transacción**: una misma entrada puede ser de varios tipos y cada tipo sigue otro camino, como en un menú.

### ¿Qué dos modelos arma el enfoque estructurado?
El **esencial**, en análisis: qué hace el sistema con tecnología perfecta. Y el de **implementación**, en diseño: cómo se hace con una tecnología concreta.

### ¿Cómo se pasa del modelo de tareas al de programas?
Para **cada tarea** se desarrolla un modelo de programa. Se diseña con análisis de transformación o de transacción y se mejora con acoplamiento, cohesión y heurísticas.
