---
title: "Recuperatorio del primer parcial 2020: Aerolínea Cielo"
corto: "Recup. 1.º de 2020: Cielo"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Una interacción en **dos momentos** (buscar y elegir), un comprobante impreso y pantallas con navegación. El enunciado es literal. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/r1-2020-cielo.pdf). De estudiantes: [clases](../../material/examenes/r1-2020-cielo.pdf#page=2), [secuencia](../../material/examenes/r1-2020-cielo.pdf#page=3) y [otra resolución, con comentarios](../../material/examenes/r1-2020-cielo.pdf#page=4).

La Aerolínea «Cielo» está creando una nueva plataforma de Check In, donde cada pasajero puede realizar el proceso de Check In de un vuelo de manera simple y fácil.

Para ello el pasajero deberá ingresar el código de reserva de su Viaje y su apellido, si la reserva es válida, se presentará el vuelo disponible para seleccionar un asiento.

La Reserva contiene un código de reserva, fecha de compra y la información del pasajero, el cual incluye nombre, apellido, pasaporte y edad. Un vuelo tiene un Número de Vuelo, ciudad de origen, ciudad de destino, fecha de vuelo y hora de vuelo. Un vuelo se encuentra disponible para selección de asientos si se encuentran hasta 48 hs antes de la hora de vuelo, esto se conoce como «Ventana Operacional».

El pasajero seleccionará el asiento de preferencia para el vuelo que se encuentre en la Ventana Operacional. Para ello el Vuelo disponible para la selección de Asiento, tiene asociada una lista de todos los asientos del vuelo, donde cada uno posee un Número de Asiento, si es «Pasillo» o «Ventana», si se encuentra en la fila de la de emergencia o no y el estado en que se encuentra (Libre/Ocupado).

Una vez seleccionado el asiento, se confirma la operación y se envía al correo electrónico el boarding pass, el cual tiene la información de la reserva, la información del pasajero, la puerta de embarque y la información del vuelo con el asiento seleccionado por el pasajero.

**Consigna**

1. Desarrollar el diagrama de clases necesario para realizar la interacción «Seleccionar Asiento para Vuelo». **(30)**
2. Realizar el diagrama de interacción para «Seleccionar Asiento para Vuelo». **(40)**
3. Realice el diseño impreso y el diagrama de Warnier del Boarding Pass. **(15)**
4. Realice las pantallas necesarias para que el pasajero pueda realizar la selección de asientos para un vuelo. Incluir diagrama de navegación. **(15)**

## La trampa del enunciado

> [!WARNING] Faltan dos datos que después se usan
> El boarding pass se manda «al **correo electrónico**», pero el pasajero no tiene correo en la lista de datos. Y lleva la «**puerta de embarque**», que tampoco figura en el vuelo. Hay que agregar los dos, o la secuencia no se puede terminar.

## 1. Diagrama de clases

![Diagrama de clases de Aerolínea Cielo](../../assets/diagramas/cielo-clases.svg)

- `Reserva` **\* — 1..\*** `Vuelo`: una reserva puede tener ida y vuelta. Por eso se busca **el que está** en la ventana.
- `Asiento` está compuesto en `Vuelo`: el 11 B de un vuelo no es el 11 B de otro.
- `BoardingPass` une la reserva con el asiento elegido.

## 2. Diagrama de interacción

![Interacción «Seleccionar Asiento para Vuelo»](../../assets/diagramas/cielo-secuencia.svg)

- Son **dos mensajes iniciales** porque en el medio decide el pasajero.
- `estaEnVentana(ahora)` lo contesta el **vuelo**, que conoce su fecha y su hora.
- Cada control que falla es un `break` con su **mensaje**: qué se le dice al pasajero. El de adentro del `loop` devuelve el vuelo apenas lo encuentra; si ninguno sirve, vuelve `nada`.
- Antes de ocupar se vuelve a preguntar `estaLibre()`: entre que se mostró y se eligió, otra persona pudo tomarlo.

## 3. Boarding pass

![Diseño impreso del boarding pass](../../assets/diagramas/cielo-papel.svg)

![Warnier del boarding pass](../../assets/diagramas/cielo-warnier.svg)

- No hay cortes de control: es **un** pasajero, **un** vuelo y **un** asiento. Todo es «1 vez».

## 4. Pantallas y navegación

![Pantallas para elegir el asiento](../../assets/diagramas/cielo-pantallas.svg)

![Diagrama de navegación del check-in](../../assets/diagramas/cielo-navegacion.svg)

- El mapa de asientos respeta el **avión**: filas, pasillo en el medio y la fila de emergencia marcada.
- Los ocupados no se pueden elegir: es prevención de errores.
- El botón repite el asiento elegido.

## Autocorrección

- [ ] Agregué el correo del pasajero y la puerta del vuelo
- [ ] La ventana de 48 horas se controla en la interacción
- [ ] El asiento queda ocupado
- [ ] El boarding pass se crea y se envía
- [ ] El boarding pass impreso tiene todo lo que pide el enunciado

*Fuentes: recuperatorio del primer parcial práctico 2020; convenciones de la cátedra (2026).*
