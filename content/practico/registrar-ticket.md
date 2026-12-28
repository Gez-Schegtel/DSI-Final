---
title: "Caso resuelto: DevTrack"
corto: "DevTrack"
subtitle: "Práctico"
---

> [!IMPORTANT] Qué agrega este caso
> Dos cosas que no están en los anteriores: usar al **usuario autenticado** (`CTRLSesion`) y hacer una **modificación** en vez de un alta. La cátedra da las dos descripciones ya escritas y pide el resto. La resolución es **propia**.

El original: [escenario «DevTrack», en PDF](../../material/2026/extra-registrar-ticket.pdf).

## Enunciado

NubeSoft es una empresa de desarrollo de software organizada en equipos pequeños que trabajan en distintos proyectos para varios clientes. Actualmente el seguimiento del trabajo se hace con Trello (cada equipo mueve tarjetas entre "Por hacer", "En progreso" y "Hecho") y, por separado, con un sistema de integración continua que ejecuta los pipelines de build y deploy. Esta información está repartida y no hay un lugar único que la centralice.

La empresa decide desarrollar DevTrack, un sistema interno de gestión de tickets que no reemplaza estas herramientas, sino que se apoya en ellas.

Cada desarrollador carga un ticket cuando empieza a trabajar en una tarea, con descripción, proyecto, prioridad y, opcionalmente, el enlace a la tarjeta de Trello asociada. A medida que avanza, actualiza el estado del ticket (abierto → en progreso → resuelto) y puede modificar su descripción o prioridad. Un ticket que deja de tener sentido puede cancelarse sin eliminarlo, para conservar el registro.

Los líderes técnicos necesitan ver todos los tickets de su equipo y poder filtrarlos por estado, prioridad o asignado, para detectar sobrecarga o tareas urgentes sin tomar. También necesitan una vista temporal: por ejemplo, los tickets del sprint actual, o aquellos que llevan abiertos más tiempo del esperado. Son ellos quienes asignan tickets sin dueño a un desarrollador y quienes cierran definitivamente un ticket una vez validado el trabajo.

El sistema también debe consultar información externa en tiempo real: para un ticket con tarjeta de Trello asociada, debe poder traer en qué columna está esa tarjeta ahora mismo; para un ticket cuyo cambio de código ya fue desplegado, debe poder consultar el resultado del último pipeline asociado.

Actualmente el equipo de NubeSoft está desarrollando una funcionalidad adicional pensada para situaciones de ausencia: cuando un desarrollador se toma vacaciones o licencia, el líder técnico necesita reasignar rápidamente todos sus tickets activos. Para eso, el sistema deberá mostrarle al líder los tickets abiertos del desarrollador que se ausenta —verificando antes, contra Trello, que esos tickets sigan realmente activos y no hayan quedado desactualizados—, junto con la carga de trabajo actual del resto del equipo dentro del sprint vigente, para que el líder pueda decidir con criterio a quién reasignar cada ticket.

Un rol administrativo se encarga del alta de usuarios y la configuración general del sistema.

**Se pide**, para cada uno de los dos casos de uso que siguen: tarjetas CRC, diagrama de clases y diagrama de secuencia. Para el primero, también el pseudocódigo.

### CU-01: Registrar ticket

**Actor principal:** Desarrollador. **Actor secundario:** Trello.

El desarrollador registra un nuevo ticket en el sistema al comenzar a trabajar en una tarea. Carga la descripción, el proyecto, la prioridad y, opcionalmente, el enlace a la tarjeta de Trello asociada.

**Precondiciones:** el desarrollador está autenticado en el sistema y pertenece a un equipo con al menos un proyecto activo.

1. El desarrollador selecciona la opción "Registrar ticket".
2. El sistema muestra el formulario de registro, con la lista de proyectos de su equipo y los niveles de prioridad disponibles.
3. El desarrollador ingresa la descripción, selecciona el proyecto y la prioridad.
4. El desarrollador ingresa el enlace a la tarjeta de Trello asociada.
5. El sistema consulta a Trello para verificar que la tarjeta indicada exista.
6. Trello confirma la existencia de la tarjeta.
7. El desarrollador confirma el registro.
8. El sistema registra el ticket y muestra el número de ticket generado.

### CU: Reasignar tickets por ausencia de desarrollador

**Actor primario:** Líder Técnico. **Actores secundarios:** Trello.

**Precondiciones:** el Líder Técnico se encuentra autenticado en el sistema. Existe al menos un desarrollador del equipo con tickets activos asignados.

**Poscondiciones:** los tickets seleccionados quedan reasignados al nuevo desarrollador indicado. Queda registrado el responsable y la fecha de cada reasignación realizada.

1. El sistema muestra las opciones disponibles al Líder Técnico.
2. El Líder Técnico selecciona la opción "Reasignar tickets por ausencia".
3. El sistema muestra la lista de desarrolladores del equipo.
4. El Líder Técnico selecciona el desarrollador que se ausenta.
5. El sistema busca los tickets activos (abiertos o en progreso) asignados a ese desarrollador.
6. El sistema consulta a trello por los estados de tarjeta de los tickets encontrados y devuelve solo los tickets candidatos a reasignación.
7. El Líder Técnico selecciona un ticket de la lista.
8. El sistema muestra la lista de desarrolladores disponibles para asignar.
9. El Líder Técnico selecciona el nuevo desarrollador para ese ticket.
10. El sistema actualiza el ticket con el nuevo desarrollador asignado.
11. El sistema registra el cambio realizado, indicando responsable y fecha.
12. El sistema repite los pasos 9 a 13 hasta que el Líder Técnico decide finalizar la reasignación.
13. El sistema muestra un resumen de los tickets reasignados.

> [!WARNING] El enunciado también trae errores
> - **La numeración.** El paso 12 dice «repite los pasos 9 a 13», y él mismo es el 12. El ciclo correcto es del **7 al 11**.
> - **Los controles de pantalla.** «Selecciona la opción» y «muestra el formulario» van contra la propia guía de la cátedra, que pide no nombrarlos. Si la descripción la escribís vos, poné «indica que quiere registrar un ticket».
>
> Si te toca un enunciado así, aclaralo en una línea y seguí.

## Registrar ticket

### Tarjetas CRC

| Clase | Responsabilidades | Colaboraciones |
|:---|:---|:---|
| **Ticket** | Conocer su número, descripción, prioridad, estado, fecha y enlace | — |
| | Conocer a qué proyecto pertenece | Proyecto |
| | Conocer a quién está asignado | Desarrollador |
| **Desarrollador** | Conocer su nombre y su correo | — |
| | Conocer el equipo que integra | Equipo |
| **Equipo** | Conocer su nombre y quiénes lo integran | Desarrollador |
| | Informar los proyectos en los que trabaja | Proyecto |

### Diagrama de clases

![Clases que realizan «Registrar ticket»](../../assets/diagramas/ticket-clases.svg)

- **`CTRLSesion`** sabe quién está autenticado. Así el sistema muestra **sus** proyectos sin preguntarle quién es.
- **`Ticket` — `Desarrollador` es `0..1`**: el escenario dice que hay tickets **sin dueño**.
- **`PasarelaTrello`** encapsula al sistema externo.

### Pseudocódigo

```java
public class DevTrack {
    private string nombre;
    private List<string> prioridades;
    private List<Ticket> tickets;
    private List<Desarrollador> desarrolladores;
    private List<Equipo> equipos;

    public Ticket agregarTicket(string desc, Proyecto pr, string pri, string enlace, Desarrollador d) {
        Ticket t = new Ticket(desc, pr, pri, enlace, d);
        tickets.add(t);
        return t;
    }
}

public class Ticket {
    private int numero;
    private string descripcion;
    private string prioridad;
    private string estado;          // nace "abierto"
    private string enlaceTrello;
    private Date fecha;
    private Proyecto proyecto;      // navegable hacia uno
    private Desarrollador asignado; // puede ser null: 0..1
}

public class Desarrollador {
    private string nombre;
    private string email;
    private Equipo equipo;
}

public class Equipo {
    private string nombre;
    private List<Proyecto> proyectos;   // navegable hacia muchos
}
```

`Desarrollador` **no** tiene una lista de tickets: la asociación solo se navega desde el ticket. Si «ver mis tickets» fuera frecuente, convendría hacerla bidireccional.

### Diagrama de secuencia

![Secuencia del camino estándar de «Registrar ticket»](../../assets/diagramas/ticket-secuencia.svg)

`getUsuario()`, `getEquipo()` y `getProyectos()` son **consultas**: el controlador va directo. `agregarTicket(…)` es un **alta**: pasa por `DevTrack`.

## Reasignar tickets por ausencia

Es una **modificación** que se repite, y cada cambio deja **historia**.

### Tarjetas CRC

| Clase | Responsabilidades | Colaboraciones |
|:---|:---|:---|
| **Ticket** | Saber si está activo y de quién es | Desarrollador |
| | Cambiar de responsable y dejar constancia del cambio | Reasignacion |
| **Reasignacion** | Conocer su fecha, de quién a quién fue y quién la decidió | Desarrollador |
| **Equipo** | Conocer quién lo lidera y quiénes lo integran | Desarrollador |

### Diagrama de clases

![Clases que realizan «Reasignar tickets por ausencia»](../../assets/diagramas/ticket-reasignar-clases.svg)

- **`Reasignacion`** es una clase porque el enunciado pide guardar «el responsable y la fecha de **cada** reasignación». La historia de un cambio es un objeto, no un atributo que se pisa.
- Tiene **tres** asociaciones con `Desarrollador`: por eso cada una lleva su **rol** (anterior, nuevo, responsable).
- El líder técnico no es una clase aparte: es un `Desarrollador` que **lidera** un equipo. Es un rol, y puede cambiar.

### Diagrama de secuencia

**Primera parte, pasos 1 a 6: buscar los candidatos**

![Secuencia de «Reasignar tickets»: buscar los tickets activos y verificarlos contra Trello](../../assets/diagramas/ticket-reasignar-1.svg)

- Son dos filtros seguidos con el mismo dibujo: `loop` + `opt` + `add`. El primero lo hace `DevTrack`, que tiene los tickets. El segundo, el controlador, porque la respuesta viene **de afuera**.
- `LT`: todos los tickets. `LTA`: los activos de esa persona. `LTC`: los candidatos.

**Segunda parte, pasos 7 a 13: reasignar de a uno y mostrar el resumen**

![Secuencia de «Reasignar tickets»: el ciclo de reasignación y el resumen final](../../assets/diagramas/ticket-reasignar.svg)

- El `loop` tiene una **guarda**: «mientras el líder no finalice».
- `reasignarTicket(…)` pasa por `DevTrack`, como toda modificación, y es el **ticket** el que crea su `Reasignacion`: la contiene (Creador).
- El líder avisa que terminó: ese es el paso 12, y va **afuera** del `loop`. `LR` son las reasignaciones que se hicieron.

> [!TIP] ¿Y la carga de trabajo del equipo?
> El escenario pide mostrarla para decidir con criterio. Es una consulta más, antes de `mostrarDesarrolladores(LD)`: por cada desarrollador, cuántos tickets activos tiene. Se calcula, no se guarda.

## Más casos para practicar

Todos son de 2026 y están resueltos en este sitio.

| Caso | Dónde está | Para practicar |
|:---|:---|:---|
| Consultar resultados, Sacar turno, Armar hoja de ruta | [Guía 5](../guias/5-realizacion.md), ej. 1 a 3 | Realización, solo camino estándar |
| Evaluación de desempeño | [Guía 5](../guias/5-realizacion.md#ejercicio-4-evaluacion-de-desempeno), ej. 4 | Todo: casos de uso, dos descripciones y dos realizaciones |
| Las Leonas del Sur | [Escenario integrador](leonas-del-sur.md) | Todo, con historial y estados |
| SquatGym | [Los casos de uso de la cátedra](squatgym.md) | Casos de uso, arquitectura y patrón |
| ColorMix | [Guía 1](../guias/1-entradas-y-salidas.md#extra-colormix), extra | Informe con dos cortes, pantallas de celular y navegación |
| ÓpticaSun | [Guía 2](../guias/2-clases.md#extra-opticasun), extra | Diagrama de clases de una tienda en línea |
| Reclamos de artículos electrónicos | [Guía 1](../guias/1-entradas-y-salidas.md), ej. 2 y 3 | Informes y pantallas |
| Consejo de Abogados, Fundación Urunday | [Guía 1](../guias/1-entradas-y-salidas.md), ej. 6 y 7 | Pantallas y navegación |

*Fuentes: «Ejercicio Extra 30/9» y «Ejercicio extra sistema de gestión de tickets» (cátedra, 2026); convenciones de «Realización de casos de uso» (2026).*
