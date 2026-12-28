---
title: "Primer parcial 2021: Músculo"
corto: "1.º de 2021: Músculo"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Una interacción con **varias verificaciones encadenadas** (`alt` adentro de `alt`). Es el parcial con más correcciones de la cátedra disponibles: están al final. El enunciado es literal. La solución es propia y toma en cuenta esas correcciones.

## Enunciado

Original: [enunciado](../../material/examenes/1p-2021-musculo.pdf). Entregas corregidas por la cátedra: [una](../../material/examenes/1p-2021-musculo.pdf#page=2) y [otra](../../material/examenes/1p-2021-musculo.pdf#page=7). De estudiantes: [una sin corregir](../../material/examenes/1p-2021-musculo.pdf#page=10) y [diagramas con comentarios](../../material/examenes/1p-2021-musculo.pdf#page=15).

Músculo, es una empresa dedicada al streaming de videos de series de ejercicios en la Web. Cada serie, tiene disponible una lista de rutinas y un nivel asociado, los cuales pueden ser, Principiante, Medio y Avanzado. También, cada Serie tiene, un Nombre de la Serie, una categoría a la cual pertenece y la duración en días, es decir una Serie, puede durar 10 días, 20 días, etc.

Las rutinas de ejercicios tienen una descripción breve sobre lo que trata la rutina, una descripción breve del beneficio obtenido con ella, un video con la rutina, el equipamiento necesario para llevarlo a cabo, y un instructor que guía la rutina. El Instructor, tiene un nombre y apellido, una descripción biográfica, las series en las cuales participa con alguna rutina.

Para acceder a una serie, el usuario debe estar registrado en el Sistema y con una Suscripción activa. Para registrar a un usuario se requiere su nombre y apellido, fecha de nacimiento, ciudad y país en el que reside, email y contraseña. Las suscripciones, tienen un precio, el estado de la suscripción ('Activa', 'Inactiva'), y el tipo de suscripción, las cuales pueden ser: anual, semestral y mensual. Las mismas se las puede contratar, durante el registro del usuario o en el menú de usuario, una vez registrado en el sitio.

Una vez registrado, el usuario puede elegir cualquier serie de la Home Page, y en la descripción de la serie, puede seleccionar la opción «Unirse a Esta Serie». Para poder unirse a una serie, el usuario debe tener una suscripción activa, una vez verificado esto, el usuario podrá ver el primer video de la serie de rutinas. El usuario puede salirse de una serie, ya sea seleccionando «Dejar la Serie» en el menú de usuario, o uniéndose a otra serie.

A su vez, el usuario puede ver su progreso y exportarlo en pdf. Este seguimiento, presenta las Series realizadas en un periodo de tiempo, el título de la rutina, la duración del video de la rutina, la fecha de realización de la rutina, y si la finalizó.

**Consigna**

1. Desarrollar el diagrama de clases completo para el escenario planteado. **(35)**
2. Realizar el diagrama de interacción para unir un usuario a una serie, considere el mensaje inicial `UnirUsuarioASeriePorEmail(string email, string nombreSerie)`, teniendo en cuenta que el email y el nombre de la serie son únicos. **(35)**
3. Plantee el diagrama de casos de uso completo. **(15)**
4. Realice las pantallas necesarias para que un usuario pueda unirse a una serie. Incluir diagrama de navegación. **(15)**

## La trampa del enunciado

> [!WARNING] El progreso necesita dos clases que nadie nombra
> «Series realizadas en un período», «fecha de realización de la rutina» y «si la finalizó» no son datos de la serie ni del usuario: son **de ese usuario en esa serie**. Van en `Participacion` (cuándo empezó y dejó cada serie) y en `Avance` (qué rutina hizo y si la terminó). «**¿Progreso?**» fue una de las marcas en rojo de los exámenes corregidos.

## 1. Diagrama de clases

![Diagrama de clases de Músculo](../../assets/diagramas/mus-clases.svg)

- `TipoSuscripcion` tiene el **precio** y la duración. `Suscripcion` es la que contrató una persona, con su fecha y su estado.
- `Serie` **\* — 1..\*** `Rutina`, sin rombo: una rutina puede estar en varias series.
- `Categoria`, `Nivel`, `Video` y `Equipamiento` son clases. La cátedra marcó «debería ser una clase» y «¿de dónde sale el video?» cuando faltaban.

## 2. Diagrama de interacción

![Interacción UnirUsuarioASeriePorEmail](../../assets/diagramas/mus-secuencia.svg)

- Email y nombre son **únicos**: alcanza con `get(email)` y `get(nombreSerie)`. También vale recorrer con `loop` y cortar con `break` al encontrarlo: así está hecha la que sacó **35 sobre 35**.
- Cada `alt` tiene su camino de error, con un mensaje.
- «Uniéndose a otra serie» también es salir de la anterior: por eso el `opt` que **cierra** la participación vieja.
- Al final devuelve el **primer video**: es lo que dice el enunciado que pasa.

## 3. Diagrama de casos de uso

![Diagrama de casos de uso de Músculo](../../assets/diagramas/mus-cu.svg)

La carga de series, rutinas e instructores no aparece en este enunciado. Si la agregás, va con un actor Administrador; en el segundo parcial del mismo año ya figura.

## 4. Pantallas y navegación

![Pantallas para unirse a una serie](../../assets/diagramas/mus-pantallas.svg)

![Diagrama de navegación para unirse a una serie](../../assets/diagramas/mus-navegacion.svg)

- *Volver* lleva a **Series**, no al nodo final: el final es salir del sitio.
- Sin suscripción activa, *Unirse* lleva a contratarla y **vuelve** a la serie elegida.

## Qué corrigió la cátedra en este parcial

| Punto | Observación |
|:---|:---|
| Clases | «¿Nombres?» en las asociaciones. «Falta indicar la fecha de suscripción, o una clase intermedia». «No es exclusivo de una serie» |
| Secuencia (17/35) | «¡Lo activo debería buscarse desde la suscripción!» «No se agrega a usuario» |
| Pantallas (8 y 12/15) | «Debería poder diferenciarse lo que es un botón de un cuadro de texto». *Volver* no va al nodo final |

Y en otra entrega, que sacó **78 puntos: un 7**:

| Punto | Observación |
|:---|:---|
| Clases (30/35) | En `nivel: string`, «clase». En *Progreso*, «vincular a la rutina» |
| Secuencia (25/35) | «¿Cómo pasa el control hasta aquí?»: mandaba mensajes un objeto que nunca había recibido uno. Falta `break`. En vez de `add(ser)`, «usuario» |
| Casos de uso (10/15) | «Usuario»: es el **alumno**. Falta *Realizar rutina*. «¿Instructor?» |
| Pantallas (13/15) | Sin comentarios |

**Cómo es la secuencia que sacó 35/35.** `loop` por usuario con `getEmail()` y `break` al encontrarlo; `alt` si existe; le pide la suscripción al usuario y el estado **a la suscripción**; `alt` si está activa; busca la serie con otro `loop`; `alt` si existe; agrega la suscripción a la serie **y** la serie al usuario; devuelve la serie. Todos los `else` devuelven un error.

## Autocorrección

- [ ] El progreso tiene sus propias clases
- [ ] El estado se le pregunta a la suscripción
- [ ] Cada verificación tiene su camino de error
- [ ] El usuario y la serie quedan vinculados al final
- [ ] Las asociaciones tienen nombre
- [ ] En las pantallas se distingue un botón de un campo

*Fuentes: primer parcial práctico 2021 y entregas corregidas por la cátedra; convenciones de la cátedra (2026).*
