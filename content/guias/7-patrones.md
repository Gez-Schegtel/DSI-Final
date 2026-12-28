---
title: "Guía 7: patrones de diseño"
corto: "Guía 7: patrones"
subtitle: "Los cinco ejercicios de la guía y los cuatro extra de 2026"
---

> [!IMPORTANT] Cómo usarla
> - Lo que toman, según la cátedra: **cuáles son y cuándo usarlos**, y la **estructura** de cada uno. El código, a veces.
> - Leé el enunciado, **decí el patrón en voz alta y por qué**, y dibujá las clases. Recién después abrí la resolución.
> - Si tenés una hora, hacé 1, 3, 4 y 5. Si te alcanza, seguí con los extra: son los más parecidos a un ejercicio de examen.
> - Las resoluciones son **propias**. Cada patrón está explicado en [Patrones de diseño](../teoria/6.1-patrones-de-diseno.md).

Para resolver sin ver las respuestas, bajá el original: [guía 7](../../material/2026/guia-7-patrones.pdf) y [ejercicios extra](../../material/2026/guia-7-patrones-extra.pdf), en PDF.

## Antes de empezar: cómo se contesta un ejercicio de patrones

1. **El patrón**, por su nombre.
2. **La frase del enunciado que lo delata.** Es la mitad de la justificación.
3. **Qué pasaría sin él.** Es la otra mitad.
4. **El diagrama de clases, con el rol de cada una**: `«Sujeto»`, `«Proxy»`, `«Fachada»`. La guía extra de 2026 lo pide así.
5. **Qué cuesta.** Ningún patrón es gratis: más clases, una indirección más, estado global.

> [!NOTE] Lo que dijeron en una clase de 2020
> «Uno que se pide mucho es Singleton.» También dijeron que Factory Method y Abstract Factory no se pedirían. No te confíes: en la guía extra de 2026 hay un ejercicio de Abstract Factory.

## Ejercicio 1. Winforms

La aplicación de ventas de un comercio cuenta con una calculadora entre sus utilidades, que permite al personal del local hacer ciertas cuentas simples que forman parte de sus tareas diarias. Sin embargo cada vez que la invocan a través del menú, se abre una nueva ventana en lugar de usar una ya existente, lo que resulta en decenas de ventanas abiertas durante el día.

a. ¿Qué patrón podría utilizar para evitar esta situación?

b. Codifique la clase calculadora haciendo hincapié en los cambios que haría a dicha clase.

### Resolución

**a. Singleton.** Lo delata «se abre una nueva ventana en lugar de usar una ya existente»: hace falta **una sola** instancia y un punto conocido para pedirla.

![Clases de la calculadora como Singleton](../../assets/diagramas/pat-calculadora.svg)

**b.** Son tres cambios:

```cs
public class Calculadora : Form
{
    private static Calculadora instancia;     // 1. la clase guarda su única instancia

    private Calculadora()                     // 2. constructor privado: nadie más hace new
    {
        InitializeComponent();
    }

    public static Calculadora GetInstancia()  // 3. la única puerta de entrada
    {
        if (instancia == null || instancia.IsDisposed)
            instancia = new Calculadora();
        return instancia;
    }
}
```

Y en el menú:

```cs
// Antes
new Calculadora().Show();

// Después
Calculadora c = Calculadora.GetInstancia();
c.Show();
c.BringToFront();
```

> [!TIP] El detalle de WinForms
> Cuando alguien cierra una ventana, el objeto queda **desechado**, pero la variable todavía lo apunta. Sin el `IsDisposed`, la segunda vez que abran la calculadora el programa falla.

**Qué cuesta**: es un dato global con otro nombre, y complica las pruebas. Se usa cuando de verdad tiene que haber una sola, no para ahorrarse un parámetro.

## Ejercicio 2. Feeds

Un concentrador de contenidos web necesita recolectar información de varios orígenes para presentarlos en su portal, en principio están interesados en poder recibir feeds en formato XML y JSON.

a. Elabore el diagrama de clases básico para representar esta situación.

b. Cómo modificaría la estructura anterior si necesitaran agregar además html, atom, rss, rdf y txt.

### Resolución

**a. Factory Method.** Lo delata «en principio»: hoy son dos formatos y se sabe que van a ser más. El portal pide noticias y no sabe qué lector hace falta: lo decide **la subclase**.

![Clases de los feeds con Factory Method](../../assets/diagramas/pat-feeds.svg)

```java
public abstract class Origen {
    private String url;

    public List<Noticia> obtenerNoticias() {   // lo que siempre es igual
        Lector lector = crearLector();
        return lector.leer(descargar(url));
    }

    protected abstract Lector crearLector();   // lo único que cambia
}

public class OrigenJSON extends Origen {
    protected Lector crearLector() { return new LectorJSON(); }
}
```

**b.** Por cada formato se agregan **dos clases**, su `Lector` y su `Origen`: `LectorHTML` y `OrigenHTML`, `LectorTXT` y `OrigenTXT`, y así. **No se modifica ninguna** de las que había. Es el principio [abierto/cerrado](../teoria/3.3-solid-y-grasp.md#o-abierto-cerrado-ocp).

Atom, RSS y RDF se escriben en **XML**. Sus lectores pueden heredar de `LectorXML` y cambiar solo qué etiquetas buscan.

> [!TIP] La versión más corta, según la cátedra
> En la corrección de 2021 aceptaron Factory Method, pero observaron que acá **no hace falta un creador por formato**: alcanza con **uno solo** que pueda crear cualquiera de los productos. Es la variante **parametrizada** del patrón: `crearLector(formato)` devuelve un `LectorXML`, un `LectorJSON` o el que corresponda.
>
> Qué cambia: son menos clases, y cada formato nuevo obliga a **modificar** esa operación. Dibujá la que quieras, pero sabé decir esta diferencia.

> [!NOTE] ¿Y Strategy?
> También se puede: un solo `Origen` que **recibe** el lector que tiene que usar. Cambia quién elige. En Factory Method, la subclase; en Strategy, el cliente. En clase aceptaron Factory Method: «coincide con lo que se pide».

## Ejercicio 3. Biblioteca privada

Suponga un sistema de biblioteca de una universidad privada en la cual el alumno tiene la posibilidad de solicitar libros para préstamo. Las condiciones que se exigen son que sea un alumno regular, tenga la cuota al día y no adeude ningún libro. Para averiguar las dos primeras condiciones debe comunicarse con el subsistema de alumnado y el subsistema administrativo respectivamente.

a. Cómo podría facilitar el acceso a los diferentes subsistemas y a la clase de préstamos propia del subsistema de biblioteca.

b. Realice un diagrama de clases y sus dependencias con los distintos subsistemas.

### Resolución

**a. Facade.** Lo delata «facilitar el acceso a los diferentes subsistemas». La pantalla le pide **una** cosa a `Biblioteca`, y ella sabe a quién preguntarle cada condición.

**b.**

![Clases de la biblioteca con Facade y sus tres subsistemas](../../assets/diagramas/pat-biblioteca.svg)

```java
public class Biblioteca {
    private ServicioAlumnado alumnado;
    private ServicioCuotas cuotas;
    private GestorPrestamos prestamos;

    public Prestamo solicitarPrestamo(int legajo, String isbn) {
        if (!alumnado.esRegular(legajo))    throw new PrestamoRechazado("No es alumno regular");
        if (!cuotas.tieneCuotaAlDia(legajo)) throw new PrestamoRechazado("Tiene cuotas impagas");
        if (prestamos.adeudaLibros(legajo)) throw new PrestamoRechazado("Adeuda libros");
        return prestamos.registrar(legajo, isbn);
    }
}
```

> [!WARNING] Lo que corrigió Gaona en este ejercicio
> - **Hay una sola fachada**, `Biblioteca`. Alumnado y administración son **subsistemas**: no les pongas «Fachada» a las clases que los representan.
> - **Los actores no van** en un diagrama de clases. El alumno que pide el libro no se dibuja con el monigote.
> - Sacá lo que **no se usa**: cada clase y cada operación tiene que hacer falta para esto.
> - De la fachada a los subsistemas van **dependencias**: línea punteada y flecha abierta.
> - Son **dos subsistemas distintos**, alumnado y administración, cada uno con lo suyo. No los juntes en una sola clase.

Fijate que los subsistemas **no conocen** a la fachada: las flechas van en un solo sentido. Y nada impide que otra parte del sistema use alumnado directamente.

## Ejercicio 4. Facebook

Considere una aplicación de Facebook en la cual debe implementar una función de invitación personalizada, mostrando en una lista todos los amigos de determinado usuario, recuerde que estás imágenes deben cargarse de manera remota y existen usuarios que pueden poseer hasta 5000 amigos.

a. ¿Qué patrón podría utilizar para evitar la carga inicial de imágenes en forma innecesaria?

b. Realice el diagrama de clases y el diagrama de secuencia respectivo.

### Resolución

**a. Proxy**, del tipo **virtual**. Lo delata «evitar la carga inicial de imágenes en forma innecesaria»: el objeto caro se crea recién cuando hace falta. La lista maneja 5000 objetos livianos, y solo descarga las fotos que se ven.

También es un proxy **remoto**, porque las fotos están en otra máquina. En clase aceptaron las dos razones; la que contesta lo que se pregunta, evitar la carga innecesaria, es la del **virtual**.

**b.**

![Clases de la lista de amigos con un proxy virtual para las fotos](../../assets/diagramas/pat-facebook.svg)

![Secuencia: la foto se descarga la primera vez que se dibuja](../../assets/diagramas/pat-facebook-sec.svg)

```java
public class FotoProxy implements Foto {
    private String url;
    private FotoReal real;                // empieza en null

    public void dibujar() {
        if (real == null) {               // opt [real == null]
            real = new FotoReal(url);     // la descarga pasa acá, una sola vez
        }
        real.dibujar();
    }
}
```

- `UIInvitarAmigos` conoce **`Foto`**, la interfaz. No sabe si habla con el proxy o con la foto real: esa es la gracia.
- La multiplicidad hacia `FotoReal` es `0..1`: puede no existir todavía.
- La segunda vez que se dibuja la misma foto, el `opt` no se cumple y no se descarga de nuevo.

## Ejercicio 5. Juego

Imagínese una maquina de estados simple perteneciente al personaje de un juego, que puede moverse, atacar y detenerse, pasando por diferentes estados tal como lo muestra el siguiente diagrama de estados.

![Máquina de estados del personaje: Detenido, Moviéndose y Atacando](../../assets/diagramas/estados-personaje.svg)

a. Realice el diagrama de clases usando el patrón adecuado.

b. Implemente el diagrama de clases utilizando algún lenguaje.

### Resolución

**a. State.** Lo delata que el enunciado ya trae la **máquina de estados**. Cada estado pasa a ser una clase y cada evento, una operación.

![Clases del personaje con el patrón State](../../assets/diagramas/state-personaje.svg)

**b.**

```java
interface EstadoPersonaje {
    void mover(Personaje p);
    void atacar(Personaje p);
    void detener(Personaje p);
}

class Detenido implements EstadoPersonaje {
    public void mover(Personaje p)   { p.setEstado(new Moviendose()); }
    public void atacar(Personaje p)  { p.setEstado(new Atacando()); }
    public void detener(Personaje p) { }   // ya está detenido
}

class Moviendose implements EstadoPersonaje {
    public void mover(Personaje p)   { }   // sigue moviéndose
    public void atacar(Personaje p)  { }   // no hay flecha: antes tiene que detenerse
    public void detener(Personaje p) { p.setEstado(new Detenido()); }
}

class Atacando implements EstadoPersonaje {
    public void mover(Personaje p)   { }   // no hay flecha
    public void atacar(Personaje p)  { }   // sigue atacando
    public void detener(Personaje p) { p.setEstado(new Detenido()); }
}

class Personaje {
    private EstadoPersonaje estado = new Detenido();   // «comienza»

    void setEstado(EstadoPersonaje e) { estado = e; }

    public void mover()   { estado.mover(this); }
    public void atacar()  { estado.atacar(this); }
    public void detener() { estado.detener(this); }
}
```

**Cómo se controla**: tres estados por tres eventos son **nueve** métodos. Cada flecha del diagrama es un `setEstado`, y cada flecha que **no** está es un método vacío. Contá: hay cuatro flechas que cambian de estado y cuatro `setEstado`.

> [!WARNING] Lo que corrigieron en la clase de 2021
> - Las tres operaciones se declaran **en el estado padre**. Ponerlas solo en los hijos está mal: `Personaje` conoce nada más que a `EstadoPersonaje`, y llama a través de él.
> - **Cada estado hijo las redefine todas**, también las que no corresponden. Esas dan un error o no hacen nada.
> - `Personaje` **guarda** el estado en el que está: es la asociación hacia `EstadoPersonaje`.

> [!TIP] ¿Desde cuándo conviene State?
> Se dijo en la clase de 2020: con pocas alternativas alcanza con un `if`. A partir de **tres** condiciones anidadas sobre el estado, conviene el patrón.

## Extra 1. Exportación de informes

Para cada caso: a) identifique el patrón de diseño que resuelve el problema y justifique su elección. b) Elabore el diagrama de clases de la solución e indique qué rol del patrón cumple cada clase. *(La consigna es la misma para los cuatro extra.)*

Una empresa de software desarrolla un sistema de gestión de informes para sus filiales. Cada informe puede exportarse en PDF, HTML o Excel, y siempre está formado por un encabezado, una o más tablas y gráficos.

Cada formato necesita su propia versión de esos tres elementos, y no pueden mezclarse. En una versión anterior, un error hizo que se generara un informe con encabezado PDF y tablas HTML, y el archivo resultó inutilizable.

El módulo que arma los informes no debería saber en qué formato está trabajando. Además, en el próximo año se planea agregar la exportación a Word sin modificar ese módulo.

### Resolución

**Abstract Factory.** Lo delata «cada formato necesita su propia versión de esos **tres** elementos, y **no pueden mezclarse**»: son **familias** de productos.

![Clases de la exportación de informes con Abstract Factory](../../assets/diagramas/pat-informes.svg)

- `GeneradorInforme` recibe **una** fábrica y le pide las tres cosas. Si le dieron `FabricaPDF`, todo sale PDF: mezclar es **imposible**, no un error que haya que cuidar.
- **Agregar Word**: `FabricaWord`, `EncabezadoWord`, `TablaWord` y `GraficoWord`. `GeneradorInforme` no se toca.
- **Lo que sale caro**: agregar un **cuarto elemento**, por ejemplo un pie de página. Hay que sumar una operación a la fábrica abstracta y a **todas** las concretas. Es la pregunta típica sobre este patrón.

**¿Por qué no Factory Method?** Porque ese crea **un** producto. Acá hay que garantizar que tres salgan de la misma familia.

## Extra 2. Empresa constructora

Una empresa constructora necesita una aplicación para calcular el costo de sus proyectos. Un proyecto puede contener los siguientes elementos:

- Materiales, cuyo costo es el precio unitario por la cantidad.
- Herramientas alquiladas, cuyo costo es el valor diario por la cantidad de días.
- Mano de obra, cuyo costo es el valor hora por la cantidad de horas.
- Subproyectos, que a su vez pueden contener cualquiera de estos elementos u otros subproyectos, sin límite de niveles.

El gerente quiere consultar el costo total y la duración estimada de cualquier nivel: del proyecto completo, de un subproyecto o de un elemento individual. También debe poder agregar y quitar elementos de los subproyectos a medida que la obra avanza.

### Resolución

**Composite.** Lo delatan «pueden contener cualquiera de estos elementos u otros subproyectos, **sin límite de niveles**» y «consultar el costo […] de **cualquier** nivel».

![Clases de la constructora con Composite](../../assets/diagramas/pat-constructora.svg)

```java
public class Proyecto extends ElementoObra {
    private List<ElementoObra> elementos = new ArrayList<>();

    public void agregar(ElementoObra e) { elementos.add(e); }
    public void quitar(ElementoObra e)  { elementos.remove(e); }

    public Money getCosto() {
        Money total = new Money(0);
        for (ElementoObra e : elementos) {
            total = total.sumar(e.getCosto());   // si e es otro Proyecto, hace lo mismo
        }
        return total;
    }
}
```

- **Proyecto y subproyecto son la misma clase.** Un subproyecto es un `Proyecto` adentro de otro.
- `agregar` y `quitar` están solo en `Proyecto`. Es la opción **segura**: a un material no se le puede agregar nada, y ni siquiera compila. La opción **transparente** los pone en `ElementoObra`.
- **La duración es un supuesto.** El enunciado no dice cómo se calcula. Si las partes van una después de la otra, es la suma; si van en paralelo, la mayor. Un material dura cero.

## Extra 3. Repositorio de código fuente

Una empresa de desarrollo usa un sistema de gestión de proyectos que incluye un repositorio de código fuente. El repositorio permite leer, modificar y eliminar archivos. La clase `RepositorioCodigo` fue provista por un tercero, es utilizada por otros sistemas de la empresa y no puede modificarse.

Los usuarios tienen distintos roles:

- Los desarrolladores pueden leer y modificar.
- Los auditores solo pueden leer.
- Los líderes de proyecto pueden realizar las tres operaciones.

Las operaciones no permitidas deben rechazarse antes de que lleguen al repositorio, y cada intento rechazado debe quedar registrado. El resto del sistema debe seguir trabajando con el repositorio de la misma manera que antes, sin enterarse de que existe este control.

### Resolución

**Proxy**, del tipo **de protección**. Lo delatan «rechazarse **antes** de que lleguen al repositorio» y «trabajando […] de la misma manera que antes, **sin enterarse**»: misma interfaz, y alguien en el medio que controla.

![Clases del repositorio con un proxy de protección](../../assets/diagramas/pat-repositorio.svg)

```java
public void eliminar(String ruta) {
    if (!autorizar("eliminar")) {
        registro.registrar(usuario, "eliminar", ruta);
        throw new OperacionNoPermitida("eliminar");
    }
    real.eliminar(ruta);
}
```

**¿Por qué no otro?**

| Patrón | Por qué no |
|:---|:---|
| **Adapter** | Cambia la interfaz. Acá tiene que quedar **igual** |
| **Decorator** | También mantiene la interfaz, pero **agrega** funciones. Acá se **controla el acceso** |
| **Facade** | Simplifica varias clases. Acá hay una sola |

> [!WARNING] El detalle que suma
> El dibujo supone que `RepositorioCodigo` ya implementa una interfaz `Repositorio`. Pero es de un tercero y **no se puede modificar**: si no la tiene, no se la podés agregar. En ese caso `RepositorioProtegido` **hereda** de `RepositorioCodigo` y redefine las tres operaciones. Decilo al entregar.

## Extra 4. Museo digital

Un museo digital organiza sus obras en colecciones, y cada colección se almacena con una estructura distinta:

- Las pinturas se guardan en una lista ordenada por fecha de ingreso.
- Las esculturas, en un árbol organizado por sala y sector.
- Las fotografías, en un mapa agrupado por año.

Hoy, el módulo que genera el catálogo impreso, el del recorrido virtual y el de estadísticas tienen cada uno sus propios ciclos para recorrer cada colección. Cuando se cambió la forma de almacenar las fotografías, hubo que reescribir los tres módulos.

El museo planea incorporar una colección de instalaciones audiovisuales. Quiere que los módulos que recorren las obras no tengan que cambiar cuando se agregue una colección nueva o se modifique la forma de almacenar una existente.

### Resolución

**Iterator.** Lo delatan «cada colección se almacena con una **estructura distinta**» y «que los módulos que **recorren** las obras no tengan que cambiar».

![Clases del museo con Iterator](../../assets/diagramas/pat-museo.svg)

```java
// Este ciclo sirve para las tres colecciones, y para la que venga
IteradorObras it = coleccion.crearIterador();
for (it.primero(); !it.haTerminado(); it.siguiente()) {
    imprimir(it.obraActual());
}
```

- Cada colección **crea** el iterador que sabe recorrerla. Esa operación, `crearIterador()`, es un **Factory Method**.
- **Si cambia cómo se guardan las fotografías**, cambian `Fotografias` e `IteradorFotografias`. Los tres módulos, no.
- **Las instalaciones audiovisuales** son dos clases nuevas.
- La posición la guarda el **iterador**, no la colección. Por eso el catálogo y el recorrido virtual pueden recorrer la misma a la vez.

## Para practicar el reconocimiento

Tapá la segunda columna.

| Frase del enunciado | Patrón |
|:---|:---|
| «Se abre una nueva ventana en lugar de usar una ya existente» | Singleton |
| «En principio, XML y JSON» | Factory Method |
| «Facilitar el acceso a los diferentes subsistemas» | Facade |
| «Evitar la carga inicial de imágenes» | Proxy virtual |
| Un diagrama de estados | State |
| «Su propia versión de esos tres elementos, y no pueden mezclarse» | Abstract Factory |
| «Sin límite de niveles» | Composite |
| «Rechazarse antes de que lleguen», «sin enterarse» | Proxy de protección |
| «Se almacena con una estructura distinta», «los módulos que recorren» | Iterator |

Hay más frases, y los patrones que faltan, en [Cómo reconocer el patrón en un enunciado](../teoria/6.1-patrones-de-diseno.md#como-reconocer-el-patron-en-un-enunciado).

*Fuentes: guía de trabajos prácticos 7, «Patrones de diseño», y «Ejercicios extra. Patrones» (cátedra, 2026); anotaciones de las clases del 7 de octubre de 2020 y clase grabada del 13 de octubre de 2021, de donde salen las correcciones y los comentarios sobre el examen; Gamma et al. Las resoluciones y los supuestos son propios.*
