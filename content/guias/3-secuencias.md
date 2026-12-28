---
title: "Guía 3: diagramas de secuencia"
corto: "Guía 3: secuencias"
subtitle: "Buscar, registrar, y pasar del dibujo al código y al revés"
---

> [!IMPORTANT] Por qué es la guía que más rinde
> - La secuencia vale **28 puntos** en el final modelo, más que cualquier otro punto, y es donde más se descuenta.
> - Con **buscar uno**, **buscar varios** y **registrar** resolvés casi cualquier caso de uso. Hacelos hasta que te salgan sin mirar.
> - Las resoluciones son **propias**, con los [acuerdos de la cátedra](../practico/guia.md#los-acuerdos-de-la-catedra). El ejemplo de abajo sale de una clase grabada.

Para resolver sin ver las respuestas, bajá el original: [guía 3, en PDF](../../material/2026/guia-3-interacciones.pdf).

## Antes de empezar: cómo se nombra una lista

En [una clase de 2020](https://youtu.be/ZjrKSGgusFA) la cátedra explicó con dos búsquedas cómo se dibuja una lista en UML 2. Hay una `Empresa` que **tiene** muchos `Empleado`, y se busca uno por DNI y varios por apellido.

![Buscar un empleado por DNI: se recorre la lista y se guarda el que coincide](../../assets/diagramas/g3-empleado-dni.svg)

![Buscar empleados por apellido: se crea una lista nueva y se agregan los que coinciden](../../assets/diagramas/g3-empleado-apellido.svg)

| Se escribe | Quiere decir |
|:---|:---|
| `LTE[e]: Empleado` | **Un** empleado cualquiera de la lista. Lo que va entre corchetes es el **selector**: dice cuál, y *e* es un empleado, no un número de posición |
| `LEE[*]: Empleado` | **Toda** la lista, sin importar ninguno en particular |
| `LTE: Lista` | No va. No agregues una clase `Lista` al modelo: la línea de vida es de `Empleado` |

> [!NOTE] ¿Corchetes o paréntesis?
> UML 2 usa **corchetes**, y en una corrección de 2020 los pidieron así. La guía de 2026 usa **paréntesis**: `LTP(*)`, `LTP(p)`. Los dos se entienden. Elegí uno y usalo en todo el examen. Acá sigo la guía de 2026.

> [!WARNING] El multiobjeto ya no existe
> En UML 1.4 una lista se dibujaba con dos rectángulos superpuestos, el **multiobjeto**. UML 2.0 lo sacó, y lo reemplaza el selector. Si lo ves en un apunte viejo, traducilo.

El `Add(e)` es un mensaje **simulado**: representa agregar a la lista, y no aparece como operación en el diagrama de clases. Los mensajes de retorno son opcionales cuando no aportan nada.

## Ejercicio 1. Buscar y registrar en CliLab

Dados los ejercicios 1 y 2 de la Guía de TP de Introducción al Modelado Orientado a Objeto, modele las siguientes interacciones:

- Búsqueda de médico por número de matrícula.
- Búsqueda de pacientes por apellido.
- Registrar un nuevo análisis.

*El enunciado de CliLab y su diagrama de clases están en la [guía 2](2-clases.md). La cátedra tiene resuelto el alta de un análisis en sus diapositivas: [Agregar análisis](agregar-analisis.md#la-secuencia).*

### Resolución

**Médico por matrícula.** La matrícula es **única**: es una búsqueda indexada, `get(matricula)`, sin recorrer nada.

![Secuencia para buscar un médico por matrícula](../../assets/diagramas/g3-medico.svg)

**Pacientes por apellido.** El apellido **se repite**: el resultado es una lista. Se crea vacía, se recorre la grande con `loop` y se agrega con `opt`.

![Secuencia para buscar pacientes por apellido](../../assets/diagramas/g3-pacientes.svg)

**Registrar un análisis.** Las dos búsquedas de arriba se reutilizan con `ref`.

![Secuencia para registrar un análisis nuevo](../../assets/diagramas/g3-analisis.svg)

| Qué mirar | Por qué |
|:---|:---|
| ¿`get` o `loop`? | Si el dato identifica a **uno**, `get`. Si puede haber varios, `loop` + `opt` + `add` |
| Los tipos de análisis se piden **antes** de mostrar el formulario | Si la pantalla los tiene que ofrecer, alguien los tuvo que buscar |
| El `ref` toca **todas** las líneas de vida que participan adentro | Es una corrección de clase: un `ref` angostito no dice qué objetos usa |
| `registrarAnalisis(…)` va a `CliLab` | Es un **alta**: pasa por la clase principal |
| `CliLab` crea el análisis **y lo agrega** a `LTA` | Sin el `add`, el análisis nuevo se pierde |
| `p` y `m` salieron de los `ref` | Todo lo que se usa tuvo que ser pedido antes |

## Ejercicio 2. Home banking

Usando diagramas de secuencia modele las interacciones relacionadas con un home banking:

- Autenticación mediante usuario y clave.
- Consulta de saldo.
- Transferencia entre cuentas del cliente.

Considere la existencia de las clases cliente, cuenta, banco, transferencia, si lo cree necesario agregue las clases pantalla y control.

### Resolución

**Autenticación**

![Secuencia para ingresar con usuario y clave](../../assets/diagramas/g3-login.svg)

**Consulta de saldo**

![Secuencia para consultar el saldo de las cuentas](../../assets/diagramas/g3-saldo.svg)

**Transferencia entre cuentas propias**

![Secuencia para transferir entre dos cuentas del cliente](../../assets/diagramas/g3-transferencia.svg)

| Qué mirar | Por qué |
|:---|:---|
| Al entrar se crea `CTRLSesion` con el cliente | Es lo que después contesta «¿quién está usando esto?» en los otros dos casos |
| `Cliente` **verifica** su clave, no la entrega | Es el [Experto](../teoria/3.3-solid-y-grasp.md): el que tiene el dato hace el trabajo. Y la clave no viaja |
| Hay un `alt`, no un `opt` | Los **dos** resultados muestran algo distinto |
| El error dice «usuario **o** clave incorrectos» | No le confirma a un extraño que ese usuario existe |
| La interfaz le pide número y saldo a cada `Cuenta` | Son datos **para mostrar**. Pedir está permitido; modificar, no |
| Consultar el saldo no pasa por `Banco` | Es una **consulta**: puede ir directo |
| Transferir **sí** pasa por `Banco` | Es una modificación, y además registra la transferencia |
| `Cuenta` contesta `tieneFondos(monto)` | En vez de pedirle el saldo y comparar afuera |

Del dibujo al código, `transferir` queda así:

```java
public class Banco {
    private List<Cliente> clientes;
    private List<Transferencia> transferencias;

    public Transferencia transferir(Cuenta o, Cuenta d, Money monto) {
        Transferencia t = null;
        if (o.tieneFondos(monto)) {              // opt [ok]
            t = new Transferencia(o, d, monto);  // create()
            t.ejecutar();
            transferencias.add(t);
        }
        return t;
    }
}

public class Transferencia {
    private Cuenta origen;
    private Cuenta destino;
    private Money monto;

    public void ejecutar() {
        origen.debitar(monto);
        destino.acreditar(monto);
    }
}
```

> [!TIP] Para el oral
> ¿Y si se debita y falla antes de acreditar? Las dos operaciones tienen que ir en una **transacción**: o se hacen las dos o ninguna. Es uno de los [mecanismos](evaluar-docente.md#paso-9-determinar-los-mecanismos) que se difieren al diseño detallado. Nombrarlo suma.

## Ejercicio 3. El videoclub

El siguiente diagrama de secuencia muestra la operatoria para el préstamo de un videoclub.

![Secuencia del préstamo en el videoclub](../../assets/diagramas/g3-videoclub.svg)

- Confeccionar el diagrama de clases.
- Realizar el correspondiente pseudocódigo.

### Resolución

**De la secuencia a las clases** hay una receta:

| En la secuencia | En el diagrama de clases |
|:---|:---|
| Una línea de vida | Una clase |
| Un mensaje que **llega** | Una operación de esa clase |
| Sus parámetros y su respuesta | Los parámetros y el tipo de retorno |
| Un objeto que le manda mensajes a otro | Lo conoce: una asociación, o lo recibió como parámetro |
| `create()` | El que crea, normalmente también lo guarda |

![Diagrama de clases del videoclub](../../assets/diagramas/g3-videoclub-clases.svg)

```java
public class Videoclub {
    private String nombre;
    private List<Socio> socios;
    private List<Video> videos;
    private List<Prestamo> prestamos;

    public Prestamo prestar(Video v, Socio s) {
        Prestamo prestamo = null;
        if (s.verifSituacion() && v.verifDisponibilidad()) {
            prestamo = new Prestamo();
            prestamo.registrarPrestamo(v, s);
            prestamos.add(prestamo);
        }
        return prestamo;
    }
}

public class Socio {
    private int numero;
    private String nombre;
    public bool verifSituacion();
}

public class Video {
    private int codigo;
    private String titulo;
    public bool verifDisponibilidad();
}

public class Prestamo {
    private Date fecha;
    private Date fechaDevolucion;
    private Video video;
    private Socio socio;

    public bool registrarPrestamo(Video v, Socio s) {
        video = v;
        socio = s;
        fecha = hoy();
        return true;
    }
}
```

> [!WARNING] Dos cosas que el dibujo no muestra
> - **Quién guarda el préstamo.** Se crea y se devuelve, y nadie lo agrega a una lista. En el código lo sumé: `prestamos.add(prestamo)`.
> - **Qué pasa si algo da falso.** Las dos verificaciones contestan `true` porque es el camino estándar. En el código hace falta el `if`.

Los atributos no están en la secuencia: son los mínimos para que las operaciones tengan sentido.

## Ejercicio 4. Venta con acumulación de puntos

Dado el ejercicio N.º 4 de la Guía de TP N.º 5, confeccionar el diagrama de secuencia para registrar una venta a un cliente Premium con acumulación de puntos, para simplificar la interacción suponga que solo involucra un libro por venta.

*La numeración es de otro año. Es la librería «Sarmiento», el [ejercicio 3 de la guía 2](2-clases.md).*

### Resolución

![Secuencia para registrar una venta a un cliente Premium](../../assets/diagramas/g3-venta.svg)

| Qué mirar | Por qué |
|:---|:---|
| Se buscan `c` y `li` antes de registrar | No se puede vender algo que nadie buscó |
| `Libreria` calcula los puntos | La regla (cuántos puntos por peso) es de la librería, no del cliente ni de la tarjeta |
| `Tarjeta` crea la `Acumulacion` y la agrega a su lista | Es quien guarda los movimientos: el **Creador** de GRASP |
| El precio se le pide al libro y se **pasa** a la venta | Queda el de hoy, aunque mañana aumente |
| `create(c, li, precio)` hace la única línea adentro | Con un libro por venta alcanza. Con varios, un `loop` y `agregarLinea(…)` |

Si el cliente **canjeara** puntos, en vez de `acumular(…)` iría `canjear(…)`, y antes habría que preguntarle a la tarjeta si le alcanza: `getSaldo()`.

## Ejercicio 5. Del código a la secuencia

A partir del siguiente código escrito en lenguaje C# obtenga el diagrama de secuencia correspondiente.

```cs
public class Venta
{
    private List<LineaVenta> lineas = new List<LineaVenta>();
    public Dinero getTotal()
    {
        Dinero total = new Dinero();
        Dinero subtotal = null;
        foreach (LineaVenta linea in lineas)
        {
            subtotal = linea.getSubtotal();
            total.Sumar(subtotal);
        }
        return total;
    }
}
```

### Resolución

![Secuencia de getTotal](../../assets/diagramas/g3-gettotal.svg)

| En el código | En el dibujo |
|:---|:---|
| `getTotal()` | Un mensaje que llega **desde afuera**: no se sabe quién lo llama |
| `new Dinero()` | `create()`, y el objeto aparece a esa altura |
| `subtotal = null` | **Nada.** Es una variable, todavía no hay ningún objeto |
| `foreach` | `loop`, con la guarda |
| `linea.getSubtotal()` | Un mensaje a **una** línea: `lineas(linea)` |
| `subtotal = …` | La respuesta, con ese nombre |
| `return total` | La respuesta final |

Es la misma idea que el **Experto**: `Venta` sabe el total porque conoce sus líneas, y cada línea sabe su subtotal.

*Fuentes: guía de trabajos prácticos 3, «Introducción al modelado de interacciones» (cátedra, 2026); clase grabada sobre diagramas de secuencia (cátedra, mayo de 2020), de donde salen las dos búsquedas de `Empresa`; correcciones de clase de 2020. Las resoluciones son propias. La secuencia del videoclub es la de la guía, vuelta a dibujar.*
