---
title: "Final de octubre de 2026: alquiler de bicicletas"
corto: "Bicicletas (2026)"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Empezá por este
> Es el final **más nuevo** que se conserva, del 20 de octubre de 2026, y cambió el formato: **no pide página web** y pide una **máquina de estados**. La descripción es solo del camino estándar y las tarjetas CRC son de las clases que intervienen, sin decir cuántas.
>
> El enunciado lo escribió de memoria alguien que lo rindió, así que puede faltar algún detalle. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial.

## Enunciado

Original: [enunciado](../../material/examenes/final-2026-10-20.pdf).

La Facultad cuenta con un servicio de alquiler de vehículos destinado a los integrantes de la comunidad universitaria, incluyendo estudiantes, docentes y personal de la institución.

El objetivo del servicio es facilitar el desplazamiento de los usuarios mediante bicicletas distribuidas en diferentes estaciones, permitiendo consultar su disponibilidad, realizar reservas, retirar vehículos e iniciar y finalizar viajes.

Para utilizar el servicio, los usuarios deben estar registrados y habilitados en el sistema. Un usuario que no cumpla con ambas condiciones no podrá acceder al servicio de alquiler.

El sistema permite consultar las distintas estaciones, conocer su ubicación y visualizar los vehículos disponibles en cada una de ellas. A partir de esta información, el usuario puede seleccionar el vehículo que desea reservar.

**Reserva de vehículos**

Para realizar una reserva, el usuario selecciona un vehículo disponible en una estación.

Antes de registrar la reserva, el sistema verifica que el usuario se encuentre registrado y habilitado para utilizar el servicio.

Además, debe comprobar que no tenga reservas pendientes ni vehículos activos a su nombre.

Si se cumplen estas condiciones y el vehículo está disponible, el sistema registra una reserva asociada al usuario y al vehículo seleccionado.

La reserva tiene una vigencia de 10 minutos, durante los cuales el usuario debe presentarse en la estación correspondiente para retirar el vehículo.

Mientras la reserva permanece vigente, el vehículo queda reservado y no puede ser seleccionado por otros usuarios.

Si transcurren los 10 minutos sin que el usuario retire el vehículo, la reserva vence y el vehículo vuelve a estar disponible.

**Retiro y utilización del vehículo**

Para retirar un vehículo reservado, el usuario debe dirigirse a la estación donde se encuentra. El sistema verifica que la reserva corresponda al usuario y al vehículo y que todavía se encuentre vigente.

Una vez registrado el retiro, el vehículo pasa al estado Retirado y el usuario puede iniciar su viaje.

Al finalizar el recorrido, el usuario debe devolver la bicicleta a una estación y registrar la finalización del viaje.

Si el vehículo se encuentra en buenas condiciones, queda nuevamente disponible para otros usuarios en la estación de devolución.

Si durante el recorrido o al momento de devolver el vehículo se detecta algún inconveniente, el usuario puede reportar el problema.

En ese caso, el vehículo queda fuera de servicio y pasa al estado En mantenimiento, por lo que no podrá ser reservado nuevamente hasta que se solucione el inconveniente.

**Mantenimiento de vehículos**

El sistema cuenta con técnicos de mantenimiento encargados de supervisar los vehículos que presentan desperfectos.

Los técnicos pueden consultar los vehículos reportados como dañados, registrar las tareas de mantenimiento realizadas y verificar su estado.

Cuando un vehículo se encuentra nuevamente en condiciones de uso, el técnico puede habilitarlo para que vuelva a estar disponible.

**Gestión y consulta de estaciones**

El sistema dispone de distintas estaciones, cada una de las cuales puede alojar varios vehículos.

Los usuarios pueden consultar las estaciones y conocer los vehículos disponibles en cada una.

Un encargado del mantenimiento de estaciones puede consultar la disponibilidad de vehículos, supervisar el estado de las estaciones y registrar las tareas de mantenimiento correspondientes.

La disponibilidad de vehículos de cada estación se actualiza cuando se registra una reserva, vence una reserva, se retira un vehículo, se devuelve o cambia su estado por mantenimiento.

**Consigna**

1. Realizar el diagrama de casos de uso completo del sistema, identificando los actores que interactúan con él, las funcionalidades principales y las relaciones que correspondan. **(16)**

2. Realización del CU «Reservar vehículo». Tomando como referencia el dominio específico del caso de uso, desarrollar los siguientes apartados:

   a. Descripción del caso de uso, desarrollando su camino estándar. **(12)**

   b. Tarjetas CRC correspondientes a las clases que intervienen en la realización del caso de uso, indicando responsabilidades y colaboradores. **(12)**

   c. Diagrama de clases del dominio correspondiente al caso de uso, incluyendo atributos, métodos, asociaciones, cardinalidades y navegabilidad. **(24)**

   d. Diagrama de secuencia UML correspondiente al camino estándar del caso de uso. **(18)**

3. Modelar el diagrama de máquina de estados UML de la clase Vehículo, considerando su ciclo de vida dentro del sistema. Representar los estados que puede adoptar un vehículo incluyendo los eventos, condiciones de guarda y acciones que correspondan. **(18)**

## Las trampas del enunciado

> [!WARNING] Lo que confunde
> - **«Fuera de servicio» y «En mantenimiento» son un solo estado.** Lo dice el texto: «queda fuera de servicio y pasa al estado En mantenimiento».
> - **«Vigente» y «vencida» son de la reserva**, no del vehículo. Cuando la reserva vence, el vehículo vuelve a *Disponible*.
> - **Estudiantes, docentes y personal hacen lo mismo**: es un solo actor, *Usuario*. El tipo es un dato.
> - **La reserva vence sola.** Eso lo dispara el **Tiempo**, tanto en los casos de uso como en los estados.
> - **«Vehículos activos»** quiere decir que ya tiene una bicicleta en la calle. Para saberlo hace falta mirar los **viajes**, no las reservas.
> - **La estación de devolución puede ser otra.** La bicicleta no es de una estación para siempre, y mientras viaja no está en ninguna.

## 1. Diagrama de casos de uso

![Diagrama de casos de uso del alquiler de vehículos](../../assets/diagramas/bici-cu.svg)

**Decisiones**

- **`«include»` a *Consultar estaciones***: para reservar siempre se pasa por ahí, y además se puede consultar sin reservar. Es el caso típico: un comportamiento completo que se usa en dos lados.
- **`«extend»` de *Reportar problema***: solo ocurre si hay un inconveniente. La flecha **apunta a *Finalizar viaje***, que funciona igual sin ella. El usuario también lo puede iniciar durante el recorrido, y por eso tiene su propia línea.
- **Iniciar el viaje** es parte de *Retirar vehículo*: retirar la bicicleta y no salir no le deja nada al usuario.
- **Verificar que esté habilitado** es un paso de *Reservar vehículo*, no un caso de uso.
- **Actualizar la disponibilidad** tampoco va: es una consecuencia de los otros.
- **Administrador** es un supuesto. El enunciado dice «registrados y habilitados», pero no quién habilita ni quién carga las estaciones. Escribilo al lado del dibujo.

## 2a. Descripción del caso de uso

**Descripción de caso de uso: «Reservar vehículo»**

**Actor:** Usuario.

**Precondición:** el usuario está registrado y autenticado.

**Poscondición:** la reserva queda registrada como pendiente a nombre del usuario, con vencimiento a los 10 minutos, y el vehículo queda reservado.

**Camino estándar**

1. El usuario indica que quiere reservar un vehículo.
2. El sistema muestra las estaciones con su ubicación.
3. El usuario elige una estación.
4. El sistema muestra los vehículos disponibles en esa estación.
5. El usuario elige un vehículo.
6. El sistema verifica que esté habilitado y que no tenga reservas pendientes ni vehículos activos, muestra el resumen y pide que confirme.
7. El usuario confirma.
8. El sistema comprueba que el vehículo siga disponible, registra la reserva por 10 minutos e informa su número y la hora límite para retirarlo.

> [!TIP] Piden solo el camino estándar
> Ocho pasos alcanzan. Si te sobra tiempo, nombrá los alternativos en una línea cada uno, porque te los pueden preguntar: **4.a** no hay vehículos en esa estación, **6.a** no está habilitado, **6.b** tiene una reserva o un vehículo a su nombre, **8.a** otra persona lo reservó primero.

## 2b. Tarjetas CRC

![Tarjetas CRC de ServicioAlquiler, Usuario, Estacion, Vehiculo y Reserva](../../assets/diagramas/bici-crc.svg)

La consigna dice «las clases que intervienen», sin número. Van las cinco del dominio que **trabajan** en este caso. `Viaje` solo contesta si está en curso: si te alcanza el tiempo, sumala.

Si querés incluir la interfaz y la controladora, son dos tarjetas cortas. `UIReservarVehiculo`: mostrar y pedir los datos. `CTRLReservarVehiculo`: coordinar los pasos, con `ServicioAlquiler`, `Estacion` y `Usuario`.

## 2c. Diagrama de clases

![Clases que realizan «Reservar vehículo»](../../assets/diagramas/bici-clases.svg)

**Decisiones**

- **`Estacion` ◇— `Vehiculo`** es **agregación** con `0..1` del lado de la estación: la bicicleta cambia de estación y, mientras viaja, no está en ninguna. Con composición no se podría.
- **`Usuario` ◆— `Reserva`**: la reserva es de una persona y no existe sin ella. Por eso la crea `Usuario`: es el patrón **Creador**.
- **`Reserva` guarda la estación.** Es donde hay que ir a retirar.
- **`minutosVigencia` está en `ServicioAlquiler`**: es una regla del servicio, igual para todas las reservas. Si mañana son 15, cambia en un solo lugar.
- **`horaLimite` se calcula una vez**, al crear la reserva.
- **Los estados y el tipo de usuario son enumeraciones**: tienen valores fijos.
- `habilitado` es un atributo. «No tiene reservas pendientes», en cambio, **se calcula**: `puedeReservar()` pregunta a sus reservas y a sus viajes.

## 2d. Diagrama de secuencia

![Secuencia del camino estándar de «Reservar vehículo»](../../assets/diagramas/bici-secuencia.svg)

**`ref` Buscar vehículos disponibles** (paso 4)

![Buscar los vehículos disponibles de una estación](../../assets/diagramas/bici-ref-buscar.svg)

**`ref` Verificar si puede reservar** (paso 6)

![Verificar si el usuario puede reservar](../../assets/diagramas/bici-ref-verificar.svg)

**`ref` Registrar reserva** (paso 8)

![Registrar la reserva y marcar el vehículo](../../assets/diagramas/bici-ref-registrar.svg)

- **Las estaciones son una lista completa**: la entrega `ServicioAlquiler`. **Los vehículos disponibles son una lista filtrada**: la arma `Estacion`, preguntando uno por uno.
- El usuario sale de `CTRLSesion`: ya está autenticado y no hace falta pedirle nada.
- **Es un alta**, así que pasa por la clase principal.
- Se pregunta **dos veces** si está disponible: una para armar la lista y otra justo antes de registrar. Entre las dos pudo reservarlo otra persona.
- `v.reservar()` es lo que mueve la máquina de estados del punto 3. Que los dos diagramas usen **el mismo nombre** muestra que cierran.

> [!NOTE] Las siglas
> `LE`: lista de estaciones. `LV`: lista de vehículos. `LVD`: lista de vehículos disponibles. `LR`: lista de reservas. `LVi`: lista de viajes.

## 3. Máquina de estados de Vehículo

![Máquina de estados de Vehículo](../../assets/diagramas/bici-estados.svg)

**Cómo se arma desde el texto**

| Dice el enunciado | En el diagrama |
|:---|:---|
| «El vehículo queda reservado» si se cumplen las condiciones | De *Disponible* a *Reservado*, con las condiciones como **guarda** |
| «Si transcurren los 10 minutos sin que el usuario retire» | De *Reservado* a *Disponible*, con el **evento de tiempo** `after(10 minutos)` |
| «Verifica que la reserva corresponda al usuario… y vigente» | Guarda de `retirar` |
| «El usuario puede iniciar su viaje» | Transición **interna** de *Retirado*: ya está en la calle, no cambia de estado |
| «En buenas condiciones, queda nuevamente disponible» | De *Retirado* a *Disponible*, con guarda |
| «Reportar el problema» | De *Retirado* a *En mantenimiento* |
| «Registrar las tareas de mantenimiento» | Transición interna de *En mantenimiento*: puede haber varias |
| «El técnico puede habilitarlo» | De *En mantenimiento* a *Disponible* |
| «La disponibilidad de cada estación se actualiza cuando…» | `entry` y `exit` de *Disponible*: se escribe una vez y vale para todos los casos |

- **Eventos, guardas y acciones** se escriben siempre igual: `evento [guarda] / acción`. La consigna pide los tres: que no falte ninguno.
- **El final es un supuesto.** El enunciado no dice cuándo se da de baja un vehículo, pero la cátedra [pide inicial y final siempre](../guias/6-estados.md#ejercicio-1-el-telefono), «para que quede más completo». Sale de *En mantenimiento*, cuando no tiene arreglo. Escribí el supuesto al lado.
- *Reportar problema* no tiene guarda: alcanza con que el usuario lo informe, durante el viaje o al devolver.

> [!TIP] Si te preguntan cómo se implementa
> Con el patrón [State](../teoria/6.1-patrones-de-diseno.md): una clase por estado, y `Vehiculo` le delega `reservar()`, `retirar()` y el resto. En *Reservado*, `reservar()` no hace nada; en *Disponible*, sí. Con `if` habría que repetir la pregunta en cada operación.

## Autocorrección

- [ ] El vencimiento lo dispara el Tiempo, en los casos de uso y en los estados
- [ ] Hay un solo actor para estudiantes, docentes y personal
- [ ] La flecha de `«extend»` apunta al caso base y la de `«include»`, al incluido
- [ ] La relación entre estación y vehículo permite que no esté en ninguna
- [ ] «Vencida» y «vigente» no aparecen como estados del vehículo
- [ ] La máquina tiene cuatro estados, más el inicial y el final, y ninguno es una acción
- [ ] Hay al menos un evento, una guarda y una acción
- [ ] El vehículo cambia de estado en la secuencia con el mismo nombre que en la máquina

*Fuentes: final práctico del 20 de octubre de 2026, reconstruido por quien lo rindió; convenciones de la cátedra (guías 3, 4 y 6, 2026); Rumbaugh (máquina de estados); Larman c. 17 (Creador y Experto).*
