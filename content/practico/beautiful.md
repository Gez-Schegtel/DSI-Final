---
title: "Final Beautiful: turnos de una estética"
corto: "Beautiful, 2021"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> Datos que **cambian según lo que se elige** (cada servicio pregunta otra cosa) y un **informe impreso** en lugar de pantallas. El enunciado es la transcripción de una foto del examen: el archivo se llama «diseño3-8», así que es probable que sea del 3 de agosto de 2021, pero la fecha no figura en la hoja. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/final-beautiful.pdf).

La estética «Beautiful» requiere una aplicación que le permita a sus clientes realizar consultas en línea, reservar turnos para los diferentes servicios con los que cuentan (depilación, limpieza de cutis, perfilado, belleza de manos y pies, entre otros). La reserva de turnos y las consultas podrán realizarlo aquellos clientes que se encuentren registrados.

Las consultas en línea con los especialistas podrán realizarse en horarios de 9 a 12 y de 16 a 20. Al iniciar, deberá seleccionar qué tipo de consulta que se quiere realizar, indicar la forma de pago en la que se realizará el pago de la consulta (transferencia, tarjeta de crédito). Una vez realizado esto, se habilitará el chatbox para iniciar la consulta.

La reserva de turnos para los servicios de la estética se puede realizar en cualquier momento. Para poder realizarlo deberá seleccionar el servicio que se quiere tomar, completar las observaciones al servicio (por ejemplo, si es alérgica a algún producto, si no lo sabe también debería indicarlo), características solicitadas según el tipo de servicio (en caso de que sea depilación deberá indicarse la zona de cuerpo a depilar; para belleza de manos si se realizará esmaltado común, semipermanente, kapping o esculpida; perfilado con o sin tinte; etc). De acuerdo con el servicio seleccionado también deberá habilitarse los turnos disponibles. Seleccionar día y horario. El turno quedará definitivamente reservado cuando al menos se haga el pago del 50 % del servicio requerido.

El cliente podrá habilitar el servicio de aviso del turno asignado, de esta manera recibirá en su celular o correo electrónico (según haya seleccionado) la confirmación del turno y el aviso de su próximo turno. También, el cliente podrá consultar los servicios que se realizó y entre los datos a mostrar deberá indicarse el tiempo transcurrido de cada uno de los servicios.

Desde la aplicación, el administrador podrá ver los turnos y realizar las asignaciones a los especialistas correspondientes. También, podrá requerir informes: servicios realizados mensualmente por tipo de servicio, con los totales correspondientes; servicios realizados por *[el renglón está cortado en la foto: especialista, entre otros]*.

**Consigna**

1. Modelado de casos de uso:

   a. Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(12)**

   b. Describir el caso de uso «Reservar servicio», incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso «Reservar servicio»:

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(30)**

3. Realice el diseño de informe impreso para los turnos realizados en un mes indicando el cliente al que se atendió y la fecha exacta, discriminado por tipo de servicio, indicando totales por servicio y general. **(12)**

Al finalizar suba la resolución completa en formato PDF.

## La trampa del enunciado

> [!WARNING] «Características según el tipo de servicio» no son atributos de Reserva
> Si a `Reserva` le ponés `zonaCuerpo`, `tipoEsmaltado` y `conTinte`, cada reserva tiene casi todo vacío, y agregar un servicio obliga a cambiar la clase. Quien sabe **qué hay que preguntar** es el **Servicio**, por medio de `Caracteristica`. Quien guarda **qué contestó** el cliente es la **Reserva**, por medio de `DetalleReserva`.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Beautiful](../../assets/diagramas/bea-cu.svg)

- **Tiempo** dispara *Enviar aviso de turno*: nadie lo pide en el momento, llega la hora.
- **Entidad de pago** está en los dos casos de uso que cobran. La cátedra la reclama siempre que hay un pago.
- *Pagar seña* no es un caso de uso: sin pago no hay reserva, así que es un **paso** de *Reservar servicio*.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Reservar servicio»**

**Actor:** Cliente. **Actor secundario:** Entidad de pago.

**Precondición:** el cliente está autenticado. Hay servicios con turnos cargados.

**Poscondición:** la reserva queda registrada, el turno ocupado y pagado al menos el 50 % del servicio.

**Camino estándar**

1. El cliente indica que quiere reservar un servicio.
2. El sistema muestra los servicios con su precio y su duración.
3. El cliente elige un servicio.
4. El sistema solicita las observaciones y las características propias de ese servicio.
5. El cliente ingresa las observaciones y las características.
6. El sistema muestra los días y horarios disponibles.
7. El cliente elige día y horario.
8. El sistema muestra el resumen con el precio y la seña mínima, y solicita la forma de pago y el monto.
9. El cliente ingresa la forma de pago, el monto y los datos del pago.
10. El sistema le pide el cobro a la entidad de pago.
11. La entidad aprueba el pago y devuelve el número de transacción.
12. El sistema registra la reserva y muestra su número.

**Caminos alternativos**

**6.a No hay turnos disponibles para el servicio**

1. El sistema informa que no hay turnos y ofrece otro servicio.
2. Ir a 2.

**9.a El monto es menor que la seña mínima**

1. El sistema informa el mínimo a pagar.
2. El cliente cambia el monto.
3. Ir a 10.

**11.a La entidad rechaza el pago**

1. El sistema informa que el pago no se aprobó y que el turno todavía no está reservado.
2. Ir a 8.

## 2a. Tarjetas CRC

![Tarjetas CRC de Servicio, Turno y Reserva](../../assets/diagramas/bea-crc.svg)

## 2b. Diagrama de clases

![Clases que realizan «Reservar servicio»](../../assets/diagramas/bea-clases.svg)

- `Turno` es un horario con un sí o no: la cátedra recomienda modelar los turnos como **espacios de tiempo** que están libres u ocupados.
- `Pago` es una clase aparte de `FormaPago`: la forma ya está cargada y la usan muchos pagos. El pago guarda la fecha, el monto y el **número de transacción**.
- `Reserva` **1 — 1..\*** `Pago`: se puede pagar la mitad ahora y el resto después.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Reservar servicio»](../../assets/diagramas/bea-secuencia.svg)

**`ref` Buscar turnos libres**

![Buscar los turnos libres del servicio](../../assets/diagramas/bea-ref-turnos.svg)

**`ref` Registrar reserva**

![Registrar la reserva, su detalle y su pago](../../assets/diagramas/bea-ref-registrar.svg)

- Primero se cobra y después se registra: «el turno quedará definitivamente reservado cuando se haga el pago».
- `cli` es el cliente autenticado; lo sabe el controlador de sesión.
- La seña la calcula el **Servicio**, que conoce su precio.

## 3. Informe impreso

![Diseño impreso de los turnos realizados en un mes](../../assets/diagramas/bea-papel.svg)

No lo piden, pero el Warnier ayuda a verificar que no falte ningún corte:

![Warnier del informe de turnos realizados](../../assets/diagramas/bea-warnier.svg)

- «Discriminado por tipo de servicio» quiere decir que el servicio es el **corte de control**: lleva su encabezado y su total.
- El mes y el año van en la cabecera porque son el **filtro**, no un dato de cada fila.
- `X(30)` es texto de hasta 30 caracteres; `9(4)`, un número de hasta 4 cifras.
- El papel necesita número de página y fecha de emisión. Un informe en pantalla, no.

## Autocorrección

- [ ] La entidad de pago está en el diagrama, en la secuencia y en las clases
- [ ] Las características salen del servicio elegido
- [ ] La reserva se registra después del pago
- [ ] El pago guarda el número de transacción
- [ ] El informe tiene total por servicio y total general

*Fuentes: foto del final «Beautiful» («diseño3-8»), de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026) y correcciones de parciales de 2021.*
