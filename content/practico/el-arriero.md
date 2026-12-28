---
title: "Segundo parcial 2014: El Arriero"
corto: "2.º de 2014: El Arriero"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Reconocer clases en un relato **sin nombres de datos** y una consulta con **tres `loop` anidados** y un promedio. El enunciado es la transcripción de una foto del examen. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/escenarios.pdf#page=7).

«El Arriero» es una empresa discográfica que se encarga de producir álbumes de grupos folclóricos.

Cada grupo musical que se acerca a la recepción de la empresa con un disco de demostración, puede recibir un comprobante de «Recepción de Demo». Este comprobante se emite únicamente para aquellas bandas que cumplan con los criterios enviados semanalmente por el área de marketing. En cada disco de demostración deben incluir el nombre del grupo, los integrantes, el tipo de música que tocan, su antigüedad y los temas incluidos. La decisión de extender el comprobante está a cargo de un Administrador de Cuentas (AC) que se encuentre disponible en base a lo que escuche en el demo.

Semanalmente, todos los AC se reúnen para compartir las diferentes bandas evaluadas y definir cuáles serán promovidas. Eso se realiza tomando en consideración los rankings que cada AC elaboró previamente y de las discusiones generadas en la reunión.

A aquellas bandas seleccionadas se les envía una carta solicitándole una segunda audiencia. Cuando las bandas se presentan en la fecha indicada en la carta, realizan un pequeño show de 4 temas. Como audiencia participarán el AC, el Director Musical y un grupo de empleados de la empresa. Ellos tomarán nota de lo que vieron, si les gustó y qué mejorarían. En cada audiencia se otorga una calificación al grupo con el fin de armar un ranking con las bandas que oyeron.

Al final de cada mes, se evalúa el ranking generado y se arma una lista con las bandas a contratar.

**Consigna**

1. Confeccione cuatro tarjetas CRC. **(20)**
2. Especifique atributos y operaciones más importantes para todas las clases. **(15)**
3. Dibuje el diagrama de clases. **(25)**
4. Considere la colaboración «Generar listado de bandas a contratar» teniendo en cuenta que son aquellas que obtuvieron como mínimo una calificación de ocho en promedio durante las audiciones. Dibuje el diagrama de secuencia. **(40)**

## La trampa del enunciado

> [!WARNING] El ranking y el promedio no se guardan
> Salen de las **calificaciones**. Si ponés `promedio` como atributo del grupo, queda viejo con la primera audición nueva. Va como operación: `getPromedio(mes)`. Tampoco hace falta una clase `Ranking`: es la lista de grupos **ordenada** por ese promedio.

## 1. Tarjetas CRC

![Tarjetas CRC de Grupo, Audicion, Calificacion y Demo](../../assets/diagramas/arr-crc.svg)

## 2 y 3. Diagrama de clases

![Diagrama de clases de El Arriero](../../assets/diagramas/arr-clases.svg)

- «Grupo», «grupo musical» y «banda» son **la misma** clase. Elegir un nombre y usarlo siempre.
- El Administrador de Cuentas, el Director Musical y los demás hacen lo mismo en este modelo: **escuchan y califican**. Va una clase `Empleado` con su `cargo`, sin herencia.
- Cada `Calificacion` es de **una** persona en **una** audición: por eso el promedio se puede calcular.

## 4. Diagrama de secuencia

![Secuencia de «Generar listado de bandas a contratar»](../../assets/diagramas/arr-secuencia.svg)

- Un `loop` por grupo, otro por audición y otro por calificación. Cada nivel lo recorre **quien tiene la lista**.
- El `opt [es = verdadero]` deja afuera las audiciones de otros meses: «al final de cada mes».
- «Como mínimo ocho» es **≥ 8**, no > 8.
- `prom` y `pa` son cuentas propias de cada objeto: acumular y dividir. Con una nota alcanza.

## Autocorrección

- [ ] Una sola clase para grupo y banda
- [ ] El promedio es una operación
- [ ] La calificación conoce a quien la puso
- [ ] La lista se crea antes del `loop`
- [ ] La condición incluye al ocho

*Fuentes: segundo parcial 2014, «Escenario 8» del documento «Escenarios - Diseño de Sistemas», de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (2026).*
