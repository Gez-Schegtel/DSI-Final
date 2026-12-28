---
title: "Recuperatorio del primer parcial 2021: Club ecuestre"
corto: "Recup. 1.º de 2021: Club ecuestre"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> **Dos jerarquías** en el mismo diagrama, una inscripción con **cupo** y un informe con totales. El enunciado es literal. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/r1-2021-club-ecuestre.pdf). De estudiantes: [clases](../../material/examenes/r1-2021-club-ecuestre.pdf#page=2) e [informe con su Warnier-Orr](../../material/examenes/r1-2021-club-ecuestre.pdf#page=3).

Un club ecuestre a través de su sitio web pone a disposición de sus socios la reserva de establos para guardar los caballos, además ofrece cursos de equitación y paseos. Para poder ser socio es necesario registrarse a través de completar un formulario con datos personales y seleccionar la forma de pago de la cuota mensual (puede hacerse desde el sitio web a través de las plataformas habilitadas o seleccionar débito automático).

La reserva de los establos que solo pueden realizar los socios se realiza seleccionando los espacios disponibles y cuenta con varios servicios de limpieza y atención a los caballos.

Los cursos son cargados por un administrativo del club, del cual se debe ingresar nombre, una descripción, duración, costo y cupo. Los socios que estén al día pueden inscribirse en los cursos, si hay cupo para el mismo.

Los paseos pueden participar aquellos socios y no socios. En caso de ser no socios deberán completar algunos datos mínimos como: apellido y nombre, DNI, forma de pago, correo y teléfono de contacto. Son cargados al sistema por administrativo del club, y también tienen cupo y tienen fecha límite de inscripción.

Los instructores son los encargados de realizar los cursos y de guiar los paseos que el club ofrece. El administrativo es el encargado de designar los instructores disponibles. Los instructores pueden consultar los cursos y paseos a los cuales fueron asignados; además una vez realizado deberán cambiar el estado de los mismos como finalizado e indicar observaciones en caso de que fuera necesario.

El administrativo del club mensualmente obtiene informes de los nuevos socios, los socios que adeudan cuotas y los socios inscriptos en los cursos de equitación y los paseos (con los totales correspondientes).

**Consigna**

1. Desarrollar el diagrama de clases completo para el escenario planteado. **(35)**
2. Realizar el diagrama de interacción para inscribir a un socio a un curso, considere el mensaje inicial `InscribirACursoPorDNI(integer dni, string nombreCurso)`, el nombre del curso es único. **(35)**
3. Plantee el diagrama de casos de uso completo. **(15)**
4. Realice el layout y el diagrama de Warnier del informe de los inscriptos a los cursos de equitación en un mes dado. **(15)**

## La trampa del enunciado

> [!WARNING] «No socio» también es una persona del sistema
> En los paseos participan personas que **no** son socias, con DNI, correo y teléfono. Si la inscripción apunta a `Socio`, los paseos no se pueden modelar. Va una superclase `Persona`, y la inscripción apunta a ella. La regla «a los cursos, solo socios» la controla la **interacción**.

## 1. Diagrama de clases

![Diagrama de clases del club ecuestre](../../assets/diagramas/ecu-clases.svg)

- `Curso` y `Paseo` comparten nombre, costo, cupo, instructor e inscriptos: justifican la superclase `Actividad`. Cada uno **agrega** lo suyo.
- `Socio` agrega las cuotas; `Invitado`, la forma de pago; `Instructor`, su matrícula.
- «Estar al día» **no** es un atributo: sale de mirar las cuotas.

## 2. Diagrama de interacción

![Interacción InscribirACursoPorDNI](../../assets/diagramas/ecu-secuencia.svg)

- El orden importa: primero el socio, después si está al día, después el curso y al final el cupo. Se corta en cuanto algo falla.
- Quien crea la inscripción es el **curso**: es el que la guarda (Creador).
- `hayCupo()` lo responde el curso, que conoce su cupo y sus inscriptos (Experto).

## 3. Diagrama de casos de uso

![Diagrama de casos de uso del club ecuestre](../../assets/diagramas/ecu-cu.svg)

- *Inscribirse en un paseo* lo pueden iniciar el **Internauta** y el **Socio**. *Inscribirse en un curso*, solo el Socio.
- El **Administrativo** está del lado derecho nada más que por lugar: es un actor principal.

## 4. Informe de inscriptos

![Layout del informe de inscriptos a los cursos](../../assets/diagramas/ecu-papel.svg)

![Warnier del informe de inscriptos](../../assets/diagramas/ecu-warnier.svg)

- El mes es un **filtro**: va en la cabecera.
- Corta por **curso**, con el total de cada uno y el general.

## Autocorrección

- [ ] Una persona no socia puede inscribirse a un paseo
- [ ] El instructor está vinculado con cursos y paseos
- [ ] La secuencia controla la deuda y el cupo antes de inscribir
- [ ] El establo solo se reserva siendo socio
- [ ] El informe tiene total por curso y total general

*Fuentes: recuperatorio del primer parcial práctico 2021; convenciones de la cátedra (2026).*
