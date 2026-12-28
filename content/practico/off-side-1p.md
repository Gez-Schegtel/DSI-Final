---
title: "Primer parcial 2020: Off-Side (temas 1 y 2)"
corto: "1.º de 2020: Off-Side"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Una operación con **cuatro controles** antes de guardar, un **fixture** impreso y pantallas de consulta. Los dos temas tienen el mismo escenario con pequeñas diferencias. Los enunciados son literales. La solución es propia e incorpora lo que la cátedra corrigió en tres entregas.

## Enunciado del tema 1

Original: [tema 1](../../material/examenes/1p-2020-off-side.pdf) y [tema 2](../../material/examenes/1p-2020-off-side.pdf#page=2). Entregas corregidas por la cátedra: [una de 84 puntos](../../material/examenes/1p-2020-off-side.pdf#page=3), [una de 90](../../material/examenes/1p-2020-off-side.pdf#page=6) y [una tercera](../../material/examenes/1p-2020-off-side.pdf#page=9).

El club «Off-Side» está organizando un campeonato de fútbol 5, y desea desarrollar una aplicación web para permitir la pre-inscripción de los equipos y el seguimiento de los partidos. El jugador debe darse de alta ingresando sus datos incluyendo DNI, Nombre y Apellido, Teléfono, y Fecha de Nacimiento. Para poder agregar jugadores a un equipo es necesario que el equipo se encuentre dado de alta previamente. Se debe considerar la posibilidad de agregar jugador a un equipo con el DNI y nombre del equipo se deberá verificar que la persona y el equipo existan. También se debe considerar que la persona que se quiere agregar al equipo no esté en otro equipo y que además el equipo al que se quiere agregar no esté completo (en cada equipo se podrán anotar de 5 a 7 jugadores, indicando si son titulares o suplentes) para luego dar de alta. Si se cumplen las condiciones se confirma la transacción y se le imprimirá un comprobante.

A partir del día previo al comienzo del torneo los participantes podrán consultar la fecha, hora, cancha y oponente del partido, como así también ir conociendo los resultados a medida que transcurre la competencia.

El administrador será el encargado de armar el cronograma de partidos, como así también de crear los nuevos torneos en la aplicación. Para realizar el cronograma de los partidos aquellos equipos que no confirmen su participación mediante el pago dos días antes del evento serán eliminados automáticamente.

Para la fase inicial de los torneos es necesario realizar el fixture, en el cual se cuente con los partidos incluidos en cada grupo, donde la cantidad de grupos puede ser variable. Indicar: fecha, horario, y equipos. Se debe dar la posibilidad de incluir el resultado final de cada partido, manualmente.

**Consigna**

1. Desarrollar el diagrama de clases necesario para realizar la interacción «Agregar jugador a equipo». **(30)**
2. Realizar el diagrama de interacción del caso de uso «Agregar jugador a equipo». **(40)**
3. Realice el diseño impreso y el diagrama de Warnier del fixture de la fase inicial. **(30)**

**Tema 2.** El escenario es el mismo, con este cambio: *para poder agregar jugadores a un equipo es necesario que el equipo se encuentre dado de alta previamente, para ello se le pasa el nombre del equipo, clave de inscripción y nombre del torneo donde se inscribe. Se deberá verificar que existe el torneo al que se quiere inscribir al equipo y que ya no existe el equipo inscripto a ese torneo. En caso de que el equipo no se encuentre inscripto, se lo inscribe con el código de inscripción y se imprimirá un comprobante.*

1. Desarrollar el diagrama de clases necesario para realizar la interacción «Dar alta de equipo». **(30)**
2. Realizar el diagrama de interacción del caso de uso «Dar alta de equipo». **(40)**
3. Realice el diseño de las pantallas necesarias para que los participantes puedan consultar los partidos de su equipo. Incluir el diagrama de navegación. **(30)**

## La trampa del enunciado

> [!WARNING] El orden de los controles
> Primero se busca el **equipo**. «Si el equipo no existe, se debería de cortar todo flujo, y luego buscar el jugador»: es una corrección textual. Cada control que falla corta la interacción y devuelve **un mensaje distinto**.

## 1. Diagrama de clases (los dos temas)

![Diagrama de clases de Off-Side, primer parcial](../../assets/diagramas/off1-clases.svg)

- Las clases van en **singular**: es la primera observación de la cátedra.
- `Torneo` e `Inscripcion` tienen que estar aunque el tema 1 no los use: los reclamaron en dos entregas («¿Inscripción? ¿torneo?»).
- `esTitular` va en `Jugador` porque acá cada persona juega en **un solo** equipo. Si pudiera estar en varios, iría en una clase asociación.
- El equipo se conoce por la **asociación**, no por un atributo `equipo`: «en el diagrama tienen precedencia las asociaciones».

## 2. Tema 1: «Agregar jugador a equipo»

![Interacción para agregar un jugador a un equipo](../../assets/diagramas/off1-t1.svg)

- Los cuatro controles van con `alt`, y **todos** los `else` devuelven algo. La cátedra pide mostrarlos aunque no se desarrollen.
- Se hace el **`set` antes** de agregar el jugador a la lista.
- `agregarJugador(j, esTitular)` lo hace el **equipo**, que es quien guarda la lista.
- Devuelve el **comprobante**. En una nota, aclarar qué datos lleva: equipo, jugador, si es titular y la fecha.

## 2. Tema 2: «Dar alta de equipo»

![Interacción para dar de alta un equipo en un torneo](../../assets/diagramas/off1-t2.svg)

- «Que ya no exista el equipo inscripto a **ese** torneo»: lo contesta el torneo, recorriendo sus inscripciones. El `break` corta al encontrarlo, y adentro lleva **qué devuelve**: si no, no se entiende para qué está.
- La inscripción la crea el **torneo**, que la guarda.

## 3. Tema 1: fixture

![Diseño impreso del fixture](../../assets/diagramas/off-papel.svg)

![Warnier del fixture](../../assets/diagramas/off-warnier.svg)

- El **grupo** es el corte de control. Una entrega perdió 5 puntos porque «falta el corte por grupo».
- `[   ]` es el lugar para **escribir a mano** el resultado: es lo que pide «la posibilidad de incluir el resultado final, manualmente».
- Van las **dimensiones** de cada campo: la cátedra preguntó «¿Dimensiones?».

## 3. Tema 2: pantallas

![Pantallas para consultar los partidos del equipo](../../assets/diagramas/off1-pantallas.svg)

![Diagrama de navegación para consultar los partidos](../../assets/diagramas/off1-navegacion.svg)

- La primera pantalla ya contesta fecha, hora, cancha y oponente, sin hacer clic.
- El resultado está en la misma tabla: «A jugar» o el marcador.

## Qué corrigió la cátedra

| Puntos | Observación |
|:---|:---|
| Clases 27/30 | «¿Parámetros?» en las operaciones. «¿torneo?» |
| Clases 25/30 | «En el diagrama tienen precedencia las asociaciones». «¿Inscripción? ¿torneo?» |
| Secuencia 32/40 | «Control en otro equipo». «Debería contar» los jugadores |
| Secuencia 40/40 | Recorre, controla todo y devuelve un comprobante |
| Fixture 25/30 | «¿Dimensiones?» «Falta el corte por grupo» |
| General | «Los nombres de las clases debiesen ir en singular, no plural». «¿De qué tipo es `unaTransaccion`?» |

## Autocorrección

- [ ] Busqué primero el equipo y después el jugador
- [ ] Controlé: existe el equipo, existe el jugador, no está en otro equipo, no está completo
- [ ] Cada `else` devuelve un mensaje
- [ ] Las operaciones llevan parámetros
- [ ] El fixture corta por grupo y deja lugar para el resultado

*Fuentes: primer parcial práctico 2020, temas 1 y 2, y tres entregas corregidas por la cátedra; convenciones de la cátedra (2026).*
