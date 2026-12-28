---
title: "Guía 2: clases y relaciones"
corto: "Guía 2: clases"
subtitle: "Del enunciado al diagrama, y del diagrama al código"
---

> [!IMPORTANT] Cómo usarla
> - Son los **siete ejercicios** de la cátedra. En cada uno primero **leé y subrayá**, después dibujá, y recién ahí abrí la resolución.
> - Las resoluciones son **propias**: la guía no publica respuestas. Cada una explica las **decisiones**, porque en el oral te preguntan «¿por qué así?».
> - Si tenés poco tiempo: el **2** (las nueve relaciones se preguntan en el oral), el **3** y el **5**.

Para resolver sin ver las respuestas, bajá el original: [guía 2, en PDF](../../material/2026/guia-2-orientacion-a-objetos.pdf).

## Antes de empezar

Cuatro preguntas ordenan cualquier diagrama de clases. La teoría está en [vista estática](../teoria/3.2a-uml-y-vista-estatica.md).

| Pregunta | Qué te da |
|:---|:---|
| ¿Es un **dato** o una **cosa**? | Si tiene datos propios o se repite, es una clase. Si es un solo valor, un atributo |
| ¿Se define una vez y **ocurre muchas**? | Son dos clases: libro y venta, curso e inscripción |
| ¿De **quién** es este dato? | Si es de un par (alumno y curso), va en una clase en el medio |
| ¿Quién necesita **conocer** a quién? | La navegabilidad. En la duda, un solo sentido |

## Ejercicio 1. Laboratorio de análisis clínicos «CliLab»

El Laboratorio de Análisis Clínicos «CliLab» ha comenzado el desarrollo de un sistema para la registración de los análisis realizados por sus pacientes y el profesional que los solicita.

Entre los datos personales deben registrarse nombre y apellido de la persona, DNI, dirección (la dirección estará formada por la calle, el número y el barrio), localidad, provincia. Es importante conocer el diagnóstico presuntivo por el cual se realiza el análisis actual, además se deberá resguardar el tipo de análisis, la fecha de realización y entrega del análisis. Considerar que los tipos de análisis pueden ser los siguientes: Hemograma completo, Uroanálisis completo, Colesterol, LDL, HDL, triglicérido, etc. Del médico solicitante se requiere registrar el nombre y apellido, la especialidad y número de matrícula.

Para el escenario propuesto identificar las clases, sus atributos, métodos, y relaciones, representándolos en UML.

### Resolución

![Diagrama de clases de CliLab](../../assets/diagramas/g2-clilab.svg)

| Decisión | Por qué |
|:---|:---|
| `Persona` es **abstracta** | Paciente y médico comparten nombre y apellido, pero nadie es «una persona» a secas en este sistema |
| El DNI está en `Paciente` y no en `Persona` | Del médico piden matrícula. Poner en el padre algo que un hijo no usa es forzar la herencia |
| `TipoAnalisis` y `Especialidad` son **clases** | El «etc.» avisa que la lista crece. Como clase, sumar uno es cargar un dato; como enumeración, es tocar el código |
| `Direccion` es una clase, igual que `Localidad` y `Provincia` | La dirección está formada por varias partes, y la localidad se repite en muchos pacientes: así se escribe una sola vez |
| El diagnóstico presuntivo está en `Analisis` | Es «por el cual se realiza el análisis **actual**». El paciente puede tener otro la próxima vez |
| `Analisis` conoce a paciente, médico y tipo, y no al revés | Con eso alcanza para registrarlo. Si hiciera falta el **historial** de un paciente, esa asociación pasaría a ser bidireccional |
| `CliLab` compone todo y tiene las altas y las búsquedas | Es la **clase principal**. Sus operaciones son las que usa la [guía 3](3-secuencias.md) |

> [!TIP] Cómo lo dibujó la cátedra
> Este mismo caso está en sus diapositivas de 2026: [Agregar análisis](agregar-analisis.md#el-diagrama-de-clases). Entre el análisis y su tipo agrega una `Linea_analisis`, para que un mismo pedido pueda incluir **varios** estudios, cada uno con su resultado. Es la mejor versión si te piden guardar resultados.

## Ejercicio 2. Nueve relaciones

Dadas las siguientes situaciones:

1. Una empresa contrata un empleado.
2. Un elemento del sistema de archivos puede ser un archivo o un directorio.
3. El edificio tiene departamentos.
4. Un directorio puede contener varios archivos.
5. El curso posee varios alumnos.
6. El árbol está compuesto de hojas.
7. El alumno aprobó varios exámenes.
8. La lista de reproducción contiene varias canciones.
9. Una venta y una compra son transacciones.

Clasifique las relaciones encontradas en asociación simple, agregación, composición o herencia.

### Resolución

Tres preguntas, en este orden. ¿Se puede decir «**es un**»? Herencia. ¿Es un todo con sus partes? Si no, asociación simple. Si el todo se destruye, ¿**la parte también**, y es de uno solo? Composición; si no, agregación.

| | Relación | Por qué |
|:---:|:---|:---|
| 1 | **Asociación simple** | Se conocen, y cada uno existe por su cuenta. La empresa no «está hecha» de empleados |
| 2 | **Herencia** | Un archivo **es un** elemento. Un directorio, también |
| 3 | **Composición** | Sin edificio no hay departamento, y un departamento no está en dos edificios |
| 4 | **Composición** | Al borrar el directorio se borran sus archivos, y un archivo está en uno solo |
| 5 | **Agregación** | El curso termina y el alumno sigue. Además puede estar en varios cursos |
| 6 | **Composición** | La hoja no vive sin su árbol |
| 7 | **Asociación simple** | Ninguno es parte del otro |
| 8 | **Agregación** | Si borro la lista, la canción sigue, y puede estar en otras listas |
| 9 | **Herencia** | Una venta **es una** transacción. Una compra, también |

> [!TIP] Dos respuestas que suman en el oral
> - La **2** y la **4** juntas son el patrón [Composite](../teoria/6.1-patrones-de-diseno.md#composite-estructural-de-objeto): un directorio es un elemento y contiene elementos.
> - Lo que decide no es la palabra «tiene», sino el **ciclo de vida** y si la parte **se comparte**. Por eso «el edificio tiene» y «el curso posee» dan distinto.

La 4 admite discusión: un archivo se puede mover a otro directorio. No cambia la respuesta, porque en cada momento está en uno solo. Contestala con el porqué y listo.

## Ejercicio 3. Librería «Sarmiento»

La librería «Sarmiento» es una empresa familiar dedicada a la venta de toda clase de libros, aunque se especializa en libros técnicos, actualmente posee un sistema donde se registra información acerca de sus clientes, consistente en DNI, nombre y apellido, dirección, teléfono, correo electrónico y edad, además se almacenan todas las ventas que realizan y los libros involucrados en cada una de ellas.

Para competir con las grandes cadenas de librerías desean implementar un programa de fidelización, en el que los clientes «Premium» puedan acumular o canjear puntos en las compras que ellos realicen, a estos se les asignará una tarjeta donde se registrarán dichos movimientos.

Diseñe el diagrama de clases completo (incluya los tipos de datos, cardinalidad y navegabilidad).

### Resolución

![Diagrama de clases de la librería Sarmiento](../../assets/diagramas/g2-sarmiento.svg)

| Decisión | Por qué |
|:---|:---|
| Se guarda `fechaNacimiento` y la edad se **calcula** | La edad cambia sola. Si la guardás, el año que viene está mal |
| `LineaVenta` entre `Venta` y `Libro` | Una venta tiene varios libros, cada uno con su cantidad |
| `precioUnitario` se copia en la línea | El precio del libro cambia; lo que se cobró ese día, no |
| `Movimiento` es abstracta, con `Acumulacion` y `Canje` | Una suma y la otra resta. `getSaldo()` recorre los movimientos y suma lo que cada uno contesta, sin preguntar de qué tipo es: eso es **polimorfismo** |
| `Movimiento` conoce a su `Venta` | Permite saber en qué compra se ganó o se gastó cada punto |
| `0..2` movimientos por venta | Ninguno si el cliente no es Premium. Hasta dos, si en la misma compra canjea y acumula |

> [!NOTE] ¿`ClientePremium` como subclase?
> Es lo que sugiere el enunciado, y está bien. Tiene un costo: cuando un cliente común pasa a Premium hay que **cambiarle la clase**, y la mayoría de los lenguajes no lo permite. La otra opción es una sola clase `Cliente` con `0..1` `Tarjeta`: **es Premium si tiene tarjeta**. Decir las dos y elegir una es una muy buena respuesta. Es lo mismo que la [clasificación dinámica](../teoria/3.2a-uml-y-vista-estatica.md#clasificacion-simple-multiple-y-dinamica).

`registrarVenta(c, l)` está con un solo libro porque así la pide la [guía 3](3-secuencias.md). Con varios, recibiría la lista de libros y sus cantidades.

## Ejercicio 4. Plataforma de cursos en línea «Educar»

La plataforma «Educar» permite a instituciones educativas ofrecer cursos virtuales a estudiantes. Cada curso tiene un nombre, descripción, duración y un docente responsable. Los docentes están registrados con DNI, nombre, apellido, correo electrónico y especialidad. Los estudiantes también se registran en la plataforma, indicando DNI, nombre, apellido, email y fecha de inscripción. Un estudiante puede inscribirse en uno o varios cursos. Cada inscripción registra la fecha y el estado (activo, finalizado, abandonado). Los cursos están compuestos por módulos, y cada módulo contiene lecciones. Las lecciones pueden incluir material en distintos formatos, como videos, documentos o enlaces.

Diseñe el diagrama de clases completo (incluya los tipos de datos, cardinalidad y navegabilidad).

### Resolución

![Diagrama de clases de la plataforma Educar](../../assets/diagramas/g2-educar.svg)

| Decisión | Por qué |
|:---|:---|
| `Inscripcion` es una clase, en el medio de `Estudiante` y `Curso` | La fecha y el estado no son del estudiante ni del curso: son **de ese estudiante en ese curso**. También vale dibujarla como clase asociación |
| Hay **dos** fechas con el mismo nombre | «Fecha de inscripción» aparece dos veces: cuando el estudiante se registra en la plataforma y cuando se anota en cada curso. La primera la llamé `fechaRegistro` |
| `EstadoInscripcion` es una **enumeración** | Son tres valores fijos y cerrados. Es el caso contrario a `TipoAnalisis` |
| `Curso`, `Modulo` y `Leccion` se componen en cadena | «Están compuestos por»: un módulo no existe sin su curso |
| `Material` es abstracta, con tres subclases | «Distintos formatos»: cada uno se abre distinto. Un formato nuevo es una clase nueva, y las demás no se tocan |
| El docente **no** se compone | Está registrado por su cuenta y puede tener varios cursos a cargo |
| `Inscripcion` se navega en los dos sentidos | Hacen falta «mis cursos», para el estudiante, e «inscriptos», para el docente |

## Ejercicio 5. Empresa de colectivos de larga distancia

El siguiente es un diagrama de clases simplificado correspondiente a una empresa de colectivos de larga distancia.

![Diagrama de clases de la empresa de colectivos](../../assets/diagramas/g2-colectivos.svg)

Derive el pseudocódigo (o el código en su lenguaje preferido) a partir del diagrama de clases (no implemente los métodos).

### Resolución

**La regla:** por cada línea que **sale** de una clase, un atributo. Hacia muchos, una lista. Hacia uno, una referencia. Si la línea tiene una flecha, solo la conoce la clase de donde sale; si no tiene flechas, se conocen las dos.

```java
public class Empresa {
    private List<Viaje> viajes;           // las cuatro con flecha: nadie conoce a la empresa
    private List<Pasajero> pasajeros;
    private List<Parada> paradas;
    private List<Vendedor> vendedores;

    public void addViaje(Viaje v);
    public void addPasajero(Pasajero p);
    public void addParada(Parada p);
    public void addVendedor(Vendedor v);
}

public class Viaje {
    private DateTime fechaHoraSalida;
    private DateTime fechaHoraLlegada;
    private Money precioBase;
    private Parada origen;                // dos asociaciones con la misma clase:
    private Parada destino;               // el nombre de cada una es el del atributo
    private List<Asiento> asientos;       // composición
    private List<Reserva> reservas;

    public Viaje(int cantidadAsientos) {  // en una composición, el todo crea sus partes
        asientos = new ArrayList<>();
        for (int i = 1; i <= cantidadAsientos; i++)
            asientos.add(new Asiento(i, this));
    }
    public int getDuracionHs();
    public Parada getOrigen();
    public Parada getDestino();
    public List<Asiento> getAsientosDisp();
}

public class Parada {
    private String nombre;
    private String direccion;
    private String localidad;
    private String provincia;
    private List<Viaje> viajesQueSalen;   // el otro extremo de «origen»
    private List<Viaje> viajesQueLlegan;  // el otro extremo de «destino»
    private List<VendedorTerminal> vendedores;

    public String getNombreYDirComp();
}

public class Asiento {
    private int nro;
    private Viaje viaje;
    private Reserva reserva;

    public Asiento(int nro, Viaje v);
    public String getEstado();
}

public class Pasajero {
    private int dni;
    private String nombreYApellido;
    private List<Reserva> reservas;

    public int getDNI();
    public String getNombreYApellido();
    public List<Reserva> getTodasReservas();
    public Reserva reservar(Viaje v, Asiento a);
}

public class Reserva {
    private DateTime fechaHoraReserva;
    private DateTime fechaHoraConfirm;
    private DateTime fechaHoraCancel;
    private int nroPasaje;
    private Money montoAbon;
    private Viaje viaje;                  // hacia uno: una referencia por asociación
    private Pasajero pasajero;
    private Asiento asiento;
    private Vendedor vendedor;

    public String getEstado();
}

public class Vendedor {
    private List<Reserva> reservas;       // la heredan las dos subclases

    public List<Reserva> getReservasRealizadas();
}

public class VendedorTerminal extends Vendedor {
    private int nroVentanilla;
    private String nombreYApellido;
    private Parada parada;
}

public class AgenciaViaje extends Vendedor {
    private String cuit;
    private String nombre;
}
```

> [!WARNING] El detalle que se puede discutir
> El diagrama dice `Asiento` 1 — 1 `Reserva`: **todo** asiento tendría una reserva. Pero entonces `getAsientosDisp()` no devolvería nunca nada. Del lado de la reserva iría `0..1`. En el código no se nota, porque las dos cosas son una referencia; la diferencia es que puede ser `null`.

`getOrigen()` y `getDestino()` son la prueba de que `Viaje` conoce a sus paradas. Leer las operaciones ayuda a confirmar la navegabilidad.

## Ejercicio 6. Las Leonas del Sur

Partiendo del escenario integrador «Leonas del Sur»: 1) realice el diagrama de clases completo; 2) derive el pseudocódigo a partir del diagrama de clases.

### Resolución

Están los dos en [Las Leonas del Sur](../practico/leonas-del-sur.md#diagrama-de-clases). Parten de la **resolución oficial**, con una tabla de lo que cambia y por qué.

## Ejercicio 7. Administración de edificios CIEL

La administración de las torres de edificios «CIEL» considera necesario llevar un registro de los pagos de las expensas realizados por los habitantes de este. El edificio se divide en tres torres: A, B y C. Cada torre tiene diferentes cantidades de departamentos por piso; uno se diferencia de otro por su torre, piso y número de departamento. Los departamentos se diferencian entre sí por tener o no balcón y baulera. El edificio también cuenta con cocheras, las cuales se identifican con un número y pueden tener diferentes ubicaciones en el predio del edificio: delantera, medio o trasera; y se caracterizan por estar cubiertas o no.

Tanto los departamentos como las cocheras cuentan con un número de Unidad Funcional el cual tiene una dimensión y un coeficiente que se obtiene a partir de la dimensión de la unidad funcional y su ubicación. Este coeficiente sirve luego para obtener el fondo de reserva, monto que forma parte de la expensa. Para el cálculo de la expensa se tienen en cuenta las características particulares de cada unidad funcional; los datos necesarios son: expensa pura, agua, fondo de reserva y gas. Esto se debe calcular mensualmente. Es importante registrar la fecha de vencimiento, la de pago y los intereses a calcular por pago fuera de término; el cual está establecido según los siguientes parámetros del día 11 al 20 del mes es de 0,5 %; del 21 al 31 es de 1 % adicional y fuera de la mesa 1,5 %.

Se considera necesario contar con datos de los dueños de las unidades funcionales como ser: nombre y apellido, teléfono fijo y celular; como así también la fecha de adquisición del inmueble. Si la unidad funcional se alquila, hay que registrar datos del inquilino: nombre y apellido, teléfono fijo y celular, fecha de inicio del contrato y si tiene autorización del dueño para asistir a las reuniones de consorcio. Cabe aclarar que la expensa va a nombre del dueño y puede ser pagado tanto por el dueño como por el inquilino, esto es un acuerdo interno entre ellos.

Diseñe el diagrama de clases completo, analice en qué tipos de relaciones puede aplicar en cada caso, use su criterio para completar atributos y métodos más importantes. Derive el pseudocódigo (o el código en su lenguaje preferido) a partir del diagrama de clases (no implemente los métodos).

### Resolución

![Diagrama de clases de las expensas de CIEL](../../assets/diagramas/g2-ciel.svg)

| Decisión | Por qué |
|:---|:---|
| `UnidadFuncional` es **abstracta** | Departamento y cochera tienen número, dimensión, dueño y expensas. Cada uno calcula su **coeficiente** a su manera |
| Torre y departamento: **asociación**, no composición | El edificio ya compone a **todas** las unidades, y una parte es de un solo todo. La torre dice **dónde está** |
| `Titularidad` y `Alquiler` en el medio | La fecha de adquisición es **del dueño con esa unidad**, no del dueño: puede tener dos departamentos comprados en años distintos. Lo mismo el contrato |
| El alquiler es `0..1` | «Si la unidad funcional se alquila» |
| La expensa guarda el **fondo de reserva** ya calculado | Es de ese mes. Si después cambia el coeficiente, las expensas viejas no tienen que cambiar |
| Las tasas de recargo son un atributo **de clase** (subrayado) | Son las mismas para todas las expensas y pueden cambiar: son datos, no números escritos en el código |
| No se guarda **quién pagó** | La expensa va a nombre del dueño, y el resto «es un acuerdo interno entre ellos». El enunciado te está diciendo que no lo modeles |

> [!NOTE] Los intereses del enunciado
> Los leí como una escala: 0,5 % del 11 al 20, 1 % del 21 al 31 y 1,5 % fuera del **mes** («mesa» es un error de tipeo). «1 % adicional» también se puede leer como sumado al anterior. Es una regla del negocio: se pregunta y se anota. El diagrama no cambia, porque las tasas son datos.

```java
public class CIEL {
    private String nombre;
    private List<Torre> torres;
    private List<UnidadFuncional> unidades;
    private List<Persona> personas;

    public void agregarUnidad(UnidadFuncional u);
    public void liquidar(Date periodo);                 // le pide a cada unidad su expensa del mes
    public void registrarPago(Expensa e, Date fecha);
}

public class Torre {
    private char letra;                                 // no conoce a sus departamentos
}

public abstract class UnidadFuncional {
    protected int numero;
    protected decimal dimension;
    private Titularidad titularidad;
    private Alquiler alquiler;                          // null si no se alquila
    private List<Expensa> expensas;

    public abstract decimal getCoeficiente();           // cada subclase lo calcula
    public Expensa liquidar(Date periodo);
    public Propietario getPropietario();
}

public class Departamento extends UnidadFuncional {
    private Torre torre;
    private int piso;
    private int numeroDepto;
    private bool tieneBalcon;
    private bool tieneBaulera;

    public decimal getCoeficiente();
}

public class Cochera extends UnidadFuncional {
    private int numeroCochera;
    private Ubicacion ubicacion;
    private bool cubierta;

    public decimal getCoeficiente();
}

public enum Ubicacion { DELANTERA, MEDIO, TRASERA }

public class Titularidad {
    private Date fechaAdquisicion;
    private Propietario propietario;
}

public class Alquiler {
    private Date fechaInicio;
    private bool asisteAReuniones;
    private Inquilino inquilino;
}

public class Expensa {
    private static List<decimal> tasasRecargo;          // una sola para todas
    private Date periodo;
    private Money expensaPura;
    private Money agua;
    private Money gas;
    private Money fondoReserva;
    private Date fechaVencimiento;
    private Date fechaPago;                             // null mientras no se pagó

    public Money getIntereses(Date fecha);
    public Money getTotal(Date fecha);
    public void pagar(Date fecha);
}

public abstract class Persona {
    protected String nombre;
    protected String apellido;
    protected String telefonoFijo;
    protected String celular;
}

public class Propietario extends Persona { }
public class Inquilino extends Persona { }
```

Para practicar más: con este enunciado, escribí cómo haría `liquidar(periodo)` y contá cuántos objetos participan.

## Extra. ÓpticaSun

ÓpticaSun es una plataforma web dedicada a la venta de anteojos de sol de distintas marcas y estilos. Los clientes podrán registrarse ingresando nombre, apellido, email, teléfono, dirección y contraseña, y luego iniciar sesión para explorar el catálogo de productos, filtrar búsquedas por marca, tipo de lente, precio u otras características, ver detalles de los productos y agregarlos al carrito de compras.

Al realizar una compra, el usuario deberá confirmar los productos seleccionados, elegir una dirección de envío y un método de pago, pudiendo abonar mediante tarjeta, transferencia o billeteras electrónicas. Una vez finalizada la operación, el sistema enviará una confirmación por correo electrónico y permitirá realizar el seguimiento del pedido hasta su entrega. Además, los usuarios podrán acceder a su historial de compras, descargar facturas y solicitar devoluciones o reembolsos en caso de inconvenientes con los productos.

Por otro lado, el administrador será responsable de gestionar el catálogo de anteojos, incluyendo stock, precios, promociones e imágenes, mientras que el gerente general podrá consultar reportes de ventas, productos más vendidos, stock disponible y pedidos realizados en un período determinado.

*El escenario no trae consigna. Es de la clase de vista estática, así que lo que corresponde practicar es el **diagrama de clases**.*

### Resolución

![Diagrama de clases de ÓpticaSun](../../assets/diagramas/ext-optica.svg)

| Decisión | Por qué |
|:---|:---|
| `Carrito` y `Pedido` son clases distintas | El carrito se edita y se vacía. El pedido queda **fijo**, con número y fecha |
| `precioUnitario` está en `LineaPedido`, **no** en `ItemCarrito` | Mañana cambia el precio y el pedido de ayer no puede cambiar. El carrito muestra el vigente |
| `Direccion` es una clase, con `1..*` | «**Elegir** una dirección de envío»: el cliente puede tener varias |
| `Pago` es **abstracta** | Tres formas de pagar y una misma operación, `autorizar()`. Para sumar otra no se toca `Pedido` |
| Marca y tipo de lente son **atributos** | Solo se usan para filtrar. Serían clases si tuvieran datos propios |
| `Administrador` y `Gerente` **no están** | Son **actores**. El sistema no guarda nada de ellos |
| Los reportes son **operaciones** de `OpticaSun` | Se calculan con los pedidos que ya están |

> [!TIP] Para seguir
> Con este mismo diagrama podés practicar la secuencia de *Realizar compra*: es igual a [Carrito de libros](1-entradas-y-salidas.md#ejercicio-4-carrito-de-libros) por fuera y a [Venta con acumulación de puntos](3-secuencias.md#ejercicio-4-venta-con-acumulacion-de-puntos) por dentro.

*Fuentes: guía de trabajos prácticos 2, «Introducción al modelado orientado a objetos» (cátedra, 2026). Las resoluciones y los diagramas son propios, salvo el de colectivos, que es el de la guía vuelto a dibujar. La regla de navegabilidad es la de las clases de 2026.*
