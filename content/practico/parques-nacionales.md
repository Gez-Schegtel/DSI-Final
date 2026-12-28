---
title: "Final de 2014: Parques Nacionales"
corto: "Parques Nacionales, 2014"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> Una clasificación en **niveles** (clase, familia, especie), un **dispositivo** que da un dato solo y un ejercicio de **Singleton con código**. Es el que circula como «Modelo de final 12». El enunciado es literal, con los puntos que figuran. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [foto del enunciado](../../material/examenes/final-parques-nacionales.pdf). De estudiantes: [una resolución](../../material/examenes/final-parques-nacionales.pdf#page=2) y [otra, comentada](../../material/examenes/final-parques-nacionales.pdf#page=6).

**Ejercicio 1 (75 puntos).** La Administración de Parques Nacionales encarará una enérgica campaña de protección a especies amenazadas, en algunos casos por acción directa del hombre (por ej. la caza furtiva del Yaguareté) o por acción indirecta cuando se afecta el hábitat (por ej. tala de árboles). Como primera medida en cada área protegida de la Argentina se efectuará un relevamiento de los animales antes mencionados. En conjunto con el equipo informático se ha delineado la operatoria general:

Cada guardaparque o persona designada para el rastrillaje, deberá llevar consigo un dispositivo móvil equipado con GPS, por cada animal visualizado se deberá evaluar su estado de conservación y proceder a la registración, para ello primeramente se introducirán dos niveles taxonómicos del árbol filogenético (clasificación de los seres vivos) para ayudar en la búsqueda de la especie en cuestión (por ej. Clase: Mamífero, Familia: Felino), el sistema deberá proporcionar una lista de todas las especies buscadas en esta rama, de la cual se podrá seleccionar una (por ej. Especie: Pantera Onca), esto desplegará detalles del animal incluyendo, el estado de conservación y una foto para su mejor identificación, si la especie se identificó correctamente entonces se confirma la registración (con la obtención automática de las coordenadas).

Si el estado de conservación de la especie es el más crítico, entonces los guardaparques tienen la orden de intentar atrapar temporalmente al animal y colocarle un dispositivo de rastreo para su posterior seguimiento, en ese caso deberán también dejar asentado el método por el que se intentó apresar al ejemplar (por ej. sedación mediante dardos) y fundamentalmente el ID del rastreador colocado.

El Director Nacional de Conservación de Áreas Protegidas (responsable de una de las direcciones subordinadas) requerirá mensualmente un informe indicando la especie en un Mapa de Conservación de acuerdo a la información recabada.

Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso.

   b. Describir el caso de uso «Registrar especie bajo amenaza», incluyendo el camino estándar y al menos dos caminos alternativos significativos.

2. Realización del caso de uso «Registrar especie bajo amenaza»:

   a. Confeccionar 3 tarjetas CRC.

   b. Para cada clase identificada, especificar sus atributos y operaciones.

   c. Desarrollar el diagrama de clases UML.

   d. Desarrollar el diagrama de secuencia UML para el camino estándar.

**Ejercicio 2 (25 puntos).** ¿Qué clase de las descubiertas anteriormente sería conveniente rediseñar como **Singleton**? Justifique y codifique en pseudocódigo o lenguaje de su preferencia dicha clase, haciendo hincapié en las características propias del patrón solicitado.

## La trampa del enunciado

> [!WARNING] «El estado más crítico» es una condición, no el camino estándar
> Colocar el rastreador ocurre **solo si** la especie está en el estado más crítico. No va en el camino estándar: es un alternativo, o un caso de uso que **extiende**. Si lo dibujás como paso fijo, estás diciendo que se les pone rastreador a todos los animales.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Parques Nacionales](../../assets/diagramas/par-cu.svg)

- *Registrar rastreo* **extiende** a *Registrar especie bajo amenaza*, con la condición escrita. También puede hacerse después: apresar al animal lleva tiempo.
- El **GPS** es un actor: es un dispositivo externo que entrega las coordenadas.
- *Administrar especies* y *guardaparques* salen de la pregunta «¿quién carga lo que los demás consultan?».

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Registrar especie bajo amenaza»**

**Actor:** Guardaparque. **Actor secundario:** GPS.

**Precondición:** el guardaparque está autenticado. Hay especies buscadas cargadas.

**Poscondición:** queda registrado el avistaje, con la especie, el lugar, la fecha y quién lo hizo.

**Camino estándar**

1. El guardaparque indica que quiere registrar una especie.
2. El sistema muestra las clases y las familias.
3. El guardaparque elige una clase y una familia.
4. El sistema muestra las especies buscadas de esa rama.
5. El guardaparque elige una especie.
6. El sistema muestra la descripción, el estado de conservación y la foto.
7. El guardaparque confirma que es la especie que vio.
8. El sistema le pide las coordenadas al GPS.
9. El GPS devuelve las coordenadas.
10. El sistema registra el avistaje e informa que quedó guardado.

**Caminos alternativos**

**7.a La especie no es la que se vio**

1. El guardaparque indica que no coincide.
2. Ir a 4.

**9.a El GPS no tiene señal**

1. El sistema solicita que el guardaparque marque el lugar en el mapa.
2. El guardaparque marca el lugar.
3. Ir a 10.

**10.a La especie está en el estado de conservación más crítico**

1. El sistema registra el avistaje y solicita el método con el que se intentó apresar al ejemplar y el ID del rastreador.
2. El guardaparque ingresa los datos.
3. El sistema los agrega al registro e informa que quedó guardado.
4. Finaliza el caso de uso.

## 2a. Tarjetas CRC

![Tarjetas CRC de Especie, Registro y Rastreo](../../assets/diagramas/par-crc.svg)

## 2b y 2c. Diagrama de clases

![Clases que realizan «Registrar especie bajo amenaza»](../../assets/diagramas/par-clases.svg)

- `ClaseTaxonomica` y `Familia` son **clases**, no textos: se eligen de una lista y cada una conoce a las de abajo.
- El estado de conservación también es una clase, con un `nivel` para saber cuál es el **más crítico**.
- `Registro` **1 — 0..1** `Rastreo`: solo algunos registros lo tienen.

## 2d. Diagrama de secuencia

![Secuencia del camino estándar de «Registrar especie bajo amenaza»](../../assets/diagramas/par-secuencia.svg)

**`ref` Buscar especies**

![Buscar las especies buscadas de una familia](../../assets/diagramas/par-ref-buscar.svg)

- `getEstado()` está antes de registrar: con esa respuesta se decide si se sigue por el alternativo 10.a.
- Las coordenadas no las escribe nadie: se le piden al **GPS**. `g` es el guardaparque autenticado.
- `agregarRegistro(…)` **crea** el registro y lo **guarda**: `LR(*): Registro` es la lista de la clase principal.

## Ejercicio 2: Singleton

La clase conveniente es **`ParquesNacionales`**, la clase principal. Hay **una sola** administración, y todos los controladores tienen que usar **la misma** instancia: si cada uno creara la suya, los registros quedarían repartidos en listas distintas.

```java
public class ParquesNacionales {

    private static ParquesNacionales instancia;   // la única, guardada en la propia clase

    private List<ClaseTaxonomica> clases;
    private List<Registro> registros;

    private ParquesNacionales() {                 // privado: nadie de afuera puede usar new
        clases = new ArrayList<>();
        registros = new ArrayList<>();
    }

    public static ParquesNacionales getInstancia() {   // punto de acceso global
        if (instancia == null) {
            instancia = new ParquesNacionales();       // se crea recién la primera vez
        }
        return instancia;
    }

    public Registro agregarRegistro(Guardaparque g, Especie e, double lat, double lon) {
        Registro r = new Registro(g, e, lat, lon);
        registros.add(r);
        return r;
    }
}

// Uso, desde el controlador:
ParquesNacionales pn = ParquesNacionales.getInstancia();
```

Las tres características que piden remarcar:

1. **Constructor privado**: impide crear otra.
2. **Atributo estático** con la única instancia: es de la clase, no de un objeto.
3. **Método estático** `getInstancia()`: la crea la primera vez y después devuelve siempre la misma.

La teoría está en [patrones de diseño](../teoria/6.1-patrones-de-diseno.md).

## Autocorrección

- [ ] El rastreador aparece como alternativo o como `«extend»`, con su condición
- [ ] El GPS está afuera del sistema
- [ ] La búsqueda va por clase y familia, y filtra las especies buscadas
- [ ] El Singleton tiene constructor privado, atributo estático y método estático
- [ ] Justificaste **por qué** esa clase debe tener una sola instancia

*Fuentes: final de 2014 («Modelo de final 12»), de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
