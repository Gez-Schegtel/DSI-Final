---
title: "Caso resuelto: Las Leonas del Sur"
corto: "Las Leonas del Sur"
subtitle: "Práctico"
---

> [!IMPORTANT] Qué agrega este caso
> Es el escenario que la cátedra usó **todo 2026**. Tiene **historial** (algo que cambia y no se puede perder), una **máquina de estados** con estado compuesto y un listado con corte de control.
>
> El **diagrama de clases**, el **pseudocódigo** y el **Warnier** parten de la **resolución oficial**. Lo que cambia respecto de ella está dicho, con el porqué. El resto es **propio**.

Las resoluciones oficiales, en PDF: [clases y código](../../material/2026/leonas-clases-y-codigo.pdf) e [informes](../../material/2026/leonas-layout-y-warnier.pdf).

## Enunciado

El Club Deportivo "Las Leonas del Sur" cuenta con más de 250 jugadoras distribuidas en distintas categorías de hockey femenino (Sub-10, Sub-12, Sub-14, Sub-16, Sub-19 y Primera). Actualmente la información de las jugadoras se gestiona mediante planillas electrónicas independientes y registros en papel, lo que genera inconsistencias, pérdida de información histórica y dificultades para realizar consultas consolidadas, especialmente cuando las jugadoras cambian de categoría o se requiere verificar el estado de pago de las cuotas.

La Comisión Directiva decide desarrollar un sistema web que centralice la gestión de la información de las jugadoras y permita almacenar su evolución a lo largo del tiempo. El sistema deberá registrar los datos personales de cada jugadora, incluyendo información de contacto, fecha de nacimiento y datos del tutor responsable.

Al inicio de cada temporada, los padres o tutores deberán ingresar al sistema. Si la jugadora es nueva en el club, deberán realizar el alta correspondiente, completando toda su información personal y asignando la categoría en la que comenzará a jugar. Si la jugadora ya pertenecía al club, deberán actualizar sus datos personales en caso de ser necesario y confirmar o modificar la categoría correspondiente a la nueva temporada. En todos los casos, el sistema deberá conservar el registro histórico, permitiendo consultar posteriormente en qué categorías participó la jugadora en temporadas anteriores.

El club también requiere que el administrador contable registre mensualmente el pago de la cuota social y deportiva. Por cada jugadora deberá almacenarse el mes correspondiente, la fecha de pago, el importe y el estado (pagado, pendiente o vencido). El sistema deberá permitir consultar el historial completo de pagos y generar listados de deudoras por categoría o por período.

Por otra parte, cada categoría cuenta con uno o más managers responsables de la organización deportiva. Estos usuarios deberán poder acceder únicamente a las jugadoras de su categoría para completar información relevante, como número de camiseta asignado en la temporada, posición habitual de juego y si la jugadora actúa como refuerzo en otra categoría. Asimismo, se deberá conservar el historial de estos datos, de modo que pueda reconstruirse la trayectoria deportiva de cada jugadora dentro del club.

El sistema deberá contemplar distintos perfiles de usuario con permisos diferenciados (padres/tutores, administrador contable y managers de categoría), garantizar la integridad de los datos y permitir la consulta histórica integral de cada jugadora, incluyendo sus cambios de categoría, registros deportivos y estado de cuotas a lo largo de los años.

### Lo que pide la cátedra, tema por tema

**Clases.** 1) Realice el diagrama de clases completo. 2) Derive el pseudocódigo a partir del diagrama de clases.

**Interacciones.** Usando diagramas de secuencia modele las siguientes interacciones: 1) Registrar nueva jugadora. 2) Modificar número de camiseta de una jugadora. 3) Listar todas las jugadoras de la categoría sub 12 que hayan pagado la cuota del mes actual.

**Entradas y salidas.** 1) Considerando el supuesto de que existe tanto una aplicación web como una móvil, diseñar las pantallas de registrar pago de cuotas tanto en versión web como mobile. 2) Listado de todas las jugadoras ordenadas por categoría: infantiles, sub12, sub14, etc para un año determinado. 3) Detalle de pagos que permita filtrar una fecha desde y una fecha hasta y el total recaudado.

**Estados.** Al inicio de cada temporada, el padre o tutor deberá iniciar la inscripción de la jugadora en el sistema. Una vez iniciado el trámite, la inscripción quedará en estado Borrador, permitiendo completar o modificar los datos requeridos sin que todavía sea considerada formalmente presentada. Cuando el tutor haya completado la información personal y seleccionado la categoría correspondiente, podrá enviar la inscripción para su revisión.

La inscripción será revisada por el club para verificar que la información ingresada sea correcta y que se cumplan los requisitos establecidos para la temporada, así como que la categoría sea la correspondiente a la jugadora. Durante esta instancia, la inscripción se encontrará En revisión por el club, lo que puede llevar varios días. Si se detectan datos incompletos o incorrectos, la inscripción pasará a estar observada, permitiendo al padre o tutor realizar las correcciones necesarias y volver a presentarla. Si la información es válida, la inscripción será aprobada, quedando la jugadora habilitada para participar en la temporada.

Antes de que la inscripción sea aprobada, el padre o tutor podrá desistir del trámite. Asimismo, si transcurre el período establecido para completar una inscripción que se encuentra en proceso sin que se realicen las acciones requeridas, el sistema podrá establecerla como Vencida. Realizar el diagrama de estado del objeto "Inscripción".

> [!NOTE] Lo que agregamos para que quede con la forma del final
> El diagrama de casos de uso, la descripción de *Registrar nueva jugadora* con dos alternativos y tres tarjetas CRC.

## La trampa del enunciado

> [!WARNING] El número de camiseta no es un atributo de la jugadora
> Cambia por temporada y por categoría, y hay que poder reconstruirlo. Si lo ponés en `Jugadora`, cada cambio **pisa** el anterior y la historia se pierde. Lo mismo pasa con la posición, con «es refuerzo» y con la categoría.
>
> La cátedra lo resuelve con una clase en el medio, **`HistoriaJugadora`**, con fecha desde y fecha hasta.

Es la misma idea que la [clase asociación](../teoria/3.2a-uml-y-vista-estatica.md): los datos no son de la jugadora ni de la categoría, sino **del paso** de una por la otra.

## Diagrama de casos de uso

![Diagrama de casos de uso de Las Leonas del Sur](../../assets/diagramas/leonas-cu.svg)

- **Secretaría** es un supuesto: el enunciado dice que «el club» revisa, sin nombrar quién.
- **Tiempo** es el actor que dispara los vencimientos.
- **Administrar categorías y managers** sale de la pregunta «¿quién carga lo que los demás consultan?».

## Descripción de «Registrar nueva jugadora»

- **Actor**: Tutor.
- **Precondición**: el tutor está autenticado.
- **Poscondición**: la jugadora quedó registrada, vinculada con su tutor y con su categoría.

**Camino estándar**

1. El tutor indica que quiere registrar una jugadora.
2. El sistema muestra las categorías y pide los datos de la jugadora.
3. El tutor ingresa los datos y elige la categoría.
4. El sistema verifica que la jugadora no esté registrada y muestra el resumen.
5. El tutor confirma.
6. El sistema registra a la jugadora en la categoría e informa que quedó registrada.

**Caminos alternativos**

**4.a La jugadora ya está registrada**

1. El sistema informa que ya pertenece al club y que corresponde actualizar sus datos de la temporada.
2. Finaliza el caso de uso.

**4.b La edad no corresponde a la categoría elegida**

1. El sistema informa qué categoría le corresponde.
2. El tutor elige otra categoría.
3. Ir a 4.

## Tarjetas CRC

![Tarjetas CRC de Jugadora, HistoriaJugadora y Categoria](../../assets/diagramas/leonas-crc.svg)

## Diagrama de clases

![Clases del club y las que realizan «Registrar nueva jugadora»](../../assets/diagramas/leonas-clases.svg)

**Cómo se lee la navegabilidad**

- **`Jugadora` → `Pago`**, en un solo sentido: la jugadora conoce sus pagos y el pago no sabe de quién es.
- **`Jugadora` ↔ `HistoriaJugadora` ↔ `Categoria`**, en los dos: hay que poder preguntar «¿en qué categorías jugó?» y también «¿quiénes jugaron en Sub-12?».
- **`Tutor` ↔ `Jugadora`**: el tutor ve a sus jugadoras y desde la ficha se llega al tutor.

**Qué cambié de la resolución oficial**

| Resolución de la cátedra | Acá | Por qué |
|:---|:---|:---|
| `Pago` no tiene estado | `estado: string` | El escenario lo pide: pagado, pendiente o vencido |
| `Manager` 1 — 1..\* `Categoria` | 1..\* — 1..\* | «Cada categoría cuenta con uno o más managers» |
| Un rombo hacia `Categoria` en el diagrama, pero en el código `LDS` tiene una lista de `Manager` | `LDS` tiene categorías, en los dos | El diagrama y el código tienen que decir lo mismo. A los managers se llega por `Persona` |
| Atributos de `Persona` con `-` en el diagrama y `protected` en el código | `#` en los dos | Es el símbolo de `protected` |
| `agregarJugadora(…)` con `-` | Con `+` | La llama el controlador, que es otra clase |
| Una categoría tiene **1..\*** historias | **\*** | Una categoría recién creada todavía no tiene jugadoras |
| Solo clases entidad | Se suman `UI…`, `CTRL…` y `CTRLSesion` | En el final piden las clases que **realizan** un caso de uso |

> [!NOTE] ¿Y la clase `Inscripcion`?
> La resolución oficial no la tiene: aparece recién en el ejercicio de estados. Si la agregás, va entre `Jugadora` y `Categoria`, con la temporada, la fecha y el **estado**. Al aprobarse, crea la `HistoriaJugadora`.

## Pseudocódigo

```java
public class LDS {
    private string razonSocial;
    private string cuit;
    private string direccion;
    private List<Persona> personas;
    private List<Pago> pagos;
    private List<Categoria> categorias;

    public Jugadora agregarJugadora(Datos datos, Tutor tutor, Categoria cat) {
        Jugadora j = new Jugadora(datos, tutor);
        personas.add(j);
        tutor.addJugadora(j);
        j.setCategoria(hoy(), cat);
        return j;
    }
}

public abstract class Persona {
    protected string nombre;
    protected string apellido;
    protected int dni;
    protected Date fechaNac;
    protected string telefono;
    protected string mail;
}

public class Jugadora extends Persona {
    private Date fechaIngreso;
    private Tutor tutor;                       // navegable hacia uno
    private List<Pago> pagos;                  // navegable hacia muchos
    private List<HistoriaJugadora> historias;

    public void setCategoria(Date desde, Categoria cat) {
        HistoriaJugadora h = new HistoriaJugadora(desde, this, cat);
        historias.add(h);
        cat.addHistoria(h);                    // bidireccional: las dos referencias
    }
}

public class HistoriaJugadora {
    private Date fechaDesde;
    private Date fechaHasta;                   // null mientras está vigente
    private int nroCamiseta;
    private string posicionHab;
    private boolean esRefuerzo;
    private Jugadora jugadora;
    private Categoria categoria;
}

public class Pago {                            // no conoce a la jugadora
    private string mes;
    private Date fechaPago;
    private double importe;
    private string medioPago;
    private string estado;
}
```

`Tutor` tiene `List<Jugadora>`; `Manager`, `List<Categoria>`; `Categoria`, `List<HistoriaJugadora>`.

> [!TIP] Dónde se ve la navegabilidad
> `Pago` **no** tiene un atributo `Jugadora`: esa punta no es navegable. Es la pregunta típica sobre este ejercicio.

## Secuencia 1: registrar nueva jugadora

![Secuencia del camino estándar de «Registrar nueva jugadora»](../../assets/diagramas/leonas-secuencia.svg)

**`ref` Registrar jugadora** (paso 6)

![Registrar jugadora](../../assets/diagramas/leonas-ref-registrar.svg)

- El **tutor** no se pregunta: es el usuario autenticado, y lo sabe `CTRLSesion`.
- `get(dni)` es una **búsqueda indexada**: no hace falta `loop`.
- La jugadora se guarda en **tres** lugares: la lista del club, la del tutor y, por medio de `h`, la de la categoría. Si falta uno, un listado va a salir incompleto.
- `Jugadora` crea su historia porque la va a contener: es [Creador](../teoria/3.3-solid-y-grasp.md).

## Secuencia 2: modificar el número de camiseta

Se muestra la parte importante. Antes, el manager eligió a la jugadora y escribió el número.

![Modificar el número de camiseta](../../assets/diagramas/leonas-ref-camiseta.svg)

- Es una **modificación**: pasa por `LDS`.
- **No hay un `setNroCamiseta(nro)`**. Se **cierra** la historia vigente y se **crea** otra, que copia de `h` la posición, el refuerzo y la categoría. Así se puede reconstruir la trayectoria.
- `h` es la historia vigente: la última que la jugadora agregó a su lista.

## Secuencia 3: jugadoras de Sub-12 al día

![Listar las jugadoras de Sub-12 que pagaron el mes](../../assets/diagramas/leonas-ref-listar.svg)

- La categoría se busca **por clave**; las historias se **recorren**.
- El primer `opt` descarta a las que **ya no están** en Sub-12. Olvidarlo es el error más fácil: sin él aparecen jugadoras de temporadas viejas.
- `pagoMes(mes)` lo responde la **jugadora**, que es quien conoce sus pagos: es [Experto en información](../teoria/3.3-solid-y-grasp.md).

## Máquina de estados de la inscripción

![Máquina de estados de «Inscripción»](../../assets/diagramas/leonas-estados.svg)

| Decisión | Por qué |
|:---|:---|
| **En trámite** es un estado **compuesto** | «Antes de que sea aprobada, podrá desistir» vale para los tres de adentro. Con una sola flecha desde el borde alcanza |
| «Modificar datos» es una **transición interna** | El tutor puede hacerlo muchas veces y sigue en borrador |
| `enviar` lleva la guarda **`[completa]`** | «Cuando haya completado la información y seleccionado la categoría» |
| `after(plazo)` sale de **Borrador** y de **Observada**, no de En revisión | Es una **interpretación**, no lo dice la cátedra: vence cuando le toca actuar al tutor. Si el club se demora, no es culpa suya |
| `aprobar / habilitar jugadora` | La habilitación es el **efecto** de la transición |

> [!TIP] Si te lo piden en el oral
> Este ejemplo sirve para contestar **cuándo conviene** modelar una máquina de estados: la inscripción reacciona distinto al mismo evento según el momento. En borrador se puede modificar; en revisión, no.

## Pantallas: registrar el pago de cuotas

![Registrar pago, en versión web y en versión móvil](../../assets/diagramas/leonas-pantalla.svg)

| N.º | Decisión | Por qué |
|:---:|:---|:---|
| 1 | La jugadora elegida arriba, con categoría, DNI y tutora | Permite verificar que es la correcta **antes** de cobrarle |
| 2 | La cuota pagada no tiene casilla | Previene el error de cobrarla dos veces |
| 3 | «Vencida» se distingue por la palabra, el peso y el color | El estado se entiende sin depender del color |
| 4 | «Este pago» repite lo elegido y suma solo | Reconocer en vez de recordar; nadie hace la cuenta |
| 5 | El botón dice qué hace y por cuánto | Botones claros; es la última verificación |
| 6 | En el celular, una columna y solo lo que se debe | Pantalla chica: lo importante primero, lo pagado detrás de un enlace |
| 7 | Total y botón fijos abajo | Quedan a la vista y al alcance del pulgar |

La fecha viene cargada con la de hoy y el medio de pago se elige de una lista.

## Listados

**Jugadoras del año, ordenadas por categoría.** «Ordenado por» quiere decir que la categoría es el **corte de control**.

![Warnier-Orr del listado de jugadoras por categoría](../../assets/diagramas/leonas-warnier.svg)

**Historial de pagos entre dos fechas.** No tiene corte, así que la página lleva directo a las filas:

- **Cabecera**: fecha de impresión, fecha desde y fecha hasta.
- **Cuerpo** → **Página** (*p* veces) → **Cuerpo** → **Línea de pago** (*L* veces): fecha de pago, mes, jugadora e importe.
- **Pie** de la página: número y total de páginas.
- **Pie** del informe: total recaudado.

La cátedra abre cada fecha en día, mes y año; acá está resumido.

## Si algo no te dio igual

- **Usaste clase asociación** entre `Jugadora` y `Categoria` en vez de `HistoriaJugadora`: también vale, y es la misma idea. Pero la regla clásica es **una sola** instancia por par: si vuelve a la categoría, no alcanza.
- **Pusiste `Refuerzo` como asociación** a otra categoría: es más completo. Con el booleano no se sabe **en cuál** refuerza.
- **`Vencida` sale del borde de En trámite**: es la otra lectura del enunciado. Aclarala en una línea.

*Fuentes: escenario integrador y sus actividades (cátedra, 2026); resoluciones oficiales [«Navegabilidad, diagrama de clases, pseudocódigo»](https://docs.google.com/document/d/1eX7Bb1exExOYOM2X-CIRzR6psa-IB68YkmtxhV83Tdc) y [«Layout y Warnier-Orr»](https://docs.google.com/document/d/1os2QeiN_70En_jMAG-9BvnTB9kQH3llKo23A211nf3I) (2026).*
