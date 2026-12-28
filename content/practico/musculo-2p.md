---
title: "Segundo parcial 2021: Músculo, contratar suscripción"
corto: "2.º de 2021: Músculo"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Es el único examen **práctico** con la **clave oficial** de Moodle y los comentarios de la cátedra. Además de hacer, hay que **corregir** un diagrama ajeno. Se hizo en línea, en unos 95 minutos. Las preguntas y los puntos son literales; donde dice «clave» es la respuesta oficial, y el resto es solución propia.

## Enunciado

Original: [enunciado y revisión](../../material/examenes/2p-2021-musculo.pdf), [otra revisión, con puntaje](../../material/examenes/2p-2021-musculo.pdf#page=13), [una con los comentarios de la cátedra](../../material/examenes/2p-2021-musculo.pdf#page=26) y [diagramas corregidos](../../material/examenes/2p-2021-musculo.pdf#page=34). De estudiantes: [una resolución](../../material/examenes/2p-2021-musculo.pdf#page=37).

La empresa Músculo, es una empresa dedicada al streaming de videos de series de ejercicios en la Web. Cualquier persona puede ingresar a la web de la empresa y visitar sus secciones, y ver videos cortos ejemplos de cada serie que se encuentra disponible. Ahora bien, si una persona quisiera unirse a una serie deberá estar registrado en el Sistema y con una Suscripción activa. Los clientes pueden suscribirse, las mismas tienen un precio, el estado de la suscripción ('Activa', 'Inactiva'), y el tipo de suscripción, las cuales pueden ser: anual, semestral y mensual. Al momento de registrarse se solicitan datos tales como: apellido y nombre, DNI, teléfono de contacto, email y contraseña. También se solicitará que se ingrese peso, altura y si realiza actividad física, como así también cuál es el objetivo por el cual se quiere registrar y comenzar a realizar actividad física (pérdida de peso, aumento de masa muscular). Esto permitirá enviar recomendaciones desde el sistema.

En la sección de series, cada una tiene disponible una lista de rutinas y un nivel asociado, los cuales pueden ser, Principiante, Medio y Avanzado. También, cada Serie tiene, un Nombre de la Serie, una categoría a la cual pertenece y la duración en días, es decir una Serie, puede durar 10 días, 20 días, etc. Cada serie está a cargo de un instructor. El instructor es dado de alta por el administrador del sistema. De cada instructor se tiene un nombre y apellido, una descripción biográfica, las series en las cuales participa con alguna rutina. Los instructores son los encargados de levantar las series de ejercicios. Las rutinas tienen una descripción breve sobre lo que trata la rutina, una descripción breve del beneficio obtenido con ella, un video con la rutina, el equipamiento necesario para llevarlo a cabo.

El usuario que se ha unido a una serie puede requerir asesoramiento personalizado en caso de que tenga dudas sobre los ejercicios que se realiza, para lo cual deberá solicitar asesoramiento indicando al menos dos posibles fechas con día y hora para realizar la consulta. El instructor debe verificar su disponibilidad y confirmar una de las fechas propuesta por el usuario.

El usuario puede salirse de una serie, ya sea seleccionando «Dejar la Serie» en el menú de usuario, o uniéndose a otra serie. A su vez, el usuario puede ver su progreso y exportarlo en pdf. Este seguimiento, presenta las Series realizadas en un periodo de tiempo, el título de la rutina, la duración del video de la rutina, la fecha de realización de la rutina, y si la finalizó.

El instructor tiene la posibilidad de visualizar las series que tiene a cargo, y los usuarios que siguen las series, como así también el avance de cada uno de ellos. El administrador del sitio web gestiona las altas y bajas de los instructores. La baja de instructores se da cuando se lo desafecta de las series a las que estaba asignado. El administrador es el encargado de cargar los videos cortos y mensualmente genera informes de nuevos usuarios registrados y usuarios unidos a series.

**1. (7)** El siguiente es el DCU del escenario propuesto. Empareje los actores con sus casos de uso.

![Diagrama de casos de uso con cuatro casos sin nombre](../../assets/diagramas/mus2-cu-dado.svg)

- Actores: Administrador, Cliente, Internauta, Instructor y *Otro actor*.
- Para elegir: *Generar informes*, *Unirse a serie*, *Registrar*, *Visualizar Seguimiento* y *(No corresponde)*.

**2. (3)** Dado el DCU propuesto en la pregunta anterior. El CU «Autenticar» es iniciado por el actor:

- Es necesario tener un nuevo actor
- Internauta
- Administrador
- Instructor
- Cliente

**3. (2)** A continuación se muestra la descripción del CU «Contratar suscripción». Indicar la precondición y postcondición correcta.

1. El cliente selecciona la opción «Contratar suscripción»
2. El sistema muestra las opciones de suscripción con sus respectivos precios
3. El Cliente selecciona una opción
4. El sistema muestra las opciones de forma de pago
5. El Cliente selecciona tarjeta de crédito
6. El sistema solicita los datos de la tarjeta (número, nombre titular, fecha de vencimiento, código de seguridad)
7. El Cliente ingresa los datos solicitados
8. El sistema valida los datos y confirma la suscripción
9. Fin del CU

| Opción | Precondición | Postcondición |
|:---|:---|:---|
| a | Cliente registrado y seleccionado la opción «Contratar suscripción» | Suscripción realizada |
| b | Seleccionado la opción «Contratar suscripción» | Cliente registrado y con suscripción realizada |
| c | Cliente registrado | Suscripción realizada |
| d | No tiene | Cliente registrado y con suscripción realizada |

**4. (6)** Describir 2 caminos alternativos para el CU «Contratar suscripción».

**5. (8)** Realizar la descripción del camino estándar del CU «Registrarse».

*Las preguntas 6 a 9 son sobre este dibujo:* se plantea el siguiente Diagrama de Clases para la realización del CU «Contratar Suscripción».

![Diagrama de clases con errores que daba el examen](../../assets/diagramas/mus2-dado.svg)

**6. (3)** Las clases que NO están involucradas en la realización del CU son:

- FormasDePago
- Músculo
- Cliente
- SuscripcionCliente
- CtrlRegistrar
- Suscripción
- Administrador
- Instructor
- UIRegistrar

**7. (5)** Teniendo en cuenta el diagrama de clases, especifique los errores (si los hay) vinculados a los atributos.

**8. (8)** Agregar (si faltasen) los métodos que se consideren necesarios para la realización del CU «Contratar suscripción», y completar las signaturas de todos los métodos.

**9. (8)** Pasar el diagrama de clases con las clases involucradas (solo clases, sin métodos ni atributos) y agregar, corregir o eliminar las relaciones entre las clases. Agregar los elementos que falten.

**10. (8)** Realizar la tarjeta CRC para 2 clases entidad involucradas en la realización del CU «Contratar suscripción».

**11. (28)** Confeccionar el Diagrama de secuencia para la realización del CU «Contratar suscripción» y subirlo en formato PDF.

**12. (8)** Si se quisiera implementar un aviso a los clientes con recomendaciones de que hay nuevos videos cargados que son de su preferencia, ¿qué patrón utilizaría?

- Proxy
- Observer
- Singleton
- Factory Method
- Composite

**13. (6)** Dada la siguiente descripción de un módulo, elija el nivel de cohesión que mejor se adapta: *Se reinician las variables de la aplicación para que no queden datos del proceso que se ha finalizado.*

- Funcional
- Lógico
- Temporal
- Procedural

## Preguntas 1 a 3

![Diagrama de casos de uso completo](../../assets/diagramas/mus2-cu.svg)

1. **Clave**: Internauta → Registrar. Cliente → Unirse a serie. Instructor → Visualizar seguimiento. Administrador → Generar informes. Otro actor → no corresponde.
2. **Clave**: **Internauta**. Antes de autenticarse, la persona todavía no es cliente, instructor ni administrador para el sistema.
3. **Clave**: precondición, **cliente registrado**; poscondición, **suscripción realizada** (la opción c). «Seleccionado la opción» no es una precondición: es el paso 1. Y «cliente registrado» no es una poscondición: ya lo era antes de empezar.

## Preguntas 4 y 5: descripciones

**4. Dos alternativos de «Contratar suscripción»**

**8.a La entidad no autoriza el pago**

1. El sistema informa que el pago no se aprobó.
2. El cliente ingresa otra tarjeta.
3. Ir a 8.

**1.a El cliente ya tiene una suscripción activa**

1. El sistema informa cuál es y hasta cuándo dura.
2. Finaliza el caso de uso.

**5. «Registrarse»**

**Actor:** Internauta. **Precondición:** ninguna. **Poscondición:** el internauta queda registrado como cliente.

1. El internauta indica que quiere registrarse.
2. El sistema solicita los datos personales y de acceso.
3. El internauta ingresa apellido y nombre, DNI, teléfono, correo y contraseña.
4. El sistema verifica que el correo no esté registrado y solicita los datos físicos y el objetivo.
5. El internauta ingresa peso, altura, si realiza actividad física y su objetivo.
6. El sistema muestra el resumen.
7. El internauta confirma.
8. El sistema registra al cliente e informa que quedó registrado.

> [!TIP] Por qué está en dos partes
> A una respuesta la bajaron a 3 sobre 8 por escribir «cliente» en vez de «internauta», no **validar el correo** e ingresar «**todo junto**». A otra, con 7 sobre 8, le anotaron: «debería separarse los datos para poder validar los que son particulares». Separar los pedidos muestra la conversación entre el actor y el sistema.

En la 4, «El cliente selecciona tarjeta de débito. Vuelve al 6» quedó en 4 sobre 6: «**está incompleto**». Un alternativo tiene que contar qué cambia.

## Preguntas 6 a 9: corregir el diagrama de clases

6. **Clave**: Instructor, Administrador, CtrlRegistrar y UIRegistrar. Los dos últimos son del caso de uso *Registrarse*, no de este.
7. **Clave**: los atributos tienen que ser **privados**. En `SuscripcionCliente` sobran `estado`, `idCliente`, `idSuscripcion` y `formaPago`: **ya los da la relación** con las otras clases.
8. Hacen falta los que usa la secuencia, con sus parámetros. «Get y set para todos» lo calificaron con 2 sobre 8: *incompleto*.
9. Correcciones de la cátedra: **falta la clase `Pago`**, faltan nombres en las relaciones, `Suscripcion` y `FormaPago` tienen que estar vinculadas con `Musculo`, y el control y la interfaz deben llevar el **nombre del caso de uso** que se realiza.

![Diagrama de clases corregido y completo](../../assets/diagramas/mus2-clases.svg)

En la pregunta 9 van solo los nombres de las clases y las relaciones; acá está completo para que sirva también para la 8.

## Pregunta 10: tarjetas CRC

![Tarjetas CRC de SuscripcionCliente y Cliente](../../assets/diagramas/mus2-crc.svg)

**Observaciones reales.** «Otorga suscripciones a clientes: no es responsabilidad de la clase», sobre `Musculo`. «¿Visualizar su progreso?», sobre `Cliente`: eso lo hace la persona, no el objeto.

## Pregunta 11: secuencia

![Secuencia del camino estándar de «Contratar suscripción»](../../assets/diagramas/mus2-secuencia.svg)

**`ref` Registrar suscripción**

![Registrar la suscripción y su pago](../../assets/diagramas/mus2-ref-registrar.svg)

**Observaciones reales de la cátedra sobre esta secuencia**

- «**¿Y la entidad bancaria?**» El pago lo autoriza alguien de afuera.
- «El que sabe cómo contratar es **control**. Una clase entidad no puede dirigir a control.»
- «**¿Cómo sabe que este es el cliente?**» Se le pide al controlador de sesión.
- «¿Dónde se solicita?» la forma de pago. «¿De dónde obtiene esto?»
- «¿Devuelve una respuesta a un objeto que no lo invocó?»
- «Falta **registrar** Pago.»

## Preguntas 12 y 13

12. **Clave**: **Observer**. Los clientes se suscriben y se les avisa a todos cuando algo cambia. Ver [patrones](../teoria/6.1-patrones-de-diseno.md).
13. **Clave**: **Temporal**. Lo único que une a esas acciones es que se hacen **en el mismo momento**. La pregunta es de diseño estructurado, pero los [tipos de cohesión](../teoria/3.3-solid-y-grasp.md#tipos-de-cohesion-de-peor-a-mejor) se siguen preguntando en el oral.

## Autocorrección

- [ ] Autenticar lo inicia el internauta
- [ ] Saqué los atributos que repiten una relación
- [ ] Existe la clase `Pago`, con el número de transacción
- [ ] La entidad financiera participa en la secuencia
- [ ] Ninguna entidad le da órdenes al control
- [ ] `UI` y `CTRL` llevan el nombre del caso de uso

*Fuentes: revisión del segundo parcial práctico del 17 de noviembre de 2021 en el Campus Virtual y entregas corregidas, de la carpeta «Material para final» que comparten los estudiantes.*
