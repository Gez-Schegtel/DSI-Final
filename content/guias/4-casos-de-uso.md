---
title: "Guía 4: modelado de casos de uso"
corto: "Guía 4: casos de uso"
subtitle: "Diagramas y descripciones, con sus caminos alternativos"
---

> [!IMPORTANT] Cómo usarla
> - El diagrama y la descripción suman **24 puntos** en el final modelo. Son los que menos tiempo llevan.
> - Hacé primero el **ejercicio 2**: encontrar errores ajenos es la forma más rápida de dejar de cometerlos.
> - El 1, el 3 y el 6 siguen en la [guía 5](5-realizacion.md), donde esos mismos casos se llevan hasta la secuencia. Si cambiás la descripción, cambia todo lo demás.
> - Las resoluciones son **propias**. El ejercicio desarrollado de la guía es [«Evaluar docente»](evaluar-docente.md), y el de las diapositivas de 2026, [«Agregar análisis»](agregar-analisis.md).

Para resolver sin ver las respuestas, bajá el original: [guía 4, en PDF](../../material/2026/guia-4-casos-de-uso.pdf).

## Las tres preguntas para reflexionar

El ejemplo desarrollado termina así: «La solución presentada constituye un ejemplo básico de modelado, incluyendo los casos de usos más importantes, sin embargo, surgen las siguientes preguntas»:

- ¿Los alumnos, los docentes y el director se autentican en el sistema?
- ¿Cómo se obtiene la información de ellos?
- ¿Quién actualiza dicha información?

### Resolución

| Pregunta | Respuesta | Qué le agrega al diagrama |
|:---|:---|:---|
| **¿Se autentican?** | Sí: el enunciado habla de usuario y contraseña | «Iniciar sesión», o bien la precondición «el alumno está autenticado». Una de las dos, no las dos |
| **¿Cómo se obtiene su información?** | Del sistema académico de la Facultad, que quedó **fuera del límite** | Un actor secundario, «Sistema académico» |
| **¿Quién la actualiza?** | Alguien tiene que traer las cursadas de cada cuatrimestre | «Actualizar cursadas», de un administrador |

Queda una cuarta que el ejemplo no hace: ¿quién **escribe las preguntas** de la evaluación? El director las habilita, pero alguien las tuvo que cargar antes. Falta «Preparar evaluación».

> [!TIP] Usalas siempre
> Son las que hacen aparecer los casos de uso que el enunciado no nombra. Por cada dato que alguien **consulta**, buscá quién lo **carga**.

## Ejercicio 1. Consultar resultados

Enfóquese en el ejercicio desarrollado como ejemplo y elabore la descripción textual correspondiente a «Consultar resultados».

*El enunciado está en [«Evaluar docente»](evaluar-docente.md#enunciado): «un docente puede acceder a consultar las evaluaciones, en las materias en las cuales está a cargo».*

### Resolución

- **Actor**: Docente.
- **Precondición**: el docente está autenticado.
- **Poscondición**: el docente vio los resultados de la cursada elegida. No cambia ningún dato.

**Camino estándar**

1. El docente indica que quiere consultar resultados.
2. El sistema muestra las cursadas que tuvo a cargo y que ya tienen evaluaciones. De cada una muestra la materia y el año.
3. El docente elige una cursada.
4. El sistema muestra cuántos alumnos respondieron y, por cada pregunta, cuántas veces se eligió cada respuesta.

**Caminos alternativos**

**2.a Ninguna de sus cursadas tiene evaluaciones**

1. El sistema informa que todavía no hay resultados.
2. Finaliza el caso de uso.

**4.a La evaluación de esa cursada sigue abierta** (supuesto)

1. El sistema informa hasta qué día se puede responder y que los resultados se publican después.
2. Ir a 2.

El docente ve **cantidades**, nunca quién contestó qué. El enunciado no lo dice, pero sin eso nadie contesta con sinceridad: aclaralo como supuesto.

## Ejercicio 2. Retirar dinero: encontrá los errores

El caso de uso «Retirar dinero» describe cómo un cliente bancario utiliza el cajero automático (CA) para retirar dinero de su cuenta.

Camino estándar

1. El cliente inserta su tarjeta bancaria.
2. El CA le pedirá el código PIN del cliente (4 dígitos).
3. El cliente ingresa su PIN y oprime el botón «Continuar».
4. El CA valida el PIN con el sistema bancario (SB)
5. El SB verifica el PIN si es válido continúa sino termina el caso de uso.
6. El CA muestra las diferentes alternativas que están disponibles en esta unidad.
7. El cliente selecciona «Retirar efectivo».
8. El CA muestra una lista desplegable con las cuentas asociadas.
9. El cliente selecciona una cuenta.
10. El CA solicita una cantidad.
11. El cliente ingresa una cantidad.
12. El CA envía el mensaje begin_Trans(TarjID, PIN, cantidad) al SB como una transacción
13. El SB acepta la transacción.
14. El CA dispensa dinero.
15. El CA devuelve la tarjeta bancaria.
16. El CA imprime el recibo y un pop up aparece indicando fin de la transacción.
17. El caso de uso termina con éxito.

Consigna: encuentre los errores y corríjalos.

### Resolución

| Paso | Qué está mal | Cómo se corrige |
|:---:|:---|:---|
| — | No dice **actor**, precondición ni poscondición | Se agregan |
| 2 | «(4 dígitos)» es un detalle del dato | Se saca |
| 3 | «Oprime el botón "Continuar"» es **interfaz** | «Ingresa su clave» |
| 5 | Una **condición** en el camino estándar: «si es válido continúa sino termina» | El estándar supone que sale bien. Lo otro es el alternativo **5.a** |
| 8 | «Lista desplegable» es un **control** | «Muestra las cuentas asociadas» |
| 12 | `begin_Trans(TarjID, PIN, cantidad)` es una **operación** con sus parámetros | «Solicita el retiro al sistema bancario» |
| 16 | **Dos** acciones en un paso, y un *pop up* | «Imprime el comprobante» |
| 17 | No es una acción de nadie | Se saca. Que terminó bien lo dice la **poscondición** |
| — | No hay **ningún** camino alternativo | Clave incorrecta, el cajero sin ese importe, la cuenta sin fondos |

**Corregido**

- **Actor**: Cliente. **Actor secundario**: Sistema bancario.
- **Precondición**: el cajero está en servicio.
- **Poscondición**: el cliente tiene el dinero, y el retiro quedó registrado en su cuenta.

**Camino estándar**

1. El cliente inserta su tarjeta.
2. El cajero pide la clave.
3. El cliente ingresa su clave.
4. El cajero le pide al sistema bancario que verifique la clave.
5. El sistema bancario confirma que es válida.
6. El cajero muestra las operaciones disponibles.
7. El cliente elige retirar dinero.
8. El cajero muestra las cuentas asociadas a la tarjeta.
9. El cliente elige una cuenta.
10. El cajero pide el importe.
11. El cliente ingresa el importe.
12. El cajero solicita el retiro al sistema bancario.
13. El sistema bancario autoriza el retiro y lo registra.
14. El cajero devuelve la tarjeta.
15. El cajero entrega el dinero.
16. El cajero imprime el comprobante.

**Caminos alternativos**

**5.a La clave no es válida**

1. El sistema bancario informa que la clave no es válida.
2. El cajero avisa que es incorrecta y cuántos intentos quedan.
3. Ir a 2.

**5.b Es el tercer intento fallido**

1. El cajero retiene la tarjeta e informa cómo recuperarla.
2. Finaliza el caso de uso.

**12.a El cajero no puede entregar ese importe**

1. El cajero informa qué importes puede entregar.
2. Ir a 11.

**13.a La cuenta no tiene fondos suficientes**

1. El sistema bancario rechaza el retiro.
2. El cajero informa que el saldo no alcanza.
3. Ir a 10.

> [!NOTE] ¿Por qué primero la tarjeta y después el dinero?
> El original entrega el dinero en el 14 y devuelve la tarjeta en el 15. Quien ya tiene el dinero siente que **terminó**, y se va sin la tarjeta. Por eso los cajeros reales la devuelven antes. No es un error de escritura: es [usabilidad](../teoria/2.2-interfaces-graficas.md), prevenir el error en vez de avisarlo.

## Ejercicio 3. Sacar turno

Una conocida marca de automóviles ha decidido incorporar un sistema de gestión de turnos a través de internet permitiendo a sus clientes a nivel nacional sacar turnos para el servicio técnico oficial más cercano y obtener con anticipación un presupuesto aproximado del trabajo a realizar. Para adquirir el turno el cliente debería especificar la patente del automotor la cual es validada accediendo al Sistema del Registro Nacional del Automotor, del que obtiene los datos del propietario y el automóvil, solicitando además la localidad de residencia actualizada, en base a esta información busca los talleres autorizados permitiendo que el cliente elija uno de ellos, posteriormente se seleccionan de una lista predefinida las tareas posibles, cada una ellas posee una cantidad estimada de horas hombres, además de los repuestos e insumos vinculados a la misma, lo que permite calcular el total de la reparación. Con el total de tiempo requerido el sistema consulta al servicio web del taller especificado el que devuelve un turno si el cliente acepta este es confirmado con el taller, al final se obtiene un comprobante que debe ser presentado al momento de la atención.

Como se trata de un servicio técnico oficial solo se aceptarán turnos para automóviles de la marca. Además el sitio ofrecerá otros servicios como la posibilidad de hacer consultas, obtener cotizaciones de automóviles nuevos y usados en el mercado, y realizar el seguimiento de la atención.

Consigna: desarrolle el diagrama de casos de uso y la descripción textual de «Sacar turno» incluyendo camino estándar y caminos alternativos.

### Resolución

> [!IMPORTANT] Este escenario es de un final
> Lo dijo la cátedra en 2021, cuando lo corrigió en clase. Esta resolución sigue **esa corrección**. La realización está en la [guía 5](5-realizacion.md#ejercicio-2-sacar-turno): juntas, son un final casi completo.

![Diagrama de casos de uso del servicio técnico oficial](../../assets/diagramas/taller-cu.svg)

- **El Registro y el taller son actores secundarios**: sistemas ajenos, que participan sin iniciar. Se unen con una línea común, como cualquier actor.
- **«Cancelar turno» no está en el enunciado**, pero lo reclamaron: si se puede sacar, se tiene que poder cancelar.
- **«Seguir la atención» no es solo poner un óvalo.** Alguien tiene que cargar el avance. Acá lo informa el servicio web del taller.
- Las tareas, los talleres y las cotizaciones «predefinidos» **los carga alguien**: de ahí sale el administrador.
- **Imprimir el comprobante no es un caso de uso**: es un paso de *Sacar turno*.

**Descripción de «Sacar turno»**

- **Actor**: Cliente (**C**). **Actores secundarios**: Registro Nacional del Automotor (**RNA**) y servicio web del taller (**T**). **S** es el sistema.
- **Precondición**: hay al menos un taller autorizado cargado.
- **Poscondición**: el turno quedó registrado y confirmado con el taller.

**Camino estándar**

1. C: indica que quiere sacar un turno.
2. S: solicita la patente.
3. C: ingresa la patente.
4. S: le consulta la patente al Registro.
5. RNA: la verifica y devuelve los datos del propietario y del automóvil.
6. S: muestra esos datos y la localidad de residencia.
7. C: confirma que es su automóvil y que la localidad está actualizada.
8. S: muestra los talleres autorizados de esa zona.
9. C: elige un taller.
10. S: muestra las tareas posibles, con sus horas, repuestos e insumos.
11. C: elige las tareas.
12. S: calcula el tiempo y el presupuesto aproximado, y le consulta un turno al taller.
13. T: devuelve el próximo turno disponible para ese tiempo.
14. S: muestra el presupuesto y el turno.
15. C: acepta.
16. S: le confirma el turno al taller, lo registra y entrega el comprobante.
17. Finaliza el caso de uso.

**Datos.** *Del propietario*: nombre, apellido, DNI y domicilio. *Del automóvil*: patente, marca, modelo y año. *Del comprobante*: número, taller, fecha y hora, tareas y presupuesto.

**Caminos alternativos**

**5.a La patente no existe**

1. RNA: informa que no la reconoce.
2. S: se lo avisa al cliente.
3. Ir a 2.

**5.b El Registro no responde**

1. S: informa que ahora no puede verificar la patente y que pruebe más tarde.
2. Finaliza el caso de uso.

**6.a El automóvil no es de la marca**

1. S: informa que el servicio es solo para automóviles de la marca.
2. Finaliza el caso de uso.

**7.a El automóvil es de otra persona**

1. C: indica que se equivocó de patente.
2. Ir a 2.

**7.b La localidad cambió**

1. C: ingresa la localidad donde vive ahora.
2. Ir a 8.

**8.a No hay talleres autorizados en la zona**

1. S: muestra los más cercanos, con su distancia.
2. Ir a 9.

**13.a El taller no responde o no tiene turnos**

1. S: informa que ese taller no tiene turnos.
2. Ir a 8.

**15.a El cliente no acepta el turno**

1. C: pide otro.
2. S: le consulta al taller el siguiente.
3. Ir a 13.

**Lo que corrigió la cátedra**

| Pauta | En este caso |
|:---|:---|
| Pedirle algo a un sistema externo y recibir la respuesta son **dos pasos**. El que pide nunca se bifurca; el que **responde**, casi siempre | 4 y 5; 12 y 13 |
| Si el sistema externo **no contesta**, es un alternativo | 5.b y 13.a |
| «Devuelve los datos» no alcanza: hay que decir **cuáles**. Se aclaran al final, para que el paso quede corto | La línea de **Datos** |
| El cliente **confirma** lo que se le muestra: la patente puede ser válida y ser de otro | 7 y 7.a |
| «Muestra los turnos disponibles»: ¿**cuántos**? Ofrecer **el próximo** es más simple, y el siguiente queda como alternativo | 13 y 15.a |
| Cuando el cliente acepta, hay que **avisarle** al taller, que quedó esperando | 16 |
| Con varios actores, **abreviá** los nombres y aclaralo arriba | C, S, RNA y T |

> [!TIP] El mejor alternativo de este enunciado
> Es el **6.a**: «solo se aceptarán turnos para automóviles de la marca» es una **regla del negocio** dicha al pasar, al final. Las frases con «solo», «siempre que» y «en caso de» son alternativos regalados.

## Ejercicio 4. Biblioteca y cajero automático

Considere los siguientes sistemas y sus funcionalidades:

**a) Biblioteca**

1. Préstamo de libros.
2. Devolución de libros. La devolución debe verificar fechas y estado del ejemplar devuelto, realizando las penalizaciones correspondientes.
3. Informe de libros más requeridos y con pedidos rechazados por falta de existencia.

**b) Cajero automático**

1. Retiro de dinero.
2. Transferencia de fondos.
3. Informe de últimos movimientos.
4. Depósito en efectivo.

Consigna: desarrolle el diagrama de casos de uso y las descripciones textuales incluyendo camino estándar y caminos alternativos.

### Resolución

#### a) Biblioteca

![Diagrama de casos de uso de la biblioteca](../../assets/diagramas/biblioteca-cu.svg)

**Registrar préstamo**

- **Actor**: Bibliotecario.
- **Precondición**: el bibliotecario está autenticado.
- **Poscondición**: el préstamo quedó registrado y el ejemplar figura como prestado.

1. El bibliotecario indica qué socio pide el préstamo.
2. El sistema verifica que esté habilitado y muestra sus datos.
3. El bibliotecario indica qué libro quiere llevar.
4. El sistema muestra un ejemplar disponible y la fecha de devolución.
5. El bibliotecario confirma.
6. El sistema registra el préstamo e informa que quedó registrado.

**2.a El socio no está habilitado**: el sistema informa el motivo (cuota vencida, una penalización) y hasta cuándo. Finaliza el caso de uso.

**4.a No hay ejemplares disponibles**: el sistema **registra el pedido rechazado** e informa cuándo se devuelve el primero. Finaliza el caso de uso.

**Registrar devolución**

- **Actor**: Bibliotecario.
- **Precondición**: el bibliotecario está autenticado.
- **Poscondición**: el préstamo quedó cerrado.

1. El bibliotecario indica qué ejemplar se devuelve.
2. El sistema muestra el préstamo: el socio, el libro y el día en que vencía.
3. El bibliotecario indica en qué estado vuelve el ejemplar.
4. El sistema verifica la fecha y el estado, y registra la devolución.
5. El sistema informa que el ejemplar volvió a estar disponible.

**4.a El préstamo está vencido o el ejemplar vuelve dañado**: el sistema registra la devolución y ejecuta «Aplicar penalización». Finaliza el caso de uso.

**Generar informe de libros**

- **Actor**: Director de la biblioteca.
- **Precondición**: está autenticado.
- **Poscondición**: el informe fue emitido.

1. El director indica el período.
2. El sistema muestra los libros más pedidos y, de cada uno, cuántos préstamos tuvo y cuántos pedidos se rechazaron por falta de ejemplares.
3. El director pide imprimirlo.
4. El sistema imprime el informe.

**2.a No hubo pedidos en ese período**: el sistema lo informa. Ir a 1.

> [!WARNING] La trampa de este ejercicio
> El informe pide los «pedidos **rechazados** por falta de existencia». Si el préstamo termina en «no hay ejemplares» y nadie lo anota, ese informe es **imposible**. Por eso el 4.a registra el rechazo. Es la pregunta de antes: ¿quién carga lo que otro consulta?

**Correcciones que hizo la cátedra** sobre resoluciones de este mismo ejercicio:

| Lo que dijeron | Qué aprender |
|:---|:---|
| «Más que cliente, debería ser socio» | Usá la palabra **del dominio** |
| «Más que Gerente, quizás sea director/a de la biblioteca» | Lo mismo con los roles |
| Falta «Consultar libro» | Es lo más básico que alguien hace en una biblioteca, aunque el enunciado no lo diga |
| Préstamo y devolución son **dos** casos | Pasan en momentos distintos, aunque los haga la misma persona |
| «Se valida la disponibilidad, el estado del libro; al realizar el préstamo lo que se modifica es el estado, no el stock» | Se presta un **ejemplar**, no «una unidad» |
| «¿El paso 6 es solicitar los datos del libro?» | El alternativo colgaba del paso equivocado. Revisá los números |
| Una precondición decía «libro seleccionado», y ningún caso de uso lo seleccionaba | Una precondición solo puede pedir algo que **otro** caso deja hecho |
| Si «Iniciar sesión» está en el diagrama, en el camino va «Incluye Iniciar sesión» | No la repitas como precondición |
| `«include»` solo si es común a varios casos o muy complejo | «Buscar libro» sirve para consultar y para prestar. Lo que es un simple paso no va aparte |

#### b) Cajero automático

![Diagrama de casos de uso del cajero automático](../../assets/diagramas/cajero-cu.svg)

«Identificar al cliente» es **común** a las cuatro operaciones: acá el `«include»` está justificado. Contiene los pasos 1 a 5 de «Retirar dinero», con sus alternativos, y así no se repiten. El resto de «Retirar dinero» es el ejercicio 2. Alguien tiene que ponerle dinero al cajero: de ahí sale el operador.

**Transferir fondos**

- **Actor**: Cliente. **Actor secundario**: Sistema bancario.
- **Precondición**: el cajero está en servicio.
- **Poscondición**: la transferencia quedó registrada en las dos cuentas.

1. Incluye «Identificar al cliente».
2. El cliente elige transferir.
3. El cajero muestra sus cuentas.
4. El cliente elige la cuenta de origen, e indica la de destino y el importe.
5. El cajero le consulta al sistema bancario de quién es la cuenta de destino y muestra el resumen.
6. El cliente confirma.
7. El cajero solicita la transferencia al sistema bancario.
8. El sistema bancario la registra.
9. El cajero entrega el comprobante.

**5.a La cuenta de destino no existe**: el cajero lo informa. Ir a 4.

**8.a La cuenta de origen no tiene fondos suficientes**: el sistema bancario la rechaza y el cajero lo informa. Ir a 4.

**Consultar últimos movimientos**

- **Actor**: Cliente. **Actor secundario**: Sistema bancario.
- **Precondición**: el cajero está en servicio.
- **Poscondición**: el cliente vio sus movimientos. No cambia ningún dato.

1. Incluye «Identificar al cliente».
2. El cliente elige consultar movimientos y una cuenta.
3. El cajero le pide los últimos movimientos al sistema bancario.
4. El cajero muestra la fecha, el concepto y el importe de cada uno, y el saldo.

**4.a El cliente los quiere en papel**: el cajero los imprime. Finaliza el caso de uso.

**4.b El cajero no tiene papel**: el cajero informa que solo puede mostrarlos en pantalla. Finaliza el caso de uso.

**Depositar efectivo**

- **Actor**: Cliente. **Actor secundario**: Sistema bancario.
- **Precondición**: el cajero está en servicio.
- **Poscondición**: el importe quedó acreditado.

1. Incluye «Identificar al cliente».
2. El cliente elige depositar y una cuenta.
3. El cliente ingresa los billetes.
4. El cajero los cuenta y muestra el total.
5. El cliente confirma.
6. El cajero informa el depósito al sistema bancario.
7. El sistema bancario lo acredita.
8. El cajero entrega el comprobante.

**4.a No reconoce algún billete**: el cajero lo devuelve y muestra el total de los demás. Ir a 5.

**5.a El cliente no está de acuerdo con el total**: el cajero devuelve todos los billetes. Finaliza el caso de uso.

## Ejercicio 5. Hospital

Considere un sistema de información para un hospital (muy simplificado), con los siguientes supuestos:

- El personal administrativo se encarga de la admisión de los pacientes, para ello entrevista al nuevo paciente, y llena la ficha de admisión. Se especifica primeramente el DNI.
- Si el paciente no existe, se crea ingresando todos los datos restantes, de lo contrario se actualizan los datos. Dentro de la admisión se incluye la fecha de ingreso, la duración de la estadía y el tipo de internación que tendrá.
- Los doctores pueden prescribir tratamientos, los que luego son seguidos por ellos mismos o por las enfermeras. El seguimiento de un tratamiento consiste en el agregado de novedades al mismo. Eventualmente un doctor o una enfermera pueden consultar datos de un tratamiento particular.
- Un nutricionista se encarga de ordenar las comidas para los pacientes. Debe consultar el tratamiento para saber qué dieta proponer. El hospital cuenta con un sistema de cocina, de modo que nuestro sistema deberá informar al mismo los menús ingresados por el nutricionista.

Consigna: desarrolle el diagrama de casos de uso y las descripciones textuales incluyendo camino estándar y caminos alternativos.

### Resolución

![Diagrama de casos de uso del hospital](../../assets/diagramas/hospital-cu.svg)

- **Herencia entre actores**: doctor y enfermera hacen lo mismo salvo **prescribir**, que es solo del doctor. Con «Personal médico» arriba no se repiten las líneas.
- **`«extend»`**: registrar al paciente pasa **solo si** no existe. La flecha va del que extiende al extendido.
- **La cocina es un sistema ajeno**: un actor secundario.
- El **paciente no es un actor**: lo entrevistan, y no usa el sistema.

**Admitir paciente**

- **Actor**: Administrativo.
- **Precondición**: el administrativo está autenticado.
- **Poscondición**: la admisión quedó registrada, con los datos del paciente al día.

1. El administrativo ingresa el DNI del paciente.
2. El sistema muestra los datos del paciente.
3. El administrativo actualiza los que cambiaron.
4. El sistema pide los datos de la internación.
5. El administrativo indica la fecha de ingreso, la duración de la estadía y el tipo de internación.
6. El sistema muestra la ficha de admisión completa.
7. El administrativo confirma.
8. El sistema registra la admisión e informa que quedó registrada.

**2.a El paciente no está registrado**: el sistema lo informa y ejecuta «Registrar paciente». Ir a 4.

**5.a No hay lugar para ese tipo de internación** (supuesto): el sistema informa qué hay disponible en esa fecha. Ir a 5.

**Prescribir tratamiento**

- **Actor**: Doctor.
- **Precondición**: el doctor está autenticado y el paciente, admitido.
- **Poscondición**: el tratamiento quedó prescripto.

1. El doctor indica el paciente.
2. El sistema muestra sus datos y los tratamientos en curso.
3. El doctor indica en qué consiste el tratamiento, desde cuándo y hasta cuándo.
4. El sistema muestra el resumen.
5. El doctor confirma.
6. El sistema registra el tratamiento e informa que quedó prescripto.

**4.a Se superpone con otro en curso**: el sistema muestra con cuál. El doctor lo modifica o decide seguir. Ir a 5.

**Registrar novedad del tratamiento**

- **Actor**: Personal médico.
- **Precondición**: la persona está autenticada y hay un tratamiento prescripto.
- **Poscondición**: la novedad quedó agregada al tratamiento.

1. La persona indica el paciente.
2. El sistema muestra sus tratamientos en curso.
3. La persona elige uno.
4. El sistema muestra las novedades anteriores.
5. La persona ingresa la novedad.
6. El sistema la registra con la fecha, la hora y quién la cargó, e informa que quedó agregada.

**2.a No tiene tratamientos en curso**: el sistema lo informa. Finaliza el caso de uso.

**Consultar tratamiento**

- **Actor**: Personal médico o Nutricionista.
- **Precondición**: la persona está autenticada.
- **Poscondición**: vio el tratamiento. No cambia ningún dato.

1. La persona indica el paciente.
2. El sistema muestra sus tratamientos, actuales y anteriores.
3. La persona elige uno.
4. El sistema muestra en qué consiste, quién lo prescribió y sus novedades.

**2.a El paciente no tiene tratamientos**: el sistema lo informa. Finaliza el caso de uso.

**Ordenar comidas**

- **Actor**: Nutricionista. **Actor secundario**: Sistema de cocina.
- **Precondición**: el nutricionista está autenticado y el paciente, admitido.
- **Poscondición**: los menús quedaron registrados e informados a la cocina.

1. El nutricionista indica el paciente.
2. El sistema muestra el tratamiento en curso y la dieta actual.
3. El nutricionista ingresa el menú de cada comida.
4. El sistema muestra el resumen del día.
5. El nutricionista confirma.
6. El sistema registra los menús y se los informa al sistema de cocina.
7. El sistema informa que la cocina los recibió.

**2.a El paciente no tiene tratamiento**: el sistema lo informa y propone la dieta general. Ir a 3.

**7.a La cocina no responde**: el sistema deja el pedido pendiente de envío y avisa que hay que confirmarlo por teléfono. Finaliza el caso de uso.

## Ejercicio 6. Fábrica de muebles

El dueño de una fábrica de muebles metálicos quiere organizar la forma de trabajo introduciendo entre otras mejoras a su sistema, la generación de hojas de ruta para las operaciones diarias.

La mecánica que tienen en mente consiste en que el jefe de taller diariamente visualice los pedidos para poder satisfacerlos, estos se componen de diferentes tipos de muebles (armarios, mesas, sillas, etc), cada uno de estos cuenta con un conjunto de tareas estándar (plantilla de tareas) que son cargadas a la hoja de ruta para evitar su relleno desde cero una y otra vez. De acuerdo con las especificaciones del pedido se agregan, modifican o borran tareas indicándose además su duración, finalmente se asignan uno o más operarios disponibles para que efectúen el trabajo requerido, automáticamente se calcula el tiempo total estimado, y se imprimen las copias necesarias. Cabe aclarar que las tareas están relacionadas con diferentes secciones del taller y cada operario pertenece a una de estas secciones.

El jefe de taller mencionó que sería muy útil realizar un control posterior a la jornada, donde cada operario busca su hoja de ruta y marca las tareas que fueron completadas.

El dueño también requiere la implantación de la carga de pedidos entonces pueden ser controlados de manera más eficiente, ya que cada pedido puede contar con más de un tipo de mueble, y llevar varios días para completarlo.

Consigna: desarrolle el diagrama de casos de uso y las descripciones textuales incluyendo camino estándar y caminos alternativos.

### Resolución

![Diagrama de casos de uso de la fábrica de muebles](../../assets/diagramas/muebles-cu.svg)

- **Calcular el tiempo total** e **imprimir las copias** no son casos de uso: son pasos de «Armar hoja de ruta». Nadie va al sistema a «calcular el tiempo».
- Las **plantillas** y los **operarios** los carga alguien. El enunciado no dice quién: es un supuesto.

**Armar hoja de ruta**

- **Actor**: Jefe de taller.
- **Precondición**: el jefe de taller está autenticado.
- **Poscondición**: la hoja de ruta quedó registrada, con sus tareas y operarios asignados, e impresa.

1. El jefe de taller indica que quiere armar una hoja de ruta.
2. El sistema muestra los pedidos pendientes.
3. El jefe de taller elige un pedido.
4. El sistema arma la hoja con las tareas estándar de cada mueble y muestra su duración y su sección.
5. El jefe de taller agrega, modifica o quita tareas según las especificaciones del pedido.
6. El sistema muestra, para cada tarea, los operarios disponibles de su sección.
7. El jefe de taller asigna uno o más operarios a cada tarea.
8. El sistema calcula el tiempo total estimado y muestra la hoja completa.
9. El jefe de taller confirma.
10. El sistema registra la hoja e imprime las copias.

**2.a No hay pedidos pendientes**: el sistema lo informa. Finaliza el caso de uso.

**6.a No hay operarios disponibles en una sección**: el sistema informa qué día se libera el primero. El jefe de taller cambia la fecha de la hoja. Ir a 6.

**9.a Quedan tareas sin operario**: el sistema muestra cuáles. Ir a 7.

**Marcar tareas completadas**

- **Actor**: Operario.
- **Precondición**: el operario está autenticado.
- **Poscondición**: quedó registrado qué tareas se completaron.

1. El operario indica que quiere cerrar su jornada.
2. El sistema muestra su hoja de ruta del día, con las tareas que tiene asignadas.
3. El operario marca las que completó.
4. El sistema muestra cuáles quedan pendientes.
5. El operario confirma.
6. El sistema registra las tareas completadas.

**2.a No tiene una hoja de ruta ese día**: el sistema lo informa. Finaliza el caso de uso.

**6.a Eran las últimas tareas del pedido**: el sistema registra también que el pedido está terminado. Finaliza el caso de uso.

**Cargar pedido**

- **Actor**: Dueño.
- **Precondición**: el dueño está autenticado.
- **Poscondición**: el pedido quedó registrado como pendiente.

1. El dueño indica que quiere cargar un pedido.
2. El sistema muestra los tipos de mueble.
3. El dueño elige uno, e indica la cantidad y las especificaciones.
4. El sistema lo agrega y muestra lo cargado hasta el momento. *Los pasos 3 y 4 se repiten por cada tipo de mueble.*
5. El dueño indica la fecha de entrega y confirma.
6. El sistema registra el pedido e informa su número.

**2.a Falta un tipo de mueble**: el dueño lo da de alta. El sistema avisa que todavía no tiene plantilla de tareas. Ir a 3.

> [!TIP] Cómo se escribe algo que se repite
> Con una frase al lado del paso, como en el 4 de «Cargar pedido». No hace falta un «si» ni volver a escribir los pasos. En la secuencia, eso es un `loop`.

*Fuentes: guía de trabajos prácticos 4, «Modelado de casos de uso» (cátedra, 2026). Las correcciones de la biblioteca son de la cátedra, sobre trabajos y en clases de consulta de 2020; las de «Sacar turno», de la clase práctica del 11 de agosto de 2021. Las resoluciones y los supuestos son propios.*
