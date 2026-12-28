---
title: "Primer parcial 2023: ATP, Inteligencia Fiscal"
corto: "1.º de 2023: ATP"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Diagrama de clases con **muchos datos sin decir**, una consulta con filtro, un **informe con corte de control** y pantallas. El enunciado es literal. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [foto del enunciado](../../material/examenes/1p-2023-atp.pdf). De estudiantes: [clases](../../material/examenes/1p-2023-atp.pdf#page=2), [secuencia](../../material/examenes/1p-2023-atp.pdf#page=3) e [informe y pantallas](../../material/examenes/1p-2023-atp.pdf#page=4).

En la Administración Tributaria Provincial (ATP), la dirección de Inteligencia Fiscal se encarga de detectar inconsistencias en las declaraciones juradas de los contribuyentes. Las declaraciones juradas cuentan con información como: periodo fiscal declarado (formato: mes-año), actividad, alícuota (de acuerdo a la actividad) monto imponible (lo que el contribuyente facturó), impuesto devengado (monto imponible \* alícuota).

Cada contribuyente con inconsistencias se convierte en un caso asignado a los agentes de esa dirección quienes los analizan detalladamente. Del contribuyente se requiere al menos conocer el CUIT, razón social, fecha de alta y actividad, teniendo en cuenta que un contribuyente puede tener más de una actividad. Los datos del caso incluyen el contribuyente, el rango de períodos a analizar, el agente responsable y se debe indicar si el caso reviste interés fiscal. El agente que realiza el análisis es el encargado de determinar si ese caso es de interés fiscal o no.

Si un caso tiene interés fiscal, se envía a la dirección de fiscalización para tomar las acciones necesarias. Si no tiene interés fiscal, se envía al departamento de archivo para su almacenamiento seguro. El director de inteligencia fiscal solicita un informe semanal que detalla los casos analizados por cada agente, incluyendo el CUIT del contribuyente, su razón social, el rango de períodos analizado y si tiene o no interés fiscal. Esto permite al director mantener un registro actualizado del desempeño de sus agentes, tomar decisiones informadas y realizar un seguimiento efectivo del equipo.

Esta área de la ATP requiere informatizar este proceso, considerando que es de interés estratégico para la ATP, minimizando los tiempos de pases de un área a otra.

**Consigna**

1. Desarrollar el diagrama de clases completo para el escenario planteado. Tenga en cuenta que muchos datos no fueron mencionados explícitamente, por lo que deberá reflexionar cuáles serían los más adecuados para satisfacer las necesidades de los usuarios. **(30)**
2. Realizar el diagrama de interacción que permita devolver los contribuyentes que tienen casos con interés fiscal, considere el mensaje inicial `ObtenerContribConCaso(boolean interesF)`. **(30)**
3. Realice el informe semanal que requiere el director de Inteligencia Fiscal. Se solicita layout y diagrama de Warnier. **(20)**
4. Realice las pantallas necesarias para que el agente pueda asignar al contribuyente con caso de interés fiscal. **(20)**

## La trampa del enunciado

> [!WARNING] La alícuota no es de la declaración
> «Alícuota (**de acuerdo a la actividad**)»: es un atributo de `Actividad`. Y el **impuesto devengado** es una cuenta (monto × alícuota): va como operación, no como atributo. Son las dos cosas que distinguen un buen diagrama de una copia del enunciado.

## 1. Diagrama de clases

![Diagrama de clases de Inteligencia Fiscal](../../assets/diagramas/atp-clases.svg)

- `Contribuyente` **\* — 1..\*** `Actividad`: puede tener más de una.
- La declaración es **por** una actividad, así se sabe qué alícuota le toca.
- `interesFiscal` es un booleano porque la consigna 2 lo pasa como booleano. Mientras el agente no terminó, lo dice `EstadoCaso`.
- `Pase` y `Area` son los datos «no mencionados»: guardan **a dónde** fue el caso y **cuándo**. Sirven para «minimizar los tiempos de pases».

## 2. Diagrama de interacción

![Interacción ObtenerContribConCaso](../../assets/diagramas/atp-secuencia.svg)

- Es una consulta con **filtro**: se recorre con `loop` y se agrega con `opt`.
- Se compara con el **parámetro** (`tiene = interesF`), no con `verdadero`: el mismo mensaje sirve para pedir los que no tienen interés.
- Un contribuyente con dos casos aparecería dos veces. Aclaralo en una nota: «`LC` no admite repetidos».

## 3. Informe semanal

![Layout del informe semanal de casos](../../assets/diagramas/atp-papel.svg)

![Warnier del informe semanal](../../assets/diagramas/atp-warnier.svg)

- «Por cada **agente**» es el corte de control.
- La cantidad de casos por agente no la piden con esas palabras, pero el informe es para ver «el **desempeño** de sus agentes». Sin el total no sirve para eso.

## 4. Pantallas

![Pantallas para asignar un caso a un contribuyente](../../assets/diagramas/atp-pantallas.svg)

- La segunda pantalla muestra **la evidencia** (el impuesto declarado al lado del calculado) justo donde hay que decidir.
- El responsable no se pregunta: es el agente que entró al sistema.
- El botón cambia según la respuesta: con «Sí», el caso se envía a Fiscalización; con «No», a Archivo.

## Autocorrección

- [ ] La alícuota está en `Actividad`
- [ ] El impuesto devengado es una operación
- [ ] La consulta compara con el parámetro
- [ ] El informe corta por agente
- [ ] Las clases van en singular

*Fuentes: primer parcial práctico 2023; convenciones de la cátedra (2026).*
