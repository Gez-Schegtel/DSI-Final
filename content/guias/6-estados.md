---
title: "Guía 6: ciclo de vida de objetos"
corto: "Guía 6: estados"
subtitle: "Siete máquinas de estados, del teléfono a la evaluación de desempeño"
---

> [!IMPORTANT] Cómo usarla
> - En el oral te piden **dibujar una máquina de estados** en el momento. Con estas siete practicás todo lo que puede tener.
> - En el final de octubre de 2026 la pidieron también **por escrito**, y valió 18 puntos: [Bicicletas](../practico/bicicletas.md).
> - Hacé primero el **ascensor**: tiene tres estados y las dos ideas que más se preguntan. Después el **teléfono**, que tiene un estado compuesto.
> - Las resoluciones son **propias**. Del teléfono está también la versión que mostró la cátedra.
> - La teoría está en [Máquina de estados](../teoria/3.2c-maquina-de-estados-y-actividades.md).

Para resolver sin ver las respuestas, bajá el original: [guía 6, en PDF](../../material/2026/guia-6-ciclo-de-vida-de-objetos.pdf).

## Antes de empezar: cinco pasos

1. **¿De qué clase es?** Una máquina, una clase. «El pedido», no «el sistema de pedidos».
2. **Subrayá los estados.** Suelen ser participios o frases que duran: *confirmado*, *pendiente de pago*, *en espera*.
3. **Buscá qué evento lleva de uno a otro.** Suele ser un verbo: *pagar*, *cancelar*, *atender*.
4. **Buscá los «si» y los plazos.** Un «si» es una **guarda**, `[aprobado]`. Un plazo es un **evento de tiempo**, `after(10 días)`.
5. **Revisá.** Hay un inicial. De cada estado se puede salir, o es el final. Y para cada evento, las guardas cubren **todos** los casos.

`evento(parámetros) [guarda] / efecto`

Las tres partes son opcionales. Una flecha **sin etiqueta** es una transición de **finalización**: se dispara sola cuando el estado termina lo suyo.

### El ejemplo de la guía: un cajero automático

«El cajero automático se enciende inicialmente fuera. Después de que la alimentación está conectada, el cajero automático lleva a cabo la acción puesta en marcha y entra en estado de auto test. Si la prueba falla, el cajero automático entra en estado Fuera de Servicio, si no existe una transición sin disparo al estado de reposo. En este estado el cajero automático espera a que la interacción del cliente.»

![Máquina de estados de un cajero automático, con un estado compuesto](../../assets/diagramas/est-cajero.svg)

*Servicio al cliente* es un estado **compuesto**. `cancelar` sale de su **borde**: vale desde cualquiera de los tres subestados, y ahorra dibujar tres flechas.

## Ejercicio 1. El teléfono

En el ámbito del funcionamiento de un teléfono, que trabaja de acuerdo a la siguiente descripción: Un teléfono puede estar Colgado (Libre) o Descolgado, si el teléfono está descolgado inicialmente está con Tono de Marcar. Cuando se discan los números, el teléfono pasa a un estado de Marcando y se mantiene en el mismo siempre que el número esté incompleto o no venza el tiempo para discar (que es de 15 segundos). Si pasaron 15 segundos y no se discó algún número, el teléfono pasa a un estado Tiempo de marcado Agotado. Si por el contrario se logró discar un número válido, el aparato pasa a un estado Conectando. Puede ocurrir que el teléfono destino esté ocupado o que comience a llamar. Si del otro lado se atiende, se establece la comunicación (estado Hablando). La comunicación perdura hasta que se vuelva a colgar el teléfono.

Realice el Modelo de Estados que represente su funcionamiento, identifique estados, transiciones, eventos, disparadores, condiciones de guarda y acciones.

### Resolución

![Máquina de estados del teléfono, siguiendo el enunciado](../../assets/diagramas/est-telefono.svg)

| Qué pide | Cuáles son |
|:---|:---|
| **Estados** | *Colgado* y *Descolgado*, que es compuesto: *Con tono de marcar*, *Marcando*, *Tiempo de marcado agotado*, *Conectando*, *Ocupado*, *Llamando* y *Hablando* |
| **Eventos** | `descolgar`, `colgar`, `discar(d)`, `línea ocupada`, `línea libre`, `atienden` y el de tiempo, `after(15 s)` |
| **Guardas** | `[incompleto]` y `[número válido]` |
| **Acciones** | Dar tono, agregar dígito, conectar, dar tono de ocupado, hacer sonar, cortar |

**`colgar` va desde el borde de *Descolgado*.** Se puede colgar en cualquier momento: con tono, marcando o hablando.

**Los 15 segundos corren de nuevo con cada dígito.** `discar(d) [incompleto]` sale de *Marcando* y vuelve a entrar. Es una transición **externa**, y por eso el reloj arranca otra vez.

> [!WARNING] Lo que corrigió la cátedra en clase
> - Esperaban un **estado compuesto**. Con siete estados sueltos hacen falta siete flechas de `colgar`.
> - **Inicial y final siempre**, aunque no sean imprescindibles: «para que quede más completo».
> - **La guarda no va sola.** Escribir solo `[t = 15 s]` no dice qué la dispara: hace falta el evento. Con `after(15 s)` ya está.
> - Se corta de dos maneras: **cuelga uno** (desde cualquier subestado) o **cuelga el otro** (solo desde *Hablando*). El enunciado no nombra la segunda. Sumarla muestra que lo pensaste.

**La versión de la cátedra** resuelve lo que falta: cuando algo termina mal, el teléfono queda *Desconectado*, dando tono, hasta que alguien cuelgue.

![La máquina de estados del teléfono que mostró la cátedra en clase](../../assets/diagramas/est-telefono-clase.svg)

Fijate en tres cosas. La flecha **sin etiqueta** sale de *En uso* cuando llega a su final: es de finalización. `do /` es una actividad que dura mientras está en ese estado. Y las guardas solas, `[ocupado]` y `[no ocupado]`, acá sí están bien: *Conectando* tiene una actividad, y se evalúan cuando termina.

## Ejercicio 2. El ascensor

Desarrollar un modelo de ciclo de vida para un objeto ascensor. El ascensor puede encontrarse detenido, subiendo, o bajando. Los eventos que puede recibir el ascensor son:

- solicitud de ir a un piso determinado
- se ha alcanzado un piso

El ascensor no tiene memoria, es decir que solo puede recibir peticiones cuando está detenido.

### Resolución

![Máquina de estados del ascensor](../../assets/diagramas/est-ascensor.svg)

- **El mismo evento, dos destinos.** `solicitar(p)` sube o baja según la guarda. Eso es ser **dependiente del estado**.
- **Alcanzar un piso no siempre es llegar.** Si `p ≠ destino`, pasa de largo: es una transición **interna**, que actualiza el piso y sigue en *Subiendo*.
- **«No tiene memoria»** se modela **no dibujando nada**: *Subiendo* no tiene transición para `solicitar(p)`, así que el pedido se descarta.
- Si piden el piso donde ya está, ninguna guarda es verdadera y tampoco pasa nada. Podés agregar una transición interna que abra la puerta.

> [!TIP] Las dos repreguntas
> - **¿Y si tuviera memoria?** Haría falta una lista de pedidos pendientes, y al llegar decidir si queda *Detenido* o sigue. Está [resuelto](anteriores.md#ejercicio-8-el-ascensor-con-memoria).
> - **¿Y si pide subir en el último piso?** Es de un oral real: está contestada en la [teoría](../teoria/3.2c-maquina-de-estados-y-actividades.md#estados-inaccesibles-y-eventos-sin-transicion).

## Ejercicio 3. La máquina expendedora

Desarrollar el modelo de ciclo de vida para una máquina expendedora de bebidas que cuenta con un menú discreto de 8 alternativas a comprar, tenga en cuenta que no da cambio y solo devuelve el dinero depositado en caso de cancelación. Si el comprador tarda más de 30 segundos en realizar una acción después de haber comenzado su interacción la expendedora cancela la operatoria automáticamente.

### Resolución

![Máquina de estados de la expendedora de bebidas](../../assets/diagramas/est-expendedora.svg)

- **El rombo** evalúa las guardas **después** de `elegir(n)`: si alcanza y hay stock, entrega; si no, avisa y vuelve.
- **`insertar dinero(m)` sale y vuelve a entrar** en *Con crédito*. Así los 30 segundos empiezan de nuevo con cada acción, como pide el enunciado. Con una transición interna, el reloj **no** se reiniciaría.
- **«No da cambio»**: al entregar, `crédito = 0`, sin devolver nada. La diferencia se pierde.
- **Las ocho alternativas no son ocho estados.** Son el parámetro `n`, de 1 a 8.
- Cancelar y el vencimiento hacen lo mismo con eventos distintos. Son dos flechas.

## Ejercicio 4. Club de fútbol

El club «Off-Side» organiza un campeonato de fútbol 5 y desea desarrollar una aplicación web para gestionar las inscripciones de los equipos. Un administrativo carga los datos del torneo, incluyendo la fecha límite de inscripción y el arancel. Un responsable registra un equipo o selecciona uno existente y realiza la preinscripción a un torneo disponible. Al finalizar este proceso, el sistema envía un comprobante de preinscripción por correo electrónico. La inscripción del equipo se hace efectiva una vez realizado y aprobado el pago del arancel. Si el pago es rechazado, la inscripción permanecerá pendiente hasta que se realice un nuevo intento de pago o venza el plazo establecido. Si transcurren 10 días desde la preinscripción sin haberse efectuado un pago aprobado, el sistema da de baja la preinscripción automáticamente.

Realice el diagrama de estado de la clase «Inscripción».

### Resolución

![Máquina de estados de la inscripción a un torneo](../../assets/diagramas/est-inscripcion.svg)

- **Hay dos plazos distintos.** `after(10 días)` cuenta desde que entró al estado. `when(fecha límite del torneo)` mira una fecha del calendario. Vence el que llegue primero.
- **El pago rechazado no cambia de estado**: sigue pendiente. Por eso es una transición interna.
- «Cargar el torneo» y «registrar el equipo» **no aparecen**: les pasan a otros objetos, no a la inscripción.

*Este club tiene más: el [primer parcial](../practico/off-side-1p.md) y el [segundo parcial](../practico/off-side-2p.md) resueltos usan el mismo enunciado.*

## Ejercicio 5. Clínica de salud

En la clínica SaludPlus, se registra la solicitud de turno de un paciente, que lo puede realizar a través del sitio web, teléfono o personalmente. El personal de entrada debe verificar la disponibilidad y confirmar el turno. En caso de que no esté disponible el día y hora, podrá proponer al paciente otro día y hora para el turno. El paciente deberá asistir al turno confirmado, cuando llega para que el médico sepa que está presente se indica el turno como «en espera», una vez que el médico lo llama para su atención pasa al estado «en atención». Si el paciente no asiste a su turno se registra el turno como «ausente». Una vez que el médico finaliza la atención se guarda como completado. Antes de la fecha del turno el paciente puede cancelar el turno.

Se solicita modelar los estados del objeto TURNO.

### Resolución

![Máquina de estados de un turno médico](../../assets/diagramas/est-turno.svg)

- **¿Por qué el compuesto *A atender*?** Porque se puede cancelar estando *Solicitado*, *Propuesto* o *Confirmado*, y no después. Una sola flecha desde el borde lo dice.
- **El canal no importa.** Web, teléfono o en persona: el turno nace igual, *Solicitado*. No son estados.
- **Tres finales distintos**: *Completado*, *Ausente* y *Cancelado*. Unirlos perdería información que la clínica necesita.
- *Ausente* sale de un evento de tiempo con guarda: terminó el horario **y** no llegó.

## Ejercicio 6. Distribuidora de helados

Una distribuidora de helados desea desarrollar una aplicación para gestionar pedidos de helados. Un cliente registrado selecciona los productos, indica cantidades, fecha y modalidad de entrega. Para que el pedido quede confirmado, debe abonar al menos el 50% del total.

Una vez confirmado, el pedido puede ser preparado por el personal de almacenamiento. Si falta stock de algún producto, el pedido queda pendiente hasta que pueda completarse. Cuando está preparado, pasa a estar listo para entrega.

El administrador de logística asigna los pedidos a los choferes y, al comenzar el reparto, el pedido pasa a estar en camino. Si el cliente no se encuentra disponible, la entrega puede reprogramarse y el pedido queda pendiente.

Cuando el pedido es entregado, si el cliente completa el pago queda registrado como entregado. Si no completa el pago, queda entregado con pago pendiente.

Realizar el diagrama de estado del objeto PEDIDO.

### Resolución

![Máquina de estados de un pedido de helados](../../assets/diagramas/est-pedido.svg)

- **Hay dos «pendiente», y son estados distintos.** Uno espera **mercadería** y el otro, una nueva **fecha de entrega**. De cada uno se sale con un evento diferente, así que con un solo *Pendiente* no se sabría a dónde volver. Es la trampa del ejercicio.
- **Asignar un chofer no cambia el estado**: sigue *Listo para entrega*. Cambia cuando **comienza el reparto**, y ahí la guarda exige que tenga uno.
- `entregar` tiene dos guardas que se excluyen: `[pagó todo]` y `[falta pagar]`.
- *Entregado con pago pendiente* no es un final: todavía puede completar el pago.

## Ejercicio 7. Empresa de limpieza

La empresa de limpieza BRILLANTES realiza semestralmente la evaluación de desempeño de su personal, que requiere que se informatice para una mejor gestión de esta parte del proceso. El gerente (aprobador, el que aprueba la evaluación) define una serie de ítems por los cuales el empleado será evaluado. Una vez que el gerente completa los ítems a evaluar, la evaluación se encuentra habilitada para ser utilizada. Cada empleado es evaluado por su director de área (evaluador). El evaluador debe seleccionar la nota (valores del 1 al 3) para cada uno de los ítems que componen la evaluación. En caso de no terminar con todos los ítems que componen la evaluación se puede guardar para continuar luego. Una vez realizadas estas verificaciones decide publicarla y deja de ser modificable para este. En esa instancia el evaluado (empleado) puede acceder a ver su evaluación y también completar alguna observación o aclaración para luego notificarse de dicha evaluación. El aprobador (gerente) revisa la evaluación, completa con comentarios u observaciones si lo cree necesario y aprueba o rechaza la evaluación.

Se solicita modelar los estados del objeto EVALUACIÓN.

### Resolución

![Máquina de estados de la evaluación de un empleado](../../assets/diagramas/est-evaluacion.svg)

- **Guardar no cambia el estado**: sigue *En curso*. Es una transición interna.
- `publicar` lleva guarda: `[todos los ítems con nota]`. Si falta uno, el evento se descarta y sigue *En curso*.
- **Cada estado dice quién puede hacer algo.** En *En curso*, el director; en *Publicada*, el empleado; en *Notificada*, el gerente. Si en el enunciado cambia quién actúa, seguro que cambió el estado.

> [!NOTE] ¿Una clase o dos?
> El enunciado habla de «la evaluación» como de una sola cosa, y así está dibujada. En la [guía 5](5-realizacion.md#ejercicio-4-evaluacion-de-desempeno) son **dos**: la que arma el gerente para todos y la que se hace a cada empleado. Con ese diseño, *En definición* y *Habilitada* son estados de la primera, y desde *En curso* en adelante, de la segunda. Decirlo en el examen suma.

## De acá al código

Si te piden implementar cualquiera de estas máquinas, la respuesta es el patrón [State](../teoria/6.1-patrones-de-diseno.md#state-de-comportamiento-de-objeto): cada estado, una clase; cada evento, una operación. Hay un ejemplo completo en el ejercicio «Juego» de la [guía 7](7-patrones.md).

*Fuentes: guía de trabajos prácticos 6, «Modelado de ciclo de vida de objetos» (cátedra, 2026); anotaciones de la clase del 23 de septiembre de 2020, de donde salen las correcciones y la segunda versión del teléfono. El cajero es la figura de la guía, vuelta a dibujar. Las resoluciones son propias.*
