---
title: "Segundo parcial 2015: distribuidora de pinturas"
corto: "2.º de 2015: Pinturas"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Otro con la **estructura del final**: casos de uso, descripción, CRC, clases, secuencia y estados. El enunciado es literal. La parte teórica (20 puntos) está en [exámenes de teoría](../examenes/teoricos.md). La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [foto del enunciado](../../material/examenes/2p-2015-pinturas.pdf) y [una descripción de estudiantes](../../material/examenes/2p-2015-pinturas.pdf#page=2).

Una empresa de distribución de pinturas pretende implementar un sistema de información que le permita agilizar las actividades diarias. La idea de la empresa es contar con un sistema web a través del cual puedan realizarse los pedidos. El procedimiento sería un referente de una pinturería, que tiene usuario registrado, debería ingresar al sistema para realizar un pedido de pinturas. El sistema debería mostrarles las opciones en cuanto a marca, colores y calidad de las pinturas que comercializa y el precio estimado. El referente al seleccionar los ítems de su pedido debe indicar una prioridad, la cual puede ser: alta (en 2 días), media (en 5 días) y baja (en 10 días). Además deberá indicar la cantidad expresada en número de latas. El sistema deberá mostrar el total del pedido solicitado y el referente deberá confirmar la operatoria. Además, deberá incluir la forma de pago que podrá ser a través de cuenta corriente (si posee una) o de pago contra entrega, la cual deberá realizarse en efectivo.

Desde la empresa es necesario que el encargado pueda agregar nuevas pinturas con sus descripciones, actualizar precios y aprobar los pedidos total o parcialmente. Los pedidos serán aprobados de acuerdo a la cantidad disponible en stock, en caso de que no haya disponibilidad de alguno de los ítems se deberá marcar el pedido como incompleto e informar al referente de la pinturería. Cuando se recibe la notificación de pedido parcial, el referente podría rechazar el pedido completo, por lo cual se cancelaría el mismo. Una vez que el pedido está aprobado parcial o completamente, éste es atendido por el despachador que es el encargado de preparar el envío del pedido. Una vez que el pedido ha sido efectivamente entregado, el despachador deberá actualizar el estado del pedido como entregado.

El referente de una pinturería podría ingresar a visualizar el historial de pedidos realizados y los estados de los mismos; como así también el estado de cuenta de su pinturería. El encargado de la distribuidora de pinturas requiere quincenalmente la generación de informes de stock para realizar los pedidos a los proveedores.

**Consigna**

1. Confeccione el diagrama de casos de uso del sistema. **(10)**
2. Realice la descripción del caso de uso «Realizar pedido», incluyendo el camino estándar, caminos alternativos más importantes y la descripción de uno de ellos. **(10)**
3. Realización del caso de uso «Realizar pedido»:

   a. Confeccionar 4 tarjetas CRC. **(10)**

   b. Desarrollar el diagrama de clases UML, especificar sus atributos y operaciones. **(18)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(20)**

4. Elabore el diagrama de estados de «pedido». **(12)**

## La trampa del enunciado

> [!WARNING] La prioridad es de cada ítem
> «Al seleccionar **los ítems** de su pedido debe indicar una prioridad»: un pedido puede tener una pintura urgente y otra no. La prioridad y la cantidad de latas van en `ItemPedido`, no en `Pedido`.

## 1. Diagrama de casos de uso

![Diagrama de casos de uso de la distribuidora de pinturas](../../assets/diagramas/pin-cu.svg)

- La **empresa** no es un actor: los actores son el encargado y el despachador.
- *Administrar pinturas* reúne «agregar» y «actualizar precios».

## 2. Descripción del caso de uso

**Descripción de caso de uso: «Realizar pedido»**

**Actor:** Referente de la pinturería. **Precondición:** el referente está autenticado. Hay pinturas cargadas. **Poscondición:** el pedido queda registrado como pendiente de aprobación.

1. El referente indica que quiere realizar un pedido.
2. El sistema muestra las pinturas con su marca, color, calidad y precio estimado, y las prioridades.
3. El referente elige una pintura, una prioridad y la cantidad de latas.
4. El sistema agrega el ítem y muestra el total. *(Los pasos 3 y 4 se repiten por cada ítem.)*
5. El referente indica que terminó.
6. El sistema muestra el resumen y solicita la forma de pago.
7. El referente elige la forma de pago y confirma.
8. El sistema registra el pedido e informa su número.

Alternativos: **3.a La cantidad supera el stock**, **5.a El pedido no tiene ítems** y **7.a El referente quiere cambiar un ítem**.

**3.a La cantidad supera el stock**

1. El sistema informa cuántas latas hay y que el pedido podría aprobarse incompleto.
2. El referente confirma o cambia la cantidad.
3. Ir a 4.

## 3a. Tarjetas CRC

![Tarjetas CRC de Pedido, ItemPedido, Pintura y Pintureria](../../assets/diagramas/pin-crc.svg)

## 3b. Diagrama de clases

![Clases que realizan «Realizar pedido»](../../assets/diagramas/pin-clases.svg)

- `CuentaCorriente` es **0..1**: «si posee una».
- `aprobado` está en cada **ítem**: la aprobación puede ser parcial.
- `Prioridad` lleva los **días**: si cambian, no hay que tocar el código.

## 3c. Diagrama de secuencia

![Secuencia del camino estándar de «Realizar pedido»](../../assets/diagramas/pin-secuencia.svg)

**`ref` Registrar pedido**

![Registrar el pedido con sus ítems](../../assets/diagramas/pin-ref-registrar.svg)

- `getFormasPago(pint)` recibe la pinturería porque la cuenta corriente depende de ella. `pint` es la del referente autenticado.
- El total se recalcula en cada vuelta: «el sistema deberá mostrar el total».

## 4. Estados de «pedido»

![Máquina de estados del pedido](../../assets/diagramas/pin-estados.svg)

- El mismo evento (`aprobar`) lleva a dos estados: lo decide la **guarda**.
- «Informar al referente» es el **efecto** de la transición.
- «Incompleto» puede seguir (se atiende igual) o terminar cancelado.

## Autocorrección

- [ ] La prioridad y la cantidad están en el ítem
- [ ] La cuenta corriente es opcional
- [ ] La secuencia repite la carga de ítems
- [ ] «Incompleto» tiene dos salidas
- [ ] Ningún estado es una acción («aprobando»)

*Fuentes: segundo parcial 2015 (fotos del material de otros años); convenciones de la cátedra (guías 3 y 4, 2026).*
