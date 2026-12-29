---
title: "Final de marzo de 2022: GrowStronger"
corto: "GrowStronger"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Cómo usar esta página
> Resolvelo primero sin mirar. Hacelo **después** de [Glam Eventos](glam-eventos.md): acá aparecen dos cosas nuevas, los **sistemas externos** y un objeto con **estados**. El enunciado es literal. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial.

## Enunciado

Original: [el que se tomó el 3 de marzo de 2022](../../material/examenes/final-2022-03-03-growstronger.pdf), con [una resolución](../../material/examenes/final-2022-03-03-growstronger.pdf#page=2), y [el que circuló como modelo](../../material/examenes/final-growstronger.pdf). Más resoluciones de estudiantes: [una resolución](../../material/examenes/final-growstronger.pdf#page=5), [otra con errores](../../material/examenes/final-growstronger.pdf#page=8), para que los encuentres, y [tres más](../../material/examenes/finales-resueltos-en-grupo.pdf).

La empresa «GrowStronger» dedicada a dar solución a la caída del cabello ha lanzado un nuevo servicio que deberá contar con un sitio web desde donde se podrá contratar la opción que más se ajuste a sus clientes.

La idea principal es que se pueda elegir entre las siguientes opciones de tratamiento: para revertir la caída del pelo (uso diario, espuma), para estimular el crecimiento (uso diario, espuma más pastilla) y un combo para maximizar resultados (uso diario, 1 pastilla más espuma 2 veces). Cada una de estas opciones tiene un precio que puede optarse por pagar mensualmente o trimestralmente, luego del cual la suscripción se renueva automáticamente. En caso de querer dar de baja la suscripción podría hacerse en cualquier momento, teniendo en cuenta los tiempos de renovación automática.

El cliente que requiera contar con los servicios de «GrowStronger» deberá completar un formulario donde se pedirán datos personales, de contacto (número de celular y correo electrónico como mínimo), de su obra social (nombre, n.° de afiliado como mínimo para poder realizar la verificación correspondiente), antecedentes médicos y detalles de la caída del cabello. También se pedirán datos de la forma de pago (que deberán ser verificados), el cual no se hará efectivo hasta no contar con el aval de los profesionales. Este formulario será evaluado por un profesional asignado y en caso de que considere que el cliente está apto para el tratamiento que solicitó se informará de esto al cliente. El profesional puede considerar necesitar más información sobre el tratamiento del cliente, por lo cual se pondrá en contacto para programar una videollamada y poder completar la evaluación.

Si el tratamiento es confirmado, se informará de esto al cliente, que podrá confirmar el pago de la suscripción y seleccionar el tipo de membresía, es decir si es mensual o trimestral. Una vez confirmado el pago, el encargado de la empresa le asignará la farmacia que esté más cercana al domicilio consignado, que será la encargada de enviarle mensualmente el tratamiento elegido. Esto deberá notificarse a la farmacia. Una vez notificada la farmacia, el cliente recibirá un aviso de que en 48 hrs tendrá los insumos para iniciar su tratamiento. Estos insumos serán entregados mensualmente, mientras esté activa la suscripción.

El encargado de la empresa también deberá asignar los profesionales para que evalúen a los clientes, según la demanda de cada uno. Los profesionales serán notificados de los clientes que tienen asignados y deberán evaluarlos y actualizar el estado de su solicitud: ya sea aprobada, en análisis (cuando está pendiente la videollamada) o rechazada.

**Consigna.** Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de uso pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso «Contratar servicio», incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso «Contratar servicio»:

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(28)**

**Ejercicio 2.** Diseñe la interfaz web correspondiente a la contratación del servicio. **(16)**

*Los puntos son los de la copia que circuló como modelo. En la hoja que se tomó el 3 de marzo de 2022, el ejercicio 1 vale 70 en total, sin detallarlos, y el ejercicio 2 vale 30.*

## La trampa del enunciado

> [!WARNING] ¿Dónde termina «Contratar servicio»?
> El enunciado sigue de largo hasta la farmacia. Pero en el medio **otra persona** evalúa el formulario, quizás al día siguiente. Un caso de uso es una sesión de **un actor** con el sistema que le deja un resultado. Entonces *Contratar servicio* termina cuando la **solicitud queda registrada** y pendiente de evaluación. Evaluar y confirmar la suscripción son **otros** casos de uso.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de GrowStronger](../../assets/diagramas/grow-cu.svg)

**Decisiones**

- **Obra social**, **sistema de pago** y **farmacia** son actores: están afuera y el sistema interactúa con ellos.
- **Tiempo** dispara *Renovar suscripción*: nadie la pide, ocurre cuando vence el período.
- *Programar videollamada* **extiende** a *Evaluar solicitud*: ocurre solo **si falta información**. Es el uso correcto de `«extend»`.
- «Verificar afiliado» y «Verificar forma de pago» son **pasos**, no casos de uso: solos no le dejan nada al cliente.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Contratar servicio»**

**Actor:** Cliente. **Actores secundarios:** Obra social, Sistema de pago.

**Precondición:** hay tratamientos cargados, con sus precios.

**Poscondición:** la solicitud queda registrada como pendiente de evaluación, con la afiliación y la forma de pago verificadas. No se cobró nada.

**Camino estándar**

1. El cliente indica que quiere contratar un servicio.
2. El sistema muestra los tratamientos con sus precios.
3. El cliente elige un tratamiento.
4. El sistema solicita los datos personales, de contacto y de la obra social.
5. El cliente ingresa los datos.
6. El sistema verifica que no tenga otra solicitud en curso y le consulta la afiliación a la obra social.
7. La obra social confirma que está afiliado.
8. El sistema solicita los antecedentes médicos y los detalles de la caída del cabello.
9. El cliente ingresa los datos médicos.
10. El sistema solicita la forma de pago.
11. El cliente ingresa los datos de pago.
12. El sistema le pide al sistema de pago que la verifique.
13. El sistema de pago confirma que es válida.
14. El sistema muestra el resumen y aclara que no se cobra hasta la aprobación de un profesional.
15. El cliente confirma.
16. El sistema registra la solicitud como pendiente de evaluación e informa su número.

**Caminos alternativos**

**6.a El cliente ya tiene una solicitud en curso**

1. El sistema informa el estado de esa solicitud.
2. Finaliza el caso de uso.

**7.a La obra social no reconoce al afiliado**

1. El sistema informa que no pudo verificar la afiliación.
2. El cliente corrige los datos.
3. Ir a 6.

**13.a La forma de pago es rechazada**

1. El sistema informa el rechazo.
2. Ir a 10.

> [!NOTE] «El cliente no es apto» no va acá
> Es el error más común en este modelo. Que no sea apto lo decide el **profesional** en *Evaluar solicitud*. Es un alternativo de **ese** caso de uso.

## 2a. Tarjetas CRC

![Tarjetas CRC de Solicitud, Tratamiento y FichaMedica](../../assets/diagramas/grow-crc.svg)

Piden clases **entidad**: por eso no van las pasarelas ni la clase principal.

## 2b y 2c. Diagrama de clases

![Clases que realizan «Contratar servicio»](../../assets/diagramas/grow-clases.svg)

**Decisiones**

- **`PasarelaObraSocial` y `PasarelaPago`** representan a los sistemas externos adentro del nuestro. Si mañana cambia el proveedor de pagos, cambia **una** clase. Es **Variaciones protegidas** e **Indirección** ([GRASP](../teoria/3.3-solid-y-grasp.md)).
- **`Solicitud` ◆— `FichaMedica`** y **◆— `FormaPago`**: no tienen sentido sin la solicitud.
- **`Solicitud` — `Tratamiento`** es asociación: el tratamiento existe aunque nadie lo pida.
- **`FormaPago` guarda una `referencia`**, no el número de la tarjeta: es el dato que devuelve el sistema de pago. Es una decisión de seguridad y conviene decirla.
- Los **tres tratamientos** son objetos de una misma clase, no tres subclases: cambian los datos, no el comportamiento.

## 2d. Diagrama de secuencia

![Secuencia del camino estándar de «Contratar servicio»](../../assets/diagramas/grow-secuencia.svg)

**`ref` Registrar solicitud** (paso 16)

![Registrar solicitud](../../assets/diagramas/grow-ref-registrar.svg)

- La lista de tratamientos es **completa**: la entrega directamente `GrowStronger`.
- `tieneSolicitudEnCurso(dni)` es una búsqueda **por clave**. En el camino estándar no encuentra a nadie, y por eso después se crea el cliente. Si ya existiera, se usaría el que devuelve `get(dni)`: un segundo `create` lo dejaría repetido.
- Las verificaciones son **consultas**: el controlador va directo a la pasarela.
- El registro es un **alta**: pasa por `GrowStronger`.
- La solicitud nace con estado «pendiente» dentro de su `create`.

> [!NOTE] Las siglas
> `LT`: lista de tratamientos. `dp`: datos personales. `dm`: datos médicos. `dfp`: datos de la forma de pago. `LCl`: lista de clientes. `LS`: lista de solicitudes.

## Ejercicio 2. Página para contratar

Es un **formulario largo** con datos sensibles. El riesgo es que la persona lo abandone o no confíe. Por eso se divide en **pasos**. Se muestra el segundo.

![Página de contratación, paso «Tus datos»](../../assets/diagramas/grow-pantalla.svg)

| N.º | Decisión | Por qué |
|:---:|:---|:---|
| 1 | Sin menú de secciones: solo logo, ayuda y salida | La guía de la cátedra dice que en los formularios conviene una navegación **reducida** (rec. 6) |
| 2 | Cinco pasos con nombre, el actual marcado | Baja la carga de memoria y muestra cuánto falta |
| 3 | Datos agrupados por tema, etiqueta **arriba** de cada campo | Zonas definidas (rec. 3); la etiqueta no desaparece al escribir |
| 4 | Error al lado del campo, con la solución y un ejemplo | Si hay un error, decir cómo se arregla (Shneiderman, regla 5). No depende solo del color (rec. 12) |
| 5 | Obra social en una **lista**; ayuda para encontrar el número | Previene errores: elegir es más seguro que escribir |
| 6 | Resumen siempre visible, con «Hoy no pagás nada» | Sinceridad y confianza (rec. 11); reconocer en vez de recordar |
| 7 | El botón dice qué sigue; «Volver» está, pero pesa menos | Botones claros (rec. 1) y el usuario en control (Shneiderman, regla 7) |

**Los otros pasos, en una línea**

- **Tratamiento**: tres tarjetas con un botón de opción, los insumos, el modo de uso y los dos precios.
- **Salud**: casillas para los antecedentes frecuentes, un campo para otros y opciones para la caída («¿desde cuándo?»).
- **Pago**: tipo de tarjeta detectado por el número, aviso de conexión segura.
- **Confirmar**: resumen con «Cambiar» en cada bloque y el botón «Enviar solicitud».

## Para el oral: la solicitud tiene estados

El enunciado lo dice: «aprobada, en análisis o rechazada». Es el ejemplo perfecto si te preguntan **cuándo conviene una máquina de estados**.

![Máquina de estados de Solicitud](../../assets/diagramas/grow-estados.svg)

> [!TIP] Cómo contestarlo
> «Conviene cuando el objeto es **dependiente del estado**: responde distinto al mismo evento según en qué estado está. Una solicitud *pendiente* se puede evaluar; una *rechazada*, no. Si después lo quiero implementar sin un `switch` gigante, uso el patrón **State**.» Más en [máquina de estados](../teoria/3.2c-maquina-de-estados-y-actividades.md) y [patrones](../teoria/6.1-patrones-de-diseno.md).

## Encontrá los errores: otra resolución

Circula una copia de este modelo con la descripción resuelta por alguien que lo estaba practicando. Es literal. Leela con la hoja tapada desde la tabla y anotá qué le corregirías: es el mismo ejercicio que hace quien te toma.

> **C-01 Contratar servicio.** **Actor:** Cliente. **Descripción:** El cliente contrata un servicio.
>
> **Precondición:** El cliente ya seleccionó la opción de contratar servicio.
>
> 1. El sistema despliega un formulario para completar con los datos del cliente (nombre, dni, obra social, etc) y un tratamiento.
> 2. El cliente completa el formulario con sus datos y lo envía.
> 3. El sistema verifica que existe el afiliado de la obra social.
> 4. El sistema solicita los datos de la tarjeta para el abono.
> 5. El cliente completa los datos.
> 6. El sistema verifica que los datos son correctos.
> 7. El sistema envía el formulario para ser evaluado.
> 8. Se le informa al cliente que fue aprobado su formulario.
> 9. El cliente elige una membresía y realiza el pago.
> 10. El sistema confirma.
> 11. Fin.
>
> **Flujo alternativo 7: El cliente no es apto para el tratamiento.** 7.1 El sistema notifica al cliente que no es apto para el tratamiento. 7.2 Fin.
>
> **Flujo alternativo 7: Se necesita más información del cliente.** 7.1 El sistema notifica al cliente que se necesita más información y notifica sobre la fecha de la videollamada.
>
> **Poscondición:** Se contrata el servicio.

Su diagrama de casos de uso tenía tres actores: *Cliente* (Dar baja suscripción, Contratar servicio, Completar formulario), *Profesional* (Evaluar formulario, Programar videollamada, Evaluar cliente) y *Encargado* (Asignar profesionales).

| Qué está mal | Por qué | Cómo queda |
|:---|:---|:---|
| Los pasos 7 a 10 | Entre el 7 y el 8 trabaja **otra persona**, quizás al día siguiente. Son varias sesiones: no es **un** caso de uso | Termina cuando la solicitud queda **registrada** |
| Los dos alternativos | No apto y más información los decide el **profesional**. Son de *Evaluar solicitud* | Afiliado no reconocido y pago rechazado |
| Dos alternativos con el **mismo número**, y uno sin final | No se sabe cuál es cuál ni a dónde vuelve | `6.a`, `6.b`, cada uno con «Ir a…» o «Finaliza» |
| La precondición | «Seleccionó la opción» es el **paso 1** | Lo que tiene que ser cierto antes: hay tratamientos cargados |
| La poscondición | Repite el nombre. No dice qué quedó guardado | «La solicitud queda pendiente de evaluación. No se cobró nada» |
| «El sistema verifica…» en los pasos 3 y 6, sin alternativo | Si algo se verifica, **puede fallar** | Un alternativo por cada verificación |
| «El sistema confirma» | ¿Qué confirma? | «Registra la solicitud e informa su número» |
| Pide todo junto en el paso 1, y también el tratamiento | Se pierde la conversación. La cátedra descuenta «ingresa todo junto» | Primero elige; después da los datos, por tema |
| Sin sistema de pago, obra social ni farmacia en el diagrama | «¿Y la entidad bancaria?» | Son actores **secundarios** |
| *Completar formulario* como caso de uso | Es un **paso** de *Contratar servicio* | Afuera |
| Faltan asignar la farmacia y renovar | Se perdió la segunda mitad del enunciado | Leer verbo por verbo |

**Lo que está bien:** alterna cliente y sistema, verifica la afiliación **y** el pago antes de seguir, y no nombra botones ni ventanas.

## Autocorrección

- [ ] *Contratar servicio* termina al registrar la solicitud, no al recibir los insumos.
- [ ] «No apto» no está entre mis alternativos.
- [ ] Los sistemas externos son actores en el diagrama de casos de uso.
- [ ] Las tres CRC son de clases entidad.
- [ ] No hice subclases para los tres tratamientos.
- [ ] Mi página dice cuándo se cobra.
- [ ] Encontré al menos siete de los errores de la otra resolución.

*Fuentes: final del 3 de marzo de 2022; «Modelo de Final YAPA», «modelo de final dds» y «Un final», tres copias del mismo modelo, del material que comparten los estudiantes (la resolución con errores es de la última); convenciones de la cátedra (2026); guía de usabilidad de la cátedra (guía 1, 2026); Larman c. 6 (alcance de un caso de uso) y c. 17 (GRASP).*
