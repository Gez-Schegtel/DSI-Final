---
title: "Final de diciembre de 2022: New Education"
corto: "New Education, dic. 2022"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> Un dato que nace del **cruce de dos listas** (una matriz) y una condición que el enunciado pide ver **en todos los diagramas**: el paisaje es de **un** curso. El enunciado es una **reconstrucción** hecha por estudiantes que lo rindieron. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [la reconstrucción](../../material/apuntes/practica-para-el-final.pdf#page=3) que hicieron quienes lo rindieron.

New Education es una plataforma que brinda servicios educativos. Los administradores pueden dar de alta, baja y modificaciones de usuarios, docentes y cursos. Los alumnos pueden registrarse a los cursos, pero para ello es necesario verificar si están registrados. Además, los alumnos pueden automatricularse. Los docentes pueden gestionar sus cursos, es decir, modificarlos, pueden agregar recursos, crear grupos y asignar alumnos a grupos.

Por otra parte, New Education brinda una funcionalidad extra que es la creación de los **Paisajes de aprendizaje**, porque el aprendizaje está dado por dos factores: la **taxonomía de Bloom** (6 niveles) y los **tipos de inteligencia** (8: matemático lógica, emocional, musical, lingüística…). El docente puede crear una actividad que surge del cruce de estos dos factores (es como una matriz). Una vez que el docente selecciona esto, procede a crear la actividad relacionada y le asigna una descripción y el tipo (obligatorio, repaso, opcional).

**IMPORTANTE:** el paisaje de aprendizaje es de **un** curso, por ende hay que asignarle a uno (se tiene que ver reflejado en todos los diagramas).

**Consigna.** El caso de uso a realizar es **«Agregar un nuevo paisaje de aprendizaje»**, con los puntos de siempre: diagrama de casos de uso y descripción, tarjetas CRC, diagrama de clases, diagrama de secuencia y pantallas. En el examen se aclaró que la forma de ingresar los dos datos del cruce es libre.

## La trampa del enunciado

> [!WARNING] El cruce no es una clase «Matriz»
> La matriz es cómo se **ve** en la pantalla. En el modelo, cada **Actividad** conoce **un** nivel de Bloom y **una** inteligencia: eso es el cruce. Si guardás la fila y la columna como números, o si creás una clase `Matriz`, el diagrama deja de decir qué significan.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de New Education](../../assets/diagramas/edu-cu.svg)

- **Registrarse** y **Autenticarse** los inicia el Internauta: todavía no es alumno.
- «Automatricularse» es *Inscribirse en un curso*: el alumno lo hace sin que intervenga nadie.
- «Gestionar sus cursos» se abre en lo que el enunciado enumera. *Gestionar curso*, solo, no dice qué se puede hacer.
- «Elegir curso» y «Crear actividad» son **pasos** de *Agregar un nuevo paisaje de aprendizaje*, no casos de uso.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Agregar un nuevo paisaje de aprendizaje»**

**Actor:** Docente.

**Precondición:** el docente está autenticado y tiene al menos un curso asignado.

**Poscondición:** el curso elegido tiene un paisaje de aprendizaje con al menos una actividad.

**Camino estándar**

1. El docente indica que quiere agregar un paisaje de aprendizaje.
2. El sistema muestra los cursos del docente y solicita el curso y el nombre del paisaje.
3. El docente elige el curso e ingresa el nombre.
4. El sistema verifica que el curso no tenga un paisaje y muestra los niveles de Bloom y los tipos de inteligencia.
5. El docente elige un nivel y una inteligencia.
6. El sistema solicita la descripción y el tipo de la actividad.
7. El docente ingresa la descripción y elige el tipo. *(Los pasos 5 a 7 se repiten por cada actividad.)*
8. El docente indica que terminó.
9. El sistema muestra el resumen del paisaje, con el curso y las actividades.
10. El docente confirma.
11. El sistema registra el paisaje en el curso e informa que quedó agregado.

**Caminos alternativos**

**4.a El curso ya tiene un paisaje de aprendizaje**

1. El sistema informa que el curso ya tiene uno y muestra los demás cursos.
2. El docente elige otro curso.
3. Ir a 4.

**8.a El docente termina sin haber cargado actividades**

1. El sistema informa que el paisaje necesita al menos una actividad.
2. Ir a 5.

## 2a. Tarjetas CRC

![Tarjetas CRC de PaisajeAprendizaje, Actividad y Curso](../../assets/diagramas/edu-crc.svg)

## 2b. Diagrama de clases

![Clases que realizan «Agregar un nuevo paisaje de aprendizaje»](../../assets/diagramas/edu-clases.svg)

- `Curso` **1 — 0..1** `PaisajeAprendizaje`, con composición: es «el paisaje es de **un** curso». El 0 está porque un curso puede no tener.
- `NivelBloom`, `Inteligencia` y `TipoActividad` son **clases**: tienen valores fijos que la plataforma ya tiene cargados, y una misma inteligencia la comparten muchas actividades.
- `6` y `8` son multiplicidades válidas: el enunciado da el número exacto.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Agregar un nuevo paisaje de aprendizaje»](../../assets/diagramas/edu-secuencia.svg)

**`ref` Registrar paisaje**

![Registrar paisaje en el curso](../../assets/diagramas/edu-ref-registrar.svg)

- `d` es el docente autenticado. Conoce sus cursos, y por eso la lista se le pide **a él**: a la clase principal habría que hacérsela filtrar.
- El curso aparece desde el **primer** mensaje y vuelve al final en `setPaisaje(p)`: así se «ve reflejado» lo que pide el enunciado.
- La matriz queda a la vista. El `loop` empieza cuando el docente elige una celda, y se sale con `terminar()`.
- Nada se guarda hasta que el docente confirma. `LD` es la lista de datos que el controlador fue juntando en cada vuelta.
- Siglas: `LC` cursos, `LN` niveles, `LI` inteligencias, `LTA` tipos de actividad.

## 3. Pantallas

![Pantalla para cargar las actividades del paisaje](../../assets/diagramas/edu-pantalla.svg)

| Decisión | Por qué |
|:---|:---|
| La matriz se ve completa | El docente ve qué cruces ya cubrió: reconocer en vez de recordar |
| Cada celda dice **cuántas** actividades tiene | Muestra el estado sin abrir nada |
| El formulario repite el cruce elegido | Evita cargar la actividad en la celda equivocada |
| El tipo va con botones de opción | Son tres, se excluyen entre sí y conviene verlos todos |
| El botón final dice cuántas actividades lleva | Confirma el avance antes de salir |

Las otras dos pantallas son la del **curso y el nombre** (paso 1) y el **resumen** (paso 3), con *Volver* y *Guardar paisaje*.

## Autocorrección

- [ ] El curso está en el caso de uso, en las clases, en la secuencia y en la pantalla
- [ ] `Actividad` conoce el nivel y la inteligencia, no una posición en la matriz
- [ ] La secuencia tiene un `loop` para las actividades
- [ ] El paisaje se registra después de confirmar
- [ ] Los dos alternativos dicen desde qué paso salen y adónde vuelven

*Fuentes: reconstrucción del final de diciembre de 2022, de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
