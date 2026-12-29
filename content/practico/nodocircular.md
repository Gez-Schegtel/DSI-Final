---
title: "Tercera instancia de evaluación 2026: NodoCircular"
corto: "NodoCircular (2026)"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Es la **parte práctica de 2026**, la tercera instancia de evaluación («Diseño de solución informática»). Trae dos cosas que antes no estaban: la **descripción ya viene escrita** y hay que respetarla, y se pide **derivar el pseudocódigo** de una tarjeta CRC. Cierra con un patrón para justificar.
>
> El enunciado es literal. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial.

## Enunciado

Original: [enunciado, en dos fotos](../../material/examenes/ie3-2026-nodocircular.pdf).

Una ciudad universitaria implementará NodoCircular, una plataforma que permite compartir equipos tecnológicos entre estudiantes, docentes y no docentes. La iniciativa busca facilitar el acceso a herramientas costosas y reducir la compra de equipos que se utilizan ocasionalmente.

La red dispone de estaciones con casilleros inteligentes donde se almacenan kits de robótica, sensores ambientales, cámaras térmicas e instrumentos de medición. Cada equipo posee un identificador único, pertenece a una categoría y tiene una condición operativa: apto para préstamo, pendiente de revisión o en mantenimiento.

Los miembros de la comunidad universitaria (docentes, no docentes, estudiantes) registrados, tienen una estación asignada, que se les asigna una vez se los registra en el sistema. A su vez pueden consultar los equipos disponibles por categoría y período de uso. Para realizar una reserva de equipo el sistema verifica que: el miembro de la comunidad universitaria se encuentre habilitado para reservar y que no haya reservas superpuestas para ese período. Si se cumplen las condiciones, el sistema muestra los equipos disponibles para que el miembro de la comunidad universitaria seleccione y luego registra la reserva como confirmada. Si no hay disponibilidad, informa la situación. El miembro de la comunidad universitaria puede cancelar una reserva confirmada mientras no haya retirado el equipo.

Para que un miembro de la comunidad universitaria se encuentre habilitado a reservar no debe tener préstamos vencidos. Para que sea más ágil la consulta de si se encuentra habilitado o no, el sistema ejecuta automáticamente un proceso nocturno que barre todos los préstamos vigentes y actualiza la situación de cada persona, indicando si se encuentra o no habilitado.

Cuando comienza el período reservado, el miembro de la comunidad universitaria solicita el retiro desde la aplicación. El sistema genera una autorización temporal de apertura. Un servicio externo de casilleros inteligentes controla la apertura y comunica al sistema si el equipo fue retirado. La reserva pasa a "en uso" únicamente cuando llega esa confirmación. Si transcurren dos horas desde el inicio del período sin que se concrete el retiro, la reserva pasa a "expirada" y el equipo queda liberado para otras reservas.

El miembro de la comunidad universitaria realiza la devolución y puede informar daños o fallas. El servicio de casilleros comunica cuándo el equipo fue depositado. A partir de esa confirmación, la reserva pasa a "devuelta" y el equipo queda pendiente de revisión. Un técnico inspecciona el equipo y registra el resultado: si está en condiciones, la reserva se cierra y el equipo vuelve a estar apto para préstamo; si presenta una falla, la reserva se cierra con incidencia y el equipo pasa a mantenimiento.

Cuando termina el período de uso y el equipo aún no fue devuelto, la reserva pasa a vencida. El miembro de la comunidad universitaria puede devolverlo igualmente, pero no puede realizar nuevas reservas hasta regularizar la situación.

Cada cambio de estado de una reserva debe informarse al miembro de la comunidad universitaria. Inicialmente se utilizarán correo electrónico y notificaciones de la aplicación, aunque se prevé incorporar otros medios. El administrador gestiona estaciones, equipos y categorías. El técnico registra las revisiones y la finalización de los trabajos de mantenimiento.

**Ejercicio 1.** Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(15)**

**Ejercicio 2.** Caso de uso: Devolver equipo.

**Actores principales:** Miembro de la comunidad universitaria (MCU). **Precondiciones:** El MCU está registrado y autenticado.

**Camino Estándar:**

1. El MCU selecciona la opción "Devolver equipo".
2. El sistema muestra los préstamos vigentes del usuario.
3. El MCU selecciona el equipo a devolver.
4. El sistema consulta si quiere informar fallas.
5. El MCU no informa fallas.
6. El sistema muestra información del préstamo.
7. El MCU ingresa la devolución con la descripción correspondiente.
8. El sistema confirma la devolución.

Realización del caso de uso "Devolver equipo":

a. Confeccionar 2 tarjetas CRC (Solo clases entidad, a excepción de la clase que representa el sistema). Elegir 1 para derivar el pseudocódigo (o el código en su lenguaje preferido) de las tarjetas CRC. **(15)**

b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(35)**

c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(25)**

**Ejercicio 3.** Proponer y representar un patrón que permita comunicar los cambios de estado a distintos mecanismos de notificación. Justificar su elección. **(10)**

## Las trampas del enunciado

> [!WARNING] Leelo dos veces antes de dibujar
> - **Reserva y préstamo son el mismo objeto.** «La reserva pasa a en uso», «la reserva pasa a vencida». Los «préstamos vigentes» son las reservas que están **en uso o vencidas**.
> - **El equipo y la reserva tienen cada uno su estado.** El equipo: apto, pendiente de revisión o en mantenimiento. La reserva: confirmada, en uso, devuelta y las demás.
> - **Devolver no deja el equipo disponible.** Queda **pendiente de revisión** hasta que lo mire un técnico.
> - **El servicio de casilleros es externo**: es un actor, y adentro del sistema hace falta una clase que hable con él.
> - **Devolver tampoco habilita a la persona.** Eso lo recalcula el proceso nocturno, que dispara el **Tiempo**.
> - **«A excepción de la clase que representa el sistema»**: `NodoCircular` no puede ser una de las dos tarjetas.

## Ejercicio 1. Diagrama de casos de uso

![Diagrama de casos de uso de NodoCircular](../../assets/diagramas/nodo-cu.svg)

**Decisiones**

- **El Tiempo dispara tres casos de uso**: el proceso nocturno, la expiración a las dos horas y el vencimiento. Son los más fáciles de olvidar, porque nadie los pide.
- **Servicio de casilleros** participa en *Retirar* y en *Devolver*: controla la apertura y avisa.
- **`«extend»` de *Informar falla***: en la descripción, el sistema pregunta y la persona puede decir que no.
- **`«include»` a *Consultar equipos disponibles***: reservar siempre pasa por ahí, y también se puede consultar sin reservar.
- **Notificar no es un caso de uso**: es una consecuencia de cada cambio. Se resuelve en el ejercicio 3.
- **Asignar la estación** es un paso de *Registrarse*. El enunciado dice «se los registra» sin decir quién. Si interpretás que lo hace el administrador, movelo y anotá el supuesto.

## Ejercicio 2a. Tarjetas CRC y pseudocódigo

![Tarjetas CRC de Reserva y Equipo](../../assets/diagramas/nodo-crc.svg)

Conviene elegir las dos clases que **cambian** en este caso. Para el pseudocódigo va mejor `Reserva`, que tiene más responsabilidades y colaboraciones.

### Cómo se deriva

| En la tarjeta | En el código |
|:---|:---|
| Responsabilidad de **conocer** un dato | Un **atributo** y, si otro lo pide, un `get` |
| Responsabilidad de **hacer** o determinar | Un **método** |
| **Colaborador** | Una **referencia** a esa clase y un mensaje dentro del método |

```java
public class Reserva {
    // Conocer su número, su período y su estado
    private int numero;
    private DateTime desde;
    private DateTime hasta;
    private EstadoReserva estado;

    // Conocer el equipo reservado. Colabora: Equipo
    private Equipo equipo;

    // Colabora: Devolucion. Está vacía hasta que se devuelve
    private Devolucion devolucion;

    public Equipo getEquipo() { return equipo; }

    // Determinar si es un préstamo vigente
    public boolean estaVigente() {
        return estado == EstadoReserva.EN_USO
            || estado == EstadoReserva.VENCIDA;
    }

    // Registrar la devolución con su descripción
    public void devolver(string desc) {
        devolucion = new Devolucion(desc);
        equipo.dejarPendienteDeRevision();
        estado = EstadoReserva.DEVUELTA;
    }
}
```

> [!TIP] Una responsabilidad no es siempre un método
> «Registrar la devolución» es una sola responsabilidad y reparte trabajo entre tres objetos. Y «conocer su número» puede no tener ningún método. Lo que tiene que cerrar es al revés: **cada método tiene que venir de una responsabilidad**.

La otra tarjeta, por si elegís esa:

```java
public class Equipo {
    private string identificador;
    private string nombre;
    private CondicionOperativa condicion;
    private Categoria categoria;
    private Estacion estacion;

    public void dejarPendienteDeRevision() {
        condicion = CondicionOperativa.PENDIENTE_DE_REVISION;
    }
}
```

## Ejercicio 2b. Diagrama de clases

![Clases que realizan «Devolver equipo»](../../assets/diagramas/nodo-clases.svg)

**Decisiones**

- **`Reserva` ◆— `Devolucion`** con `0..1`: aparece recién al devolver, y sin la reserva no existe.
- **`Reserva` → `Equipo`** es asociación: el mismo equipo tiene muchas reservas a lo largo del tiempo.
- **`PasarelaCasilleros`** representa al servicio externo. Si cambia el proveedor, cambia una sola clase.
- **`habilitado` es un atributo** y no se calcula en el momento. Lo dice el texto: lo actualiza un proceso nocturno «para que sea más ágil».
- **Los estados y los tipos son enumeraciones**. No hay subclases para docentes, no docentes y estudiantes: hacen lo mismo.
- **`Miembro` tiene una estación asignada** y el equipo está guardado en otra, o en la misma. Son dos relaciones distintas.

> [!NOTE] ¿Y si hago una clase `Prestamo`?
> También se puede: la reserva se cumple y nace un préstamo. Pero entonces los estados se reparten entre las dos, y el enunciado se los pone todos a la reserva. Con una sola clase se dibuja menos y se contradice menos.

## Ejercicio 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Devolver equipo»](../../assets/diagramas/nodo-secuencia.svg)

**`ref` Buscar préstamos vigentes** (paso 2)

![Buscar los préstamos vigentes del miembro](../../assets/diagramas/nodo-ref-buscar.svg)

**`ref` Registrar devolución** (paso 8)

![Registrar la devolución](../../assets/diagramas/nodo-ref-registrar.svg)

- **Seguí los pasos de la descripción uno por uno.** Ya viene dada: si tu secuencia muestra la información del préstamo antes de preguntar por las fallas, no coincide.
- La pregunta por las fallas va **aunque la respuesta sea no**. Es un paso del camino estándar.
- **Los préstamos vigentes son una lista filtrada**: la arma `Miembro`, que conoce sus reservas.
- **La confirmación del casillero** está entre los pasos 7 y 8. La descripción no la nombra, pero el enunciado dice que la reserva pasa a devuelta «a partir de esa confirmación».
- **Es una modificación**, así que pasa por `NodoCircular`.

> [!NOTE] Las siglas
> `m`: miembro. `LR`: lista de reservas. `LPV`: lista de préstamos vigentes. `r`: la reserva elegida. `eq`: equipo. `desc`: la descripción que escribe la persona.

## Ejercicio 3. Avisar los cambios de estado

El patrón es **Observer**.

![Observer aplicado a los avisos de NodoCircular](../../assets/diagramas/nodo-observer.svg)

**Quién es quién:** `Reserva` es el sujeto concreto, y cada mecanismo de notificación, un observador concreto. Al crear una reserva, `NodoCircular` le agrega los que estén activos.

**Cómo justificarlo**

1. **Es una relación de uno a muchos.** Cambia una reserva y tienen que enterarse varios mecanismos.
2. **«Se prevé incorporar otros medios»** es la pista: un medio nuevo es una clase nueva que implementa `Observador`. `Reserva` no se toca. Es el principio **abierto/cerrado**.
3. **Bajo acoplamiento**: `Reserva` conoce la interfaz, no sabe si del otro lado hay un correo o una aplicación.
4. **No se olvida ningún aviso**: todos los cambios pasan por `cambiarEstado()`, y ahí se notifica.

> [!TIP] La repregunta: ¿por qué no Strategy?
> Porque *Strategy* **elige uno** entre varios algoritmos que hacen lo mismo. Acá se usan **todos a la vez**, y quien los dispara es un cambio de estado. Si la consigna fuera «el usuario elige por qué medio lo avisan», la respuesta sería *Strategy*.
>
> **La desventaja**, por si la piden: si un observador falla o tarda, demora a los demás, y el orden de los avisos no está garantizado.

Con el patrón puesto, `devolver()` cambia una línea: en lugar de asignar el estado, llama a `cambiarEstado(EstadoReserva.DEVUELTA)`.

## Para seguir practicando: los estados de la reserva

No lo pedían acá, pero el [final de octubre](bicicletas.md) pidió una máquina de estados, y este enunciado tiene una completa.

![Máquina de estados de Reserva](../../assets/diagramas/nodo-estados.svg)

- **Tres eventos no los dispara una persona**: el retiro y el depósito los avisa el casillero, y el vencimiento lo dispara el reloj.
- *Vencida* **no es un final**: se puede devolver igual.
- La reserva pasa a *En uso* **únicamente** con la confirmación. Pedir el retiro es una transición interna.
- **Cancelar** solo sale de *Confirmada*. «Mientras no haya retirado el equipo» no necesita guarda: el estado ya lo dice.

## Autocorrección

- [ ] Hay tres casos de uso del Tiempo
- [ ] El servicio de casilleros es un actor
- [ ] Ninguna de mis dos tarjetas es la clase del sistema
- [ ] Cada método del pseudocódigo sale de una responsabilidad de la tarjeta
- [ ] Al devolver, el equipo queda pendiente de revisión y no disponible
- [ ] La secuencia tiene los ocho pasos, en el mismo orden
- [ ] La devolución se registra después de que el casillero confirma
- [ ] Justifiqué el patrón con una frase del enunciado

*Fuentes: tercera instancia de evaluación, parte práctica (2026), en fotos del original; convenciones de la cátedra (guías 2, 4 y 5, 2026); Gamma (Observer y Strategy); Wirfs-Brock (tarjetas CRC).*
