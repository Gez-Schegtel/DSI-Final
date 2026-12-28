---
title: "Otros enunciados para practicar"
corto: "Otros enunciados"
subtitle: "Escenarios que circularon junto con los exámenes"
---

> [!IMPORTANT] Para qué sirven
> Son enunciados **completos** que estaban en las carpetas de finales y parciales, pero sin la consigna del examen o tomados de una guía. Usá con ellos la consigna del final: casos de uso, una descripción, tres CRC, clases, secuencia y una pantalla.
>
> Cuando termines, controlá con [Qué descuenta la cátedra](que-descuentan.md).

## Cupón3: venta de cupones

Es el «Escenario 1» de la [colección de escenarios](../../material/examenes/escenarios.pdf) de la materia.

Media3 es una empresa de marketing que desea expandirse. Se dedican al marketing directo, creando bases de datos con los datos personales y ubicación de los clientes. Cupón3 se dedicará a la venta de cupones.

- **Anunciar cupón:** Primero, un comercio debe ponerse en contacto con el personal de la empresa para dejar asentados sus datos comerciales y a partir de ahí poder anunciar sus cupones, que antes de ser publicados deben ser validados por Cupon3. El comercio publica un cupón, que generalmente tiene ofertas y descuentos. La información que los cupones tienen es la siguiente: descuento y ahorro; costo del cupón; condiciones de compra; fecha de vencimiento.
- **Comprar cupón:** Las ofertas llegan por correo electrónico a los clientes que estén suscriptos al boletín diario, y los clientes pueden ingresar en la oferta por medio de un enlace. El cliente puede comprar directamente un cupón. Previamente deberá estar registrado en el sitio. Las formas de pago son mediante tarjeta de crédito u otros medios. Un cupón puede tener una cantidad mínima de clientes necesarios para estar activo. Si no se alcanza esa cantidad se da de baja el cupón.
- **Canjear y enviar cupón:** el cupón se envía por mail y puede canjearse en línea o en el comercio. Los comercios pueden hacer el seguimiento de los cupones mediante un número identificador (NUC).
- **Pago a la empresa:** la empresa se queda con un porcentaje de la venta y lo restante se lo transfiere al comercio.

**Consigna para practicar**: diagrama de casos de uso; describir y realizar *Comprar cupón*; página «Oferta del día».

> [!TIP] Pistas
> - **Actores**: Internauta, Cliente, Comercio, Personal de Cupón3, Entidad financiera y **Tiempo**, que envía el boletín y da de baja los cupones que no llegaron al mínimo.
> - `Cupón` (la oferta) y `CupónVendido` (el que tiene NUC y dueño) son **dos clases**.
> - El estado del cupón (pendiente, publicado, activo, vencido, dado de baja) es buen candidato para una **máquina de estados**.

![Diagrama de casos de uso de Cupón3](../../assets/diagramas/cup-cu.svg)

## Compañía de seguridad

Original: [enunciado](../../material/practica/objetos-y-secuencias.pdf#page=9).

Es el «Escenario 4» de la misma colección.

Una compañía de seguridad tiene una serie de centrales de alarma distribuidas por zonas dentro de una ciudad. Cada central de alarma está conectada con una serie de edificios. Dentro de cada edificio se dispone de dos tipos de alarmas: alarma de incendios y alarma de robo. Cada alarma está conectada con una serie de sensores (de robo y de fuego). Cuando se activa un sensor de fuego, la alarma correspondiente suena y la compañía de seguridad avisa a los bomberos y a la policía, mientras que si se activa un sensor de robo se avisa únicamente a la policía.

**Consigna**: tarjetas CRC y diagrama de clases. Para practicar más, el diagrama de secuencia de «se activa un sensor de fuego».

> [!TIP] Pistas
> - La cadena es **sensor, alarma, edificio, central y compañía**. Cada uno conoce al siguiente y le pasa el aviso: el sensor no llama a los bomberos.
> - Los dos tipos de alarma solo difieren en **a quién se avisa**. Con herencia, cada hija redefine `avisar()`. Con una clase `TipoAlarma` que conoce sus `Organismo`, sumar una ambulancia es cargar un dato y no programar otra clase.
> - Que la alarma se entere cuando un sensor se activa es un **Observer**.
> - `Alarma` cambia de comportamiento según esté desactivada, en espera o sonando: sirve para una **máquina de estados**.

## Venta de automotores

Original: [enunciado](../../material/practica/objetos-y-secuencias.pdf#page=13) y [clases de estudiantes](../../material/practica/objetos-y-secuencias.pdf#page=17).

Se trata de una empresa de venta de automotores de segunda mano con las siguientes características: Los coches los suministran distintos proveedores, nos interesa conocer la marca, modelo, matrícula, precio de compra, de venta. Los coches pueden ser turismos, industriales y todo terrenos. Además pueden necesitar ser reparados, por lo que se debe tener un control de las reparaciones hechas, que pueden ser mecánicas, eléctricas o de chapa. En la empresa habrá dos tipos de vendedores: Asalariados y por comisión. De los asalariados nos interesa saber también el salario y de los que van con comisión los coches que han vendido. Además se tendrá un control de los clientes, tanto de los que han comprado un coche, como de los interesados en algún tipo de coche que podrán hacer reservas. Los coches pueden estar en distintas exposiciones, y debemos saber en todo momento donde se encuentra cada coche.

Se necesitan operaciones para realizar una venta de un coche, para reparar los coches que los necesiten, para comprar nuevos coches a los proveedores, etc. También interesa tener operaciones que nos devuelvan que cliente compró un cierto coche, que se realicen listados de los coches que se encuentran en stock en un momento dado.

**Consigna**: diagrama de clases, tarjetas CRC y diagrama de secuencia de una venta.

> [!TIP] Pistas
> - Turismo, industrial y todo terreno **no agregan nada**: van como `TipoCoche`, no como subclases. Los vendedores sí se distinguen: uno tiene *salario* y el otro, *comisión*.
> - La exposición donde está el coche **cambia**: si hay que saber por dónde pasó, hace falta `Ubicación` con fechas.
> - «Qué cliente compró este coche» se resuelve si `Venta` conoce coche, cliente, vendedor, fecha e importe.

## Hoja de ruta de una fábrica de muebles

Original: [una resolución de estudiantes](../../material/practica/casos-de-uso-resueltos.pdf#page=6).

El dueño de una fábrica de muebles metálicos quiere organizar la forma de trabajo introduciendo entre otras mejoras a su sistema, la generación de hojas de ruta para las operaciones diarias.

La mecánica que tienen en mente consiste en que el jefe de taller diariamente visualice los pedidos para poder satisfacerlos, estos se componen de diferentes tipos de muebles (armarios, mesas, sillas, etc), cada uno de estos cuenta con un conjunto de tareas estándar (plantilla de tareas) que son cargadas a la hoja de ruta para evitar su relleno desde cero una y otra vez. De acuerdo con las especificaciones del pedido se agregan, modifican o borran tareas indicándose además su duración, finalmente se asignan uno o más operarios disponibles para que efectúen el trabajo requerido, automáticamente se calcula el tiempo total estimado, y se imprimen las copias necesarias. Cabe aclarar que las tareas están relacionadas con diferentes secciones del taller y cada operario pertenece a una de estas secciones.

El jefe de taller mencionó que sería muy útil realizar un control posterior a la jornada, donde cada operario busca su hoja de ruta y marca las tareas que fueron completadas.

El dueño también requiere la implantación de la carga de pedidos entonces pueden ser controlados de manera más eficiente, ya que cada pedido puede contar con más de un tipo de mueble, y llevar varios días para completarlo.

**Consigna**: diagrama de casos de uso y descripciones, con camino estándar y alternativos.

> [!TIP] Pistas
> - **Actores**: Jefe de taller, Operario y quien carga los pedidos.
> - Casos: *Generar hoja de ruta*, *Marcar tareas completadas*, *Registrar pedido*, *Administrar plantillas de tareas*.
> - Alternativos de *Generar hoja de ruta*: el mueble no tiene plantilla; no hay operarios disponibles en esa sección.
> - `TareaEstándar` (la de la plantilla) y `Tarea` (la de esa hoja, con duración y operario) son **dos clases**: la segunda se copia de la primera.
> - Está en las guías, resuelto: [casos de uso y descripciones](../guias/4-casos-de-uso.md#ejercicio-6-fabrica-de-muebles) y [realización](../guias/5-realizacion.md#ejercicio-3-armar-hoja-de-ruta).

## Expensas de las torres CIEL

La administración de las torres de edificios «CIEL» considera necesario llevar un registro de los pagos de las expensas realizados por los habitantes del mismo. El edificio está dividido en tres torres: A, B y C. Cada torre cuenta con diferentes cantidades de departamentos por piso; por lo cual un departamento se diferencia de otro por su torre, piso y número de departamento. Los departamentos se diferencian entre sí por tener o no balcón y baulera. El edificio también cuenta con cocheras, las cuales se identifican con un número y pueden tener diferentes ubicaciones en el predio del edificio: delantera, medio o trasera; y se caracterizan por estar cubiertas o no.

Tanto los departamentos como las cocheras cuentan con un número de Unidad Funcional el cual tiene una dimensión y un coeficiente que se obtiene a partir de la dimensión de la unidad funcional y su ubicación. Este coeficiente sirve luego para obtener el fondo de reserva, monto que forma parte de la expensa. Para el cálculo de la expensa se tienen en cuenta las características particulares de cada unidad funcional; los datos necesarios son: expensa pura, agua, fondo de reserva y gas. Esto se debe calcular mensualmente.

Es importante registrar también la fecha de vencimiento, la fecha de pago y los intereses que se deben calcular por pago fuera de término; el cual está establecido actualmente según los siguientes parámetros: del día 11 al 20 del mes es de 0,5%; del 21 al 31 es de 1% adicional y fuera del mes, 1,5 %.

Se considera necesario contar con datos de los dueños de las unidades funcionales como ser: nombre y apellido, teléfono fijo y celular; como así también la fecha de adquisición del inmueble. En caso de que la unidad funcional sea alquilada es preciso registrar datos del inquilino: nombre y apellido, teléfono fijo y celular, fecha de inicio del contrato, y si cuenta con autorización del dueño para asistir a las reuniones de consorcio. Cabe aclarar que la expensa va a nombre del dueño y puede ser pagado tanto por el dueño como por el inquilino, esto es un acuerdo interno entre ellos.

**Consigna**: construya el diagrama de clases completo, analice qué tipos de relaciones puede aplicar en cada caso, use su criterio para completar atributos y métodos más importantes. Derive el pseudocódigo a partir del diagrama, sin implementar los métodos.

> [!TIP] Pistas
> - `UnidadFuncional` es **abstracta**, con `Departamento` y `Cochera` como hijas: acá la herencia se justifica, porque cada una calcula su coeficiente distinto. Es **polimorfismo**.
> - `Alquiler` es una clase entre la unidad y el inquilino: guarda inicio, fin y si puede asistir a las reuniones.
> - Los tramos de interés **cambian**: una clase `TramoInterés` (desde, hasta, porcentaje) evita dejarlos escritos en el código.
> - Está resuelto, con diagrama y código, en la [guía 2](../guias/2-clases.md#ejercicio-7-administracion-de-edificios-ciel).

## De los que solo queda la resolución

Aparecieron en los cuadernos sin el enunciado. Van como ejercicio inverso: escribí el escenario que los explicaría.

- **Registrar local** en un sistema de reservas. Lo inicia el *Referente del local*. El sistema pide datos, reservas y capacidad, y métodos de pago; consulta al *Sistema municipal* si el local está **habilitado**; ofrece un paquete de membresía y confirma. Alternativos: datos incompletos, local sin habilitación.
- **Añadir recorridos preferidos** en una aplicación de subte: línea de origen y destino, horario y, si hace falta, la combinación.
- **Reasignar turno** en un instituto cardiológico. Lo inicia el *Médico*, ya autenticado. Pide sus turnos de una fecha, elige uno y la hora; el sistema busca qué médicos están disponibles; el médico elige uno y confirma; el sistema guarda el turno nuevo y elimina el anterior. Se repite por cada turno y termina con la lista de los reasignados. Pensá los alternativos: que no haya nadie disponible y que otro ocupe el lugar antes de confirmar.
- **T-Txteo**, preexamen de 2020: mensajería interna. Un *Empleado* envía un *Mensaje* a entre 1 y 1000 destinatarios. De cada recepción se guarda cuándo llegó y si se leyó: es una clase entre el mensaje y el empleado. La operación pedida era `obtenerMensajesNoLeidos()`. Pista: entre `Empleado` y `Mensaje` hay **dos** asociaciones, *envía* y *recibe*; `estaLeido` y la fecha son de la segunda, porque cada destinatario lo lee por su cuenta.

*Fuentes: documento «Escenarios - Diseño de Sistemas» (escenario 1) y «automotores», de la carpeta «Material para final» que comparten los estudiantes; escenario 4, de un cuaderno de práctica de objetos; guías de TP 5, «Introducción a la orientación a objetos», y 7, «Modelado de casos de uso» (2015); cuadernos de práctica y preexamen de 2020. Las pistas son propias.*
