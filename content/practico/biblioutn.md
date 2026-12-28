---
title: "Caso resuelto: BiblioUTN"
corto: "BiblioUTN"
subtitle: "Práctico"
---

> [!IMPORTANT] Por qué hacer este caso
> Es el ejercicio extra **2026** de la cátedra y el más completo: casos de uso con `«include»`, **tres** realizaciones con pseudocódigo, un **patrón** para justificar y una máquina de estados. La resolución es **propia**, con las convenciones de la cátedra y lo que [corrigió en clase](../examenes/que-descuentan.md#en-2024-prestamo-y-devolucion-de-libros) sobre préstamos y devoluciones. No es una corrección oficial.

Para resolver sin ver las respuestas, bajá el original: [ejercicio extra «BiblioUTN», en PDF](../../material/2026/extra-biblioutn.pdf).

## Enunciado

Cada cuatrimestre, la Biblioteca de la Facultad Regional Resistencia cierra el año con un faltante de ejemplares que nadie sabe explicar. El último inventario detectó más de cuarenta libros sin devolver, varios de ellos prestados a personas que se habían recibido o dejado la carrera hacía meses. El problema es que el préstamo se registra en fichas de papel y la condición de estudiante regular se da por supuesta: el bibliotecario no tiene forma rápida de consultarla.

Para resolverlo, la Secretaría Académica encarga BiblioUTN, una aplicación para el mostrador de la biblioteca que lleva el control del catálogo y de los préstamos, y que obtiene la situación académica de cada estudiante directamente del sistema de Alumnado, que sigue siendo el responsable de esa información.

La biblioteca tiene un catálogo de libros. De cada libro se registran título, autores, editorial y año, y puede haber varios ejemplares físicos, cada uno identificado por un código de inventario. Un ejemplar puede estar disponible, prestado, en reparación o dado de baja. Cada estudiante se identifica por su número de legajo. Un préstamo pertenece a un estudiante y puede incluir varios libros, cada uno con su fecha límite de devolución, que depende del tipo de préstamo: a domicilio (7 días) o en sala (mismo día).

El equipo de desarrollo trabaja en tres funcionalidades:

**Registrar préstamo.** Cuando un estudiante se presenta en el mostrador, el bibliotecario ingresa su legajo y los ejemplares que quiere llevar. El sistema verifica con el sistema de Alumnado que sea estudiante regular. Si no lo es, no se presta. Tampoco se presta a un estudiante que tenga libros vencidos sin devolver. Un estudiante no puede tener más de tres ejemplares prestados al mismo tiempo. Al confirmar el préstamo, los ejemplares pasan a estado prestado.

**Registrar devolución.** El estudiante puede devolver todos los ejemplares de un préstamo juntos o de a uno. Si devuelve fuera de término, queda sancionado sin poder pedir préstamos por tantos días como días de atraso tuvo. La biblioteca quiere conservar el historial de sanciones de cada estudiante: motivo, fecha de inicio y fecha de fin.

**Renovar préstamo.** El estudiante puede pedir extender la fecha de devolución de uno o más ejemplares, siempre que no estén vencidos y que siga siendo estudiante regular al momento de renovar. Cada ejemplar se puede renovar como máximo dos veces. Se debe registrar cada renovación: fecha anterior, fecha nueva y quién la realizó.

Un rol administrativo se encarga del alta de bibliotecarios, del catálogo de libros y del registro de ejemplares.

**Consigna**

1. Realizar el Diagrama de CU completo.
2. El CU «Registrar préstamo»:

   a. Realizar la descripción del CU «Registrar préstamo». Describir al menos 2 caminos alternativos.

   b. Realización del CU «Registrar préstamo»:

      i. Confeccionar las tarjetas CRC.

      ii. Realizar el Diagrama de clases con atributos, métodos, asociaciones, cardinalidad y navegabilidad. Derive el pseudocódigo a partir del diagrama de clases.

      iii. Desarrollar el diagrama de secuencia UML correspondiente al camino estándar del CU.

3. El CU «Registrar devolución». El original repite los mismos incisos, a y b.
4. El CU «Renovar Préstamo», también con los mismos incisos.
5. Los estudiantes se quejan de que los libros más pedidos nunca están disponibles. Por eso, la biblioteca incorpora una **lista de espera**: cuando un estudiante busca un libro y no hay ejemplares disponibles, puede anotarse para que le avisen cuando se libere uno. Cuando se registra la devolución de un ejemplar y este queda disponible, deben ocurrir varias cosas. Se avisa por correo electrónico a los estudiantes anotados en la lista de espera de ese libro. Se envía también una notificación a la app móvil de la facultad para quienes la tengan instalada. Y se actualiza el panel de estadísticas de la biblioteca, que muestra en tiempo real la cantidad de ejemplares disponibles por libro. La biblioteca ya anticipa que en el futuro querrá sumar otros avisos, por ejemplo, un mensaje por WhatsApp o un aviso al docente de la cátedra que recomienda el libro. Quiere poder agregarlos sin modificar la lógica de la devolución. Se pide:

   a. Identificar qué patrón de diseño resuelve este problema y justificar su elección en relación con el requisito de agregar nuevos avisos sin modificar la devolución.

   b. Realizar el diagrama de clases de la solución.

6. Modele el diagrama de estado de la clase EJEMPLAR.

## Ejercicio 1. Diagrama de casos de uso

![Diagrama de casos de uso de BiblioUTN](../../assets/diagramas/biblio-cu.svg)

> [!WARNING] El estudiante no es actor
> Se presenta en el mostrador, pero **el que usa el sistema es el bibliotecario**. Es la misma pregunta de la cátedra sobre el cliente y el cajero ([casos de uso](../teoria/3.2b-casos-de-uso-e-interaccion.md)). Recién sería actor en el ejercicio 5, si se anota solo en la lista de espera.

- **`«include»` bien usado**: *Registrar préstamo* y *Renovar préstamo* verifican **siempre** la condición de regular. Se saca afuera para no escribirlo dos veces.
- **Sistema de Alumnado** es un actor secundario: responde una consulta.

## Ejercicio 2. Registrar préstamo

### Descripción

**Descripción de caso de uso: «Registrar préstamo»**

**Actor:** Bibliotecario. **Actor secundario:** Sistema de Alumnado.

**Precondición:** el bibliotecario está autenticado.

**Poscondición:** el préstamo queda registrado, cada ejemplar tiene su fecha límite y pasa a estar prestado.

**Camino estándar**

1. El bibliotecario indica que quiere registrar un préstamo.
2. El sistema solicita el legajo del estudiante.
3. El bibliotecario ingresa el legajo.
4. El sistema le consulta a Alumnado si el estudiante es regular.
5. Alumnado responde que es regular.
6. El sistema verifica que no tenga ejemplares vencidos ni una sanción vigente. Solicita el tipo de préstamo y los ejemplares.
7. El bibliotecario ingresa el tipo de préstamo y los ejemplares.
8. El sistema verifica que los ejemplares estén disponibles y que el estudiante no supere los tres. Muestra el resumen.
9. El bibliotecario confirma.
10. El sistema registra el préstamo e informa su número y las fechas límite.

**Caminos alternativos**

**5.a El estudiante no es regular**

1. El sistema informa que no se le puede prestar.
2. Finaliza el caso de uso.

**5.b Alumnado no responde**

1. El sistema informa que ahora no puede verificar la condición de regular.
2. Finaliza el caso de uso.

**6.a El estudiante tiene ejemplares vencidos o una sanción vigente**

1. El sistema informa el motivo y, si es una sanción, hasta cuándo dura.
2. Finaliza el caso de uso.

**8.a Un ejemplar no está disponible**

1. El sistema informa en qué estado está.
2. El bibliotecario lo quita o ingresa otro.
3. Ir a 8.

**8.b Se superan los tres ejemplares**

1. El sistema informa cuántos puede llevar.
2. El bibliotecario quita los que sobran.
3. Ir a 8.

### Tarjetas CRC

![Tarjetas CRC de Estudiante, Prestamo y Ejemplar](../../assets/diagramas/biblio-crc.svg)

### Diagrama de clases

![Clases que realizan «Registrar préstamo»](../../assets/diagramas/biblio-clases.svg)

**Decisiones**

- **`Libro` y `Ejemplar` son clases distintas.** El título es del libro; el estado, de cada ejemplar. Es la trampa del dominio.
- **`LineaPrestamo`** existe porque cada ejemplar tiene **su** fecha límite y **su** fecha de devolución: se devuelven de a uno y se renuevan por separado.
- **`Prestamo` ◆— `LineaPrestamo` es `1..3`**: la regla de negocio aparece en la cardinalidad.
- **`Estudiante` — `Prestamo` es bidireccional**, por eso no lleva flecha. Al prestar se pregunta «¿tiene vencidos?» (del estudiante a los préstamos). Al devolver, «¿a quién sanciono?» (del préstamo al estudiante).
- **`TipoPrestamo`** es una clase con sus días y no dos subclases: solo cambia un **dato**.

### Pseudocódigo

Sale directo de la navegabilidad: flecha a muchos es una **lista**, flecha a uno es un **atributo**, sin flecha van **las dos** referencias.

```java
public class BiblioUTN {
    private string direccion;
    private string telefono;
    private List<Estudiante> estudiantes;
    private List<Libro> libros;
    private List<Prestamo> prestamos;
    private List<TipoPrestamo> tiposPrestamo;

    public Prestamo agregarPrestamo(Estudiante e, TipoPrestamo tp, List<Ejemplar> LSel) {
        Prestamo p = new Prestamo(e, tp, hoy());
        for (Ejemplar ej in LSel)
            p.agregarLinea(ej);
        prestamos.add(p);
        e.agregarPrestamo(p);        // bidireccional: se actualizan las dos puntas
        return p;
    }
}

public class Estudiante {
    private string legajo;
    private string nombre;
    private string email;
    private List<Prestamo> prestamos;
    private List<Sancion> sanciones;

    public boolean estaHabilitado() {
        for (Sancion s in sanciones)
            if (s.estaVigente()) return false;
        for (Prestamo p in prestamos)
            if (p.tieneVencidos()) return false;
        return true;
    }
}

public class Prestamo {
    private int numero;
    private Date fecha;
    private Estudiante estudiante;
    private TipoPrestamo tipo;
    private List<LineaPrestamo> lineas;

    public void agregarLinea(Ejemplar ej) {
        lineas.add(new LineaPrestamo(ej, tipo.calcularFechaLimite(fecha)));
        ej.prestar();
    }
}

public class LineaPrestamo {
    private Date fechaLimite;
    private Date fechaDevolucion;
    private Ejemplar ejemplar;
}

public class Libro {
    private string titulo;
    private List<string> autores;
    private string editorial;
    private int anio;
    private List<Ejemplar> ejemplares;
}

public class Ejemplar {
    private string codigoInventario;
    private string estado;
    private Libro libro;
}
```

### Diagrama de secuencia

![Secuencia del camino estándar de «Registrar préstamo»](../../assets/diagramas/biblio-secuencia.svg)

**`ref` Registrar préstamo** (paso 10)

![Alta del préstamo](../../assets/diagramas/biblio-ref-registrar.svg)

- `getEstudiante(legajo)` y `getEjemplar(codigo)` son **búsquedas indexadas**: van directo, sin `loop`.
- `estaHabilitado()` y `estaDisponible()` son **consultas**: el controlador le habla directo a la clase.
- `agregarPrestamo(…)` es un **alta**: pasa por `BiblioUTN`.
- `LTP`: tipos de préstamo. `LC`: códigos ingresados. `LSel`: ejemplares seleccionados. `LP`: préstamos.

## Ejercicio 3. Registrar devolución

### Devolución: descripción

**Descripción de caso de uso: «Registrar devolución»**

**Actor:** Bibliotecario.

**Precondición:** el bibliotecario está autenticado.

**Poscondición:** cada ejemplar que volvió tiene su fecha de devolución y queda disponible. Si volvió tarde, el estudiante queda sancionado.

**Camino estándar**

1. El bibliotecario indica que quiere registrar una devolución.
2. El sistema solicita el código de un ejemplar.
3. El bibliotecario ingresa el código.
4. El sistema busca el préstamo al que pertenece. Muestra el estudiante, los ejemplares que faltan devolver y la fecha límite de cada uno.
5. El bibliotecario marca los que vuelven, indica si están sanos y confirma.
6. El sistema registra la devolución, deja disponibles los ejemplares e informa cuáles quedan por devolver.

**Caminos alternativos**

**4.a El ejemplar no figura como prestado**

1. El sistema lo informa.
2. Ir a 2.

**6.a Algún ejemplar vuelve fuera de término**

1. El sistema calcula los días de atraso y registra la sanción, con motivo, fecha de inicio y fecha de fin.
2. El sistema informa hasta cuándo el estudiante no puede pedir.
3. Finaliza el caso de uso.

**6.b Un ejemplar vuelve dañado**

1. El sistema registra la devolución y lo deja en reparación, no disponible.
2. El sistema informa cuáles quedan por devolver.
3. Finaliza el caso de uso.

«Todos los ejemplares de un préstamo juntos o de a uno» se resuelve entre el paso 4, que muestra el préstamo entero, y el 5, que marca lo que vuelve.

### Devolución: tarjetas CRC

![Tarjetas CRC de Prestamo, LineaPrestamo y Estudiante para la devolución](../../assets/diagramas/biblio-dev-crc.svg)

### Devolución: clases

![Clases que realizan «Registrar devolución»](../../assets/diagramas/biblio-dev-clases.svg)

**Decisiones**

- **Se busca por el ejemplar, no por el legajo.** Lo puede traer otra persona, y con el código alcanza para saber de qué préstamo es.
- **`getEstudiante()`, y no un atributo `legajoEstudiante` en `Prestamo`.** Del préstamo se llega al estudiante por la **asociación**. Es lo que [corrigió la cátedra](../examenes/que-descuentan.md#en-2024-prestamo-y-devolucion-de-libros) en este mismo caso de uso.
- **El atraso lo calcula `LineaPrestamo`**, que tiene las dos fechas (Experto). **La sanción la crea `Estudiante`**, que la contiene (Creador).
- **Una sanción por cada ejemplar atrasado**, en una lista. En un solo atributo, la segunda pisaría a la primera y se perdería el historial.
- **`devolver(sano)` cambia el estado del ejemplar.** Olvidarse de dejarlo disponible es otro error que marcaron en esa clase.

### Devolución: pseudocódigo

Solo lo que se agrega a lo del ejercicio 2:

```java
public class BiblioUTN {
    public Prestamo getPrestamo(string codigo);   // el que tiene ese ejemplar sin devolver

    public void registrarDevolucion(Estudiante e, List LSel) {
        for ((LineaPrestamo l, boolean sano) in LSel) {
            l.registrarDevolucion(hoy(), sano);
            if (l.diasDeAtraso() > 0)
                e.agregarSancion("Atraso", l.diasDeAtraso());
        }
    }
}

public class Estudiante {
    public void agregarSancion(string motivo, int dias) {
        sanciones.add(new Sancion(motivo, hoy(), hoy() + dias));
    }
}

public class Sancion {
    private string motivo;
    private Date fechaInicio;
    private Date fechaFin;

    public boolean estaVigente() { return hoy() < fechaFin; }
}

public class Prestamo {
    public Estudiante getEstudiante() { return estudiante; }

    public List<LineaPrestamo> getPendientes() {
        List<LineaPrestamo> LPend = new ArrayList<>();
        for (LineaPrestamo l in lineas)
            if (l.estaPendiente()) LPend.add(l);
        return LPend;
    }
}

public class LineaPrestamo {
    public boolean estaPendiente() { return fechaDevolucion == null; }

    public void registrarDevolucion(Date fecha, boolean sano) {
        fechaDevolucion = fecha;
        ejemplar.devolver(sano);
    }

    public int diasDeAtraso() { return max(0, fechaDevolucion - fechaLimite); }
}

public class Ejemplar {
    public void devolver(boolean sano) {
        estado = sano ? "disponible" : "en reparación";
    }
}
```

### Devolución: secuencia

![Secuencia del camino estándar de «Registrar devolución»](../../assets/diagramas/biblio-dev-secuencia.svg)

**`ref` Registrar devolución** (paso 6)

![Registro de la devolución y de la sanción](../../assets/diagramas/biblio-dev-ref.svg)

- `getPrestamo(codigo)` es una **búsqueda indexada**. `getEstudiante()` y `getPendientes()` son **consultas**: van directo al préstamo.
- `registrarDevolucion(…)` **modifica** datos: pasa por `BiblioUTN`.
- `getPendientes()` **filtra** las líneas sin fecha de devolución. Si querés mostrar el `loop`, es la tercera de las [cuatro recetas](guia.md#cuatro-recetas).
- El `opt` no es del camino estándar: es el **6.a**. Está porque ahí nace la sanción.
- `LSel`: las líneas elegidas, y si cada ejemplar volvió sano. `LPend`: las que faltan devolver.

## Ejercicio 4. Renovar préstamo

### Renovación: descripción

**Descripción de caso de uso: «Renovar préstamo»**

**Actor:** Bibliotecario. **Actor secundario:** Sistema de Alumnado.

**Precondición:** el bibliotecario está autenticado.

**Poscondición:** cada ejemplar renovado tiene su fecha límite nueva. La renovación queda registrada con la fecha anterior, la nueva y quién la hizo.

**Camino estándar**

1. El bibliotecario indica que quiere renovar un préstamo.
2. El sistema solicita el legajo del estudiante.
3. El bibliotecario ingresa el legajo.
4. El sistema le consulta a Alumnado si sigue siendo regular.
5. Alumnado responde que es regular.
6. El sistema muestra los préstamos sin devolver, con sus ejemplares y sus fechas límite.
7. El bibliotecario elige el préstamo y los ejemplares que se renuevan.
8. El sistema verifica que ninguno esté vencido ni renovado dos veces, y pide confirmación.
9. El bibliotecario confirma.
10. El sistema registra las renovaciones e informa las fechas nuevas.

**Caminos alternativos**

**5.a El estudiante ya no es regular**

1. El sistema informa que no puede renovar.
2. Finaliza el caso de uso.

**8.a Un ejemplar está vencido**

1. El sistema informa que no se puede renovar y que hay que devolverlo.
2. El bibliotecario lo quita.
3. Ir a 8.

**8.b Un ejemplar ya se renovó dos veces**

1. El sistema lo informa.
2. El bibliotecario lo quita.
3. Ir a 8.

### Renovación: tarjetas CRC

![Tarjetas CRC de Prestamo, LineaPrestamo y Renovacion](../../assets/diagramas/biblio-ren-crc.svg)

### Renovación: clases

![Clases que realizan «Renovar préstamo»](../../assets/diagramas/biblio-ren-clases.svg)

**Decisiones**

- **`Renovacion` es una clase**, no un contador en la línea. Piden guardar la fecha anterior, la nueva y quién la hizo, de **cada una**.
- **`LineaPrestamo` ◆— `0..2` `Renovacion`**: «como máximo dos veces» aparece en la cardinalidad.
- **Se renueva la línea, no el préstamo entero.** Cada ejemplar tiene su fecha y sus renovaciones.
- **Quién la hizo es una asociación** con `Bibliotecario`. El controlador se lo pide a `CTRLSesion`: al actor nunca se le pregunta quién es.
- **Supuesto**: la fecha nueva es la anterior más los días del tipo de préstamo. El enunciado no dice cuánto se extiende. En el examen, aclaralo en una línea.

### Renovación: pseudocódigo

```java
public class BiblioUTN {
    private List<Bibliotecario> bibliotecarios;

    public void renovar(Prestamo p, List<LineaPrestamo> LSel, Bibliotecario b) {
        for (LineaPrestamo l in LSel)
            p.renovarLinea(l, b);
    }
}

public class Estudiante {
    public List<Prestamo> getPrestamosPendientes();   // los que tienen algo sin devolver
}

public class Prestamo {
    public void renovarLinea(LineaPrestamo l, Bibliotecario b) {
        Date nueva = tipo.calcularFechaLimite(l.getFechaLimite());
        l.renovar(nueva, b);
    }
}

public class LineaPrestamo {
    private List<Renovacion> renovaciones;

    public boolean puedeRenovarse() {
        return !estaVencida() && renovaciones.size() < 2;
    }

    public void renovar(Date nueva, Bibliotecario b) {
        renovaciones.add(new Renovacion(fechaLimite, nueva, b));
        fechaLimite = nueva;
    }
}

public class Renovacion {
    private Date fechaAnterior;
    private Date fechaNueva;
    private Bibliotecario bibliotecario;
}

public class Bibliotecario {
    private string legajo;
    private string nombre;
}
```

### Renovación: secuencia

![Secuencia del camino estándar de «Renovar préstamo»](../../assets/diagramas/biblio-ren-secuencia.svg)

**`ref` Registrar renovación** (paso 10)

![Registro de cada renovación](../../assets/diagramas/biblio-ren-ref.svg)

- `esRegular(legajo)` va **primero**: si falla, no hace falta buscar nada más.
- `getPrestamosPendientes()` **filtra** los préstamos del estudiante, como `getPendientes()` en la devolución.
- `renovar(…)` **modifica** datos: pasa por `BiblioUTN`.
- `LineaPrestamo` crea la `Renovacion` porque la contiene (Creador), y **la agrega** a su lista.
- `LP`: préstamos con algo sin devolver. `LSel`: líneas elegidas. `b`: quien está usando el sistema.

## Ejercicio 5. Avisar cuando se libera un libro

**a) Es el patrón Observer** (comportamiento, de objetos).

> [!EXAMPLE] Justificación para escribir en el examen
> «*Observer* define una dependencia de **uno a muchos**: cuando el sujeto cambia de estado, avisa a todos sus observadores. El **sujeto** es `Libro` y su cambio de estado es tener un ejemplar disponible. Los **observadores** son el correo, la app y el panel. `Libro` conoce solo la interfaz `Observador`, no a cada aviso. Para sumar WhatsApp se **agrega una clase** que implemente la interfaz y se la suscribe: la devolución no se modifica. Cumple **abierto/cerrado** e **inversión de dependencias**, y baja el **acoplamiento**.»

**b) Diagrama de clases**

![Aviso de ejemplar disponible con Observer](../../assets/diagramas/biblio-observer.svg)

- `Ejemplar.devolver(sano)` es el mismo del ejercicio 3. Si queda disponible, le avisa a su libro con `ejemplarDisponible()`, y el libro llama a `notificar()`. **La devolución no sabe** que existen los avisos.
- La lista de observadores es la **asociación**: no se repite como atributo.
- Cada observador hace **lo suyo** en `actualizar(l)`: el correo le pide al libro los estudiantes en espera; el panel, `cantidadDisponibles()`.
- **Desventaja para mencionar**: el sujeto no sabe cuántos observadores hay ni cuánto tardan, así que una devolución podría disparar mucho trabajo en cadena.

Más sobre el patrón en [patrones de diseño](../teoria/6.1-patrones-de-diseno.md).

## Ejercicio 6. Estados de un ejemplar

![Máquina de estados de Ejemplar: disponible, prestado, en reparación y dado de baja](../../assets/diagramas/est-ejemplar.svg)

- **Los cuatro estados están en el enunciado**: «disponible, prestado, en reparación o dado de baja». Tu trabajo son las **transiciones**.
- **Devolver** lleva a dos lugares. No son dos eventos: es uno, con dos **guardas** que se excluyen, `[sano]` y `[dañado]`.
- **Renovar** no cambia de estado: es una transición **interna**. Sigue prestado, con otra fecha.
- **«Avisar a la lista de espera»** es el **efecto** de las transiciones que llegan a *Disponible*. Es el mismo punto donde se engancha el *Observer* del ejercicio 5.

> [!WARNING] «Vencido» no es un estado del ejemplar
> Tienta agregarlo, pero el vencimiento es de la **línea del préstamo**, que es la que tiene la fecha límite. Además se **calcula**: `hoy > fechaLimite`. Si lo dibujás, te van a preguntar qué evento lo saca de ahí.

Que alguien informe una pérdida y que la reparación pueda fallar son **supuestos**: el enunciado no lo dice. Aclaralos en una línea. Hay más ejercicios así en la [guía 6](../guias/6-estados.md).

*Fuentes: «Ejercicio extra» de práctica de parcial, BiblioUTN (2026); guía y diapositivas de «Realización de casos de uso»; navegabilidad y pseudocódigo del caso Leonas del Sur (2026); Gamma et al., Observer.*
