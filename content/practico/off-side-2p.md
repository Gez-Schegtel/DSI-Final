---
title: "Segundo parcial 2020: Off-Side (temas 1 y 2)"
corto: "2.º de 2020: Off-Side"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Tiene **la misma estructura que el final**: casos de uso, descripción, CRC, clases y secuencia, más una máquina de estados. Si querés un ensayo general, es este. Los enunciados son literales. La solución es propia e incorpora las correcciones de la cátedra a dos entregas (42 y 52 puntos).

## Enunciado

Original: [tema 1](../../material/examenes/2p-2020-off-side.pdf) y [tema 2](../../material/examenes/2p-2020-off-side.pdf#page=3). Entregas corregidas por la cátedra: [una de 42 puntos](../../material/examenes/2p-2020-off-side.pdf#page=5) y [una de 52](../../material/examenes/2p-2020-off-side.pdf#page=10). De estudiantes: [una resolución](../../material/examenes/2p-2020-off-side.pdf#page=17).

El club «Off-Side» está organizando un campeonato de fútbol 5, y desea desarrollar una aplicación web para permitir la inscripción de los equipos y el seguimiento de los partidos.

Un administrativo del club deberá cargar la información del nuevo torneo, indicando: nombre del torneo, fecha/s en las que se desarrollará, modalidad del torneo (todos contra todos, por grupos, etc.), cantidad de jugadores por equipo, fecha límite de inscripción y arancel de inscripción por equipo.

Una persona registrada en el sitio web será el responsable de realizar la inscripción del equipo, el mismo podrá o no ser jugador. Primero deberá agregar el equipo: con un nombre y clave de inscripción que usarán los jugadores para agregarse al equipo. Se debe verificar que el nombre del equipo no exista. En ciertas ocasiones el equipo ya se encuentra conformado por haber participado en otro torneo. En cualquier caso, el responsable del equipo debe elegir a qué torneo disponible inscribirse. Al finalizar este proceso se enviará un mail al responsable con el comprobante de pre-inscripción.

Cada jugador debe agregarse a un equipo existente, para ello deberá proporcionar su email con el cual el sistema verificará si ya se encuentra registrado. Si es así, solicitará una contraseña; sino pedirá que se carguen los siguientes datos: DNI, Nombre y Apellido, email, Teléfono, y Fecha de Nacimiento. En cualquier caso, deberá indicar el nombre del equipo y la clave de inscripción proporcionada por el responsable del equipo. Además, se debe considerar que el máximo de jugadores por equipo es 7.

La inscripción del equipo quedará efectiva al momento de realizar el pago del arancel. El pago de la inscripción puede realizarse por tarjeta de crédito o débito. En ambos casos deberán cargarse los datos requeridos para la transacción. Una vez confirmada la operación se emitirá un comprobante con los datos de pago y la confirmación de la inscripción. En el caso de que transcurran 10 días desde el momento de la preinscripción sin haberse efectuado el pago el sistema deberá dar de baja las pre-inscripciones realizadas.

Luego de la fecha límite de inscripción, se deberá cargar el fixture del torneo. Deberá elegirse los equipos que deberán enfrentarse, y cargar día y horario del partido. En caso de que la cantidad de equipos sea insuficiente para realizar el torneo este se cancela y se informa a los responsables de los equipos que se hayan inscripto.

Cada jugador del equipo podrá consultar los partidos que deberá jugar su equipo, deberá poder ver los equipos a los que enfrenta y los días y horarios de los partidos. También podrá consultar los resultados de su equipo y de los demás equipos que participan del mismo torneo.

**Consigna.** En el tema 1 el caso de uso es **«Agregar jugador a equipo»** y en el tema 2, **«Inscribir equipo a torneo»**.

1. Realizar el diagrama de casos de uso completo. **(14)**
2. Describir el CU indicado. Agregue 2 caminos alternativos, los que considere más relevantes y la descripción de uno de ellos. **(14)**
3. Realización del caso de uso indicado:

   a. Confeccionar las tarjetas CRC de 2 clases entidad. **(8)**

   b. Desarrollar el diagrama de clases UML, para todas las clases identificadas especificar sus atributos y operaciones. **(22)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(24)**

4. Realizar el diagrama de estado del objeto «Torneo». **(10)**
5. Dado el siguiente algoritmo analice la complejidad de la interfaz y el grado de cohesión del módulo `CalcularIMCyTMB`, también proponga mejoras al mismo. **(8)**

```
Tipo Registro Parametros =
    Real peso
    Entero edad
    Cadena sexo
    Real altura
Fregistro

RUTINA CalcularIMCyTMB(Parametros p)
INICIO
    Definir Real TMB, IMC
    Si sexo == "F" Entonces
        TMB = 655 + (9.6 * p.peso) + (1.8 * p.altura/100) - (4.7 * p.edad)
    SiNo
        TMB = 66 + (13.7 * p.peso) + (5 * p.altura/100) - (6.75 * p.edad)
    FinSi
    Escribir "Las calorías quemadas diariamente suman ", TMB
    IMC = p.peso/p.altura
    Escribir "El Índice de Masa Corporal es", IMC
FIN
```

```
Algoritmo ParametrosMédicos
INICIO
    Definir Parametros pesa
    /* Entre otras cosas calcula el Índice de Masa Corporal
       y la Tasa Metabólica Basal */
    CalcularIMCyTMB(pesa)
FIN
```

## La trampa del enunciado

> [!WARNING] Preinscribir, pagar y agregar jugadores son tres cosas
> *Inscribir equipo a torneo* deja una **preinscripción** y manda un correo: **no cobra**. El pago viene después y es otro caso de uso, con su entidad financiera. Los dos exámenes corregidos tienen la misma marca: «**¿Pago?**».

## 1. Diagrama de casos de uso

![Diagrama de casos de uso de Off-Side](../../assets/diagramas/off-cu.svg)

Lo que faltaba en las entregas corregidas: el **administrativo**, **el pago**, la **baja de las impagas** (la dispara el Tiempo) y separar *Registrarse* de *Agregar jugador*. No hace falta ningún `«include»`: «emitir comprobante» es un paso.

## 2. Descripciones

**Tema 1. Descripción de caso de uso: «Agregar jugador a equipo»**

**Actor:** Jugador. **Precondición:** el equipo existe. **Poscondición:** el jugador forma parte del equipo.

1. El jugador indica que quiere agregarse a un equipo.
2. El sistema solicita el correo electrónico.
3. El jugador ingresa su correo.
4. El sistema verifica que esté registrado y solicita la contraseña.
5. El jugador ingresa la contraseña.
6. El sistema la valida y solicita el nombre del equipo y la clave de inscripción.
7. El jugador ingresa el nombre y la clave.
8. El sistema verifica la clave y que el equipo tenga lugar, y muestra el resumen.
9. El jugador confirma.
10. El sistema agrega al jugador al equipo y lo informa.

Alternativos: **4.a El jugador no está registrado** y **8.a El equipo está completo**.

**4.a El jugador no está registrado**

1. El sistema solicita DNI, nombre y apellido, teléfono, fecha de nacimiento y una contraseña.
2. El jugador ingresa los datos.
3. El sistema lo registra y solicita el nombre del equipo y la clave de inscripción.
4. Ir a 7.

**Tema 2. Descripción de caso de uso: «Inscribir equipo a torneo»**

**Actor:** Responsable del equipo. **Precondición:** el responsable está autenticado y tiene al menos un equipo agregado. **Poscondición:** el equipo queda preinscripto y el responsable recibió el comprobante.

1. El responsable indica que quiere inscribir un equipo.
2. El sistema muestra los equipos del responsable.
3. El responsable elige un equipo.
4. El sistema muestra los torneos disponibles, con sus fechas, su modalidad y su arancel.
5. El responsable elige un torneo.
6. El sistema verifica que el equipo no esté inscripto en ese torneo y muestra el resumen.
7. El responsable confirma.
8. El sistema registra la preinscripción, envía el comprobante por correo e informa que tiene 10 días para pagar.

Alternativos: **4.a No hay torneos con la inscripción abierta** y **6.a El equipo ya está inscripto en ese torneo**.

**6.a El equipo ya está inscripto en ese torneo**

1. El sistema informa que ya está inscripto y desde cuándo.
2. El responsable elige otro torneo.
3. Ir a 6.

> [!TIP] Por qué ese alternativo
> En una entrega preguntaron «¿Qué sucede si es un equipo que **ya inscribió** la persona?». Y en la precondición «está autenticado» anotaron «¿dónde se hace?»: tiene que existir el caso de uso *Autenticarse* en el diagrama.

## 3a. Tarjetas CRC

![Tarjetas CRC de Equipo, Persona, Inscripcion y Torneo](../../assets/diagramas/off-crc.svg)

Se piden **dos** por tema. Las marcas de la cátedra: «¿qué clase?» (faltaba el nombre), «pocas responsabilidades» y faltaba `Equipo` como colaborador.

## 3b. Diagrama de clases (los dos temas)

![Diagrama de clases de Off-Side, segundo parcial](../../assets/diagramas/off2-clases.svg)

- `Equipo` y `Persona` tienen **dos** asociaciones: *responsable* (una) y *jugadores* (hasta siete). «El mismo podrá o no ser jugador» se resuelve así, sin hacer subclases.
- *Responsable* se navega en **los dos** sentidos: el tema 2 necesita los equipos de una persona. Si no, habría que recorrer todos los equipos y filtrarlos.
- `Inscripcion` es una clase: tiene fecha, estado y un pago que puede no estar.
- En el examen dibujá solo la `UI` y el `CTRL` de **tu** tema.

## 3c. Diagramas de secuencia

**Tema 1: «Agregar jugador a equipo»**

![Secuencia de «Agregar jugador a equipo»](../../assets/diagramas/off2-t1.svg)

**Tema 2: «Inscribir equipo a torneo»**

![Secuencia de «Inscribir equipo a torneo»](../../assets/diagramas/off2-t2.svg)

**`ref` Buscar torneos abiertos** (tema 2)

![Buscar los torneos con la inscripción abierta](../../assets/diagramas/off2-ref-torneos.svg)

## 4. Estados de «Torneo»

![Máquina de estados del torneo](../../assets/diagramas/off2-estados.svg)

- `when(fecha límite)` es un **evento de cambio**: nadie toca un botón, llega el día.
- La misma fecha lleva a **dos** estados distintos, y la **guarda** decide a cuál.
- La respuesta que obtuvo 8 sobre 10 usaba «Disponible → Esperando fecha → Desarrollando → Finalizado» más «Cancelado». Le descontaron por escribir «período de inscripción» como si fuera un evento y por no llevar Cancelado al estado final.

## 5. Interfaz y cohesión

> [!NOTE] Fuera del programa 2026
> Medir un módulo es de diseño estructurado. Queda porque el examen lo pedía, y porque los [tipos de cohesión](../teoria/3.3-solid-y-grasp.md#tipos-de-cohesion-de-peor-a-mejor) se siguen preguntando en el oral.

- **Complejidad de la interfaz**: hay **un solo** parámetro, un registro. Es **indirecto** (hay que abrirlo para saber qué trae), **local**, **oscuro** (`p` no dice nada) e **imprevisto**. Esa última palabra faltaba en una entrega y se la agregaron.
- **Cohesión**: **comunicacional**. Hace dos cálculos distintos que solo comparten los **datos de entrada**. Hay que decir **por qué**: en el examen corregido lo preguntaron al margen.
- **Mejora**: separarlo en **dos módulos**, `CalcularTMB(peso, altura, edad, sexo)` y `CalcularIMC(peso, altura)`, con los parámetros directos y sin escribir en pantalla adentro. Cada uno queda con cohesión **funcional**.
- De paso, el algoritmo usa `sexo` sin `p.` adelante: es un error de tipeo del enunciado.

La respuesta corregida con 7 sobre 8 decía exactamente eso.

## Autocorrección

- [ ] Están el administrativo, el pago y la baja automática
- [ ] Los alternativos tienen título y uno está descripto
- [ ] La preinscripción no cobra
- [ ] Separé al responsable de los jugadores
- [ ] El torneo cancelado llega al estado final
- [ ] Expliqué **por qué** la cohesión es comunicacional

*Fuentes: segundo parcial práctico 2020, temas 1 y 2 (11 de noviembre de 2020), y entregas corregidas, de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (2026).*
