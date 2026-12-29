---
title: "Guía del examen práctico"
subtitle: "Práctico"
---

> [!IMPORTANT] Lo que no podés no saber
> - Todo sale del **camino estándar**: cada paso se convierte en mensajes, y cada mensaje en una operación del diagrama de clases.
> - Toda realización lleva **interfaz** (`UINombreCU`), **controlador** (`CTRLNombreCU`) y una **clase principal** que gestiona el sistema.
> - Una **alta, baja o modificación** pasa **siempre** por la clase principal. Una consulta puede ir directo a la clase.
> - Una lista **completa** la entrega el sistema. Una lista **filtrada** hay que recorrerla con `loop`.
> - En la descripción del caso de uso **no** van atributos, operaciones ni controles de pantalla.

Esta guía junta las convenciones de la cátedra (guías de trabajos prácticos 3, 4 y «Realización de casos de uso», diapositivas y consigna del TPI 2026) con los doce finales que hay. Lo que no sale de la cátedra está marcado como **consejo**.

Para practicar **un diagrama por vez** están las guías de trabajos prácticos, resueltas: [casos de uso](../guias/4-casos-de-uso.md), [clases](../guias/2-clases.md), [secuencia](../guias/3-secuencias.md), [pantallas e informes](../guias/1-entradas-y-salidas.md) y [la realización completa](../guias/5-realizacion.md).

## Qué te piden y cuánto vale

Suma 100, así que los puntos sirven como porcentaje del tiempo. La primera columna es el final más nuevo, [Bicicletas](bicicletas.md); la otra, el formato que se repitió antes, como en [Glam Eventos](glam-eventos.md).

| Qué entregás | Octubre de 2026 | Antes |
|:---|:---:|:---:|
| Diagrama de casos de uso del dominio completo | 16 | 10 |
| Descripción de **un** caso de uso | 12, solo el camino estándar | 14, con al menos dos alternativos significativos |
| Tarjetas CRC, sin contar la interfaz ni el controlador | 12, las que intervienen | 12, tres |
| Diagrama de clases con atributos y operaciones | 24 | 20 |
| Diagrama de secuencia del camino estándar | 18 | 28 |
| [Máquina de estados](guia.md#3-la-maquina-de-estados) de un objeto | 18 | — |
| [Diseño de una página](guia.md#2-disenar-la-pagina) | — | 16 |

En *GrowStronger* la página vale 30. En [abril de 2023](repuestos-de-motos.md), en lugar de la página, pidieron un **informe con su Warnier**. Y la [parte práctica de 2026](nodocircular.md) sumó **pseudocódigo** y un **patrón**.

> [!TIP] Consejo: en qué orden hacerlo
> 1. Leé dos veces y marcá **sustantivos**, **verbos** y **condiciones**.
> 2. Escribí la **descripción** del caso de uso que se realiza. Es la base de todo lo demás.
> 3. Hacé un borrador de la **secuencia** y anotá al costado cada operación que aparece.
> 4. Armá el **diagrama de clases** con esas operaciones y pasalo en limpio.
> 5. Copiá las responsabilidades a las **tarjetas CRC**.
> 6. Dejá el **diagrama de casos de uso**, la **máquina de estados** y la **página** para el final si vas justo: no dependen del resto. Pero entregá **algo** de cada punto: a [una entrega de 2023](repuestos-de-motos.md#que-le-corrigieron-a-una-entrega-real) le bajaron 40 puntos por dejar dos sin hacer.

## Los nueve pasos de la realización

Son de la guía de trabajos prácticos 5, que firma **Germán Gaona**. En **seis** relatos de finales anteriores los preguntaron en el oral, y también cayeron en el final escrito de noviembre de 2019. La cátedra tiene dos ejemplos completos, y los dos están hechos paso por paso: [Agregar análisis](../guias/agregar-analisis.md), de las diapositivas de 2026, y [Evaluar docente](../guias/evaluar-docente.md), de la guía.

| Paso | Qué hacés | Dónde está en el examen |
|:---|:---|:---|
| **1.** Describir el flujo de eventos en texto | Camino estándar y alternativos | 1b |
| **2.** Crear la realización | Le asignás una realización, con el mismo nombre | El título del punto 2 |
| **3.** Extender la descripción, si hace falta | Agregás el detalle que falte | 1b |
| **4.** Encontrar las clases | Sustantivos de la descripción, y depurás la lista | 2a y 2b |
| **5.** Describir las responsabilidades | Tarjetas CRC | 2a |
| **6.** Establecer las relaciones entre clases | Primera versión del diagrama de clases | 2b |
| **7.** Distribuir el comportamiento | Diagrama de secuencia | 2c |
| **8.** Describir atributos y asociaciones | Completás el diagrama: atributos, cardinalidad, nombres | 2b |
| **9.** Determinar los mecanismos necesarios | Persistencia, comunicación, manejo de errores, manejo de eventos, distribución, seguridad e interfaz con sistemas legados. Se difieren al diseño detallado | No se pide |

> [!TIP] Cómo acordártelos
> **Texto** (1 a 3) → **clases** (4 a 6) → **mensajes** (7) → **detalle** (8 y 9). La secuencia va **antes** de terminar el diagrama de clases, porque de ella salen las operaciones.

## 1a. Diagrama de casos de uso

**Cómo encontrarlos** (procedimiento de la cátedra):

1. Definí los **límites** del sistema.
2. Identificá los **actores** y sus **objetivos**. Preguntate qué quiere lograr cada uno, qué lee o escribe, qué cambios informa y de cuáles se entera.
3. Definí un caso de uso por cada objetivo. Completá con los **eventos** a los que el sistema responde.

**Tres preguntas para no olvidarte de ninguno:** ¿los actores se autentican?, ¿de dónde sale la información que consultan?, ¿quién la actualiza?

> [!EXAMPLE] La tercera pregunta en acción
> En *Glam Eventos* el interesado consulta el **estado de pago**. Alguien lo tiene que cargar. Entonces hay un caso *Registrar pago* del organizador, aunque el enunciado no lo nombre.

**Tres pruebas para saber si algo es un caso de uso** (Larman, c. 6):

- **Del jefe**: «¿qué hiciste hoy?» «Inicié sesión.» Si el jefe no queda conforme, no es un caso de uso del nivel que buscás.
- **Del proceso elemental**: lo hace **una** persona, en **un** lugar y en **un** momento, y deja los datos en un estado consistente. Si lleva días y varias sesiones, son varios.
- **Del tamaño**: si la descripción tendría **un solo paso**, es un paso.

**Control antes de seguir**

- El sistema es un rectángulo con su nombre, y los actores están **afuera**.
- Los nombres son **verbo en infinitivo + objeto**, desde el punto de vista del actor.
- Cada caso le deja al actor **algo de valor**. «Ingresar DNI» es un paso, no un caso de uso.
- Usaste `«include»` y `«extend»` solo donde hace falta, con la flecha en el sentido correcto.
- No hay flechas que indiquen orden entre casos.

> [!NOTE] ¿Va «Iniciar sesión»?
> No pasa la prueba del jefe, aunque el propio Larman aclara que puede ser importante y difícil. La cátedra lo incluyó en la lista de casos de uso del TPI 2026. **Consejo**: si el enunciado habla de credenciales, ponelo; si no, dejalo como precondición («el alumno está autenticado»).

## 1b. Descripción del caso de uso

Este es el formato de la cátedra:

| Campo | Qué escribir |
|:---|:---|
| **Descripción de caso de uso** | El nombre entre comillas |
| **Actor** | Quién lo inicia; si hay un actor secundario, también |
| **Precondición** | Qué tiene que ser cierto antes |
| **Poscondición** | Qué quedó cierto si salió bien |
| **Camino estándar** | Pasos numerados, alternando «El alumno…» y «El sistema…» |
| **Caminos alternativos** | Número del paso donde se separa + letra + condición, y sus pasos |

Así se escribe un alternativo:

> **3.a No hay evaluaciones pendientes**
>
> 1. El sistema informa que no hay evaluaciones pendientes.
> 2. Finaliza el caso de uso.

> [!WARNING] Lo que la guía prohíbe
> «Deberá tenerse especial cuidado de no mencionar en la descripción del caso de uso atributos, operaciones y asociaciones de los objetos.» Tampoco controles: un ejercicio trae errores plantados a propósito, como `begin_Trans(TarjID, PIN, cantidad)`, «lista desplegable» y «pop up».

**Qué es un alternativo «significativo».** Uno que cambia **cómo sigue el negocio**: no hay lugares, el cliente no es apto, la tarjeta fue rechazada. «El usuario escribió mal el correo» es válido, pero aporta poco. Elegí al menos dos del primer tipo.

**Control antes de seguir**

- Cada paso es **una** acción de **uno** solo: el actor o el sistema.
- Si participa un **sistema externo**, el pedido y la respuesta son **dos pasos**. El que responde puede fallar o no contestar: ahí va un alternativo. Lo corrigió la cátedra en [Sacar turno](../guias/4-casos-de-uso.md#ejercicio-3-sacar-turno), que es un escenario de final.
- El último paso cumple la **poscondición**.
- Cada alternativo dice **dónde empieza**, **qué pasa** y **adónde vuelve** («Ir a 4») o que finaliza.
- Los números de los alternativos coinciden con los del camino estándar. Si agregaste un paso, corregilos: la propia guía de la cátedra tiene ese error.

## 2a. Tarjetas CRC

Formato de la cátedra: **nombre de la clase**, **propósito** (para qué se usa **en este caso de uso**), **responsabilidades** y **colaboraciones**.

**Cómo encontrar las clases.** Listá los sustantivos de la descripción y pasalos por cuatro preguntas:

1. ¿Está dentro de los límites del sistema? Si no, puede ser un **actor**.
2. ¿Tiene un comportamiento que se pueda identificar?
3. ¿Tiene una estructura que se pueda identificar?
4. ¿Se relaciona con otras clases?

Algunos sustantivos no son clases: son **atributos** de otra (el teléfono, la capacidad).

**Cómo escribir responsabilidades.** Hay de dos tipos: **conocer** («conocer su capacidad») y **hacer** («determinar si está libre»). Una responsabilidad **no es un método**: se escribe en palabras y puede terminar en varias operaciones.

**Control antes de seguir**

- Elegiste clases **entidad** con algo que **hacer**, no solo datos.
- En «Colaboraciones» hay **nombres de clases**, y esas clases están en el diagrama.
- Cada colaboración aparece en el diagrama de clases: como una **asociación** si la conoce siempre, o como una **dependencia** (línea punteada) si solo la usa mientras hace algo.

## 2b. Diagrama de clases

**Estructura fija de la cátedra**

- `UINombreCU` 1 — 1 `CTRLNombreCU` 1 — 1 **clase principal**. La segunda línea está en las diapositivas de 2026; en la guía 5 la cátedra la omite [a propósito](../discrepancias.md#el-controlador-lleva-una-linea-a-la-clase-principal).
- La clase principal «gestiona el sistema». Se llama `Sistema` o como la empresa: `CliLab`, `GlamEventos`.
- La clase principal tiene una **composición** de 1 a muchos con las entidades que administra.
- Si hace falta saber quién está autenticado, se agrega `CTRLSesion`.

La consigna del TPI 2026 dice qué es un diagrama «completo»: «atributos (con sus tipos de datos), métodos, visibilidad, asociaciones (todos los tipos), cardinalidad y navegabilidad».

| Elemento | Cómo se escribe |
|:---|:---|
| Atributo | `- nombre: string` |
| Operación | `+ estaLibre(fecha)` |
| Cardinalidad | En **los dos** extremos: `1`, `0..1`, `1..*`, `*` |
| Nombre de la asociación | Un verbo: «solicita», «incluye» |
| Navegabilidad | Flecha abierta hacia la clase que se conoce |
| Composición | Rombo **lleno** del lado del todo |
| Herencia | Triángulo **vacío** hacia el padre |

> [!TIP] Consejo: qué relación usar
> Preguntá en este orden. ¿«Es un»? **Generalización**. ¿La parte se destruye con el todo y pertenece a uno solo? **Composición**. ¿Es un todo-parte más flojo? **Agregación**. ¿Se conocen y nada más? **Asociación**. En la duda entre las dos últimas, poné asociación: nunca está mal. Más en [vista estática](../teoria/3.2a-uml-y-vista-estatica.md).

> [!EXAMPLE] Lo que la cátedra hace clasificar (guía 2)
> Archivo y directorio, edificio y departamentos, curso y alumnos, árbol y hojas, lista y canciones. Edificio–departamento y árbol–hoja son **composición**: sin el todo, la parte no existe. Curso–alumno y lista–canción son **agregación**: la parte sigue viva y puede estar en varios. *La guía no publica respuestas: esta clasificación es propia, con la definición de UML.* Las nueve, con su porqué, están en la [guía 2](../guias/2-clases.md#ejercicio-2-nueve-relaciones).

**Control antes de seguir**

- Ninguna clase quedó suelta.
- Todo atributo tiene tipo y visibilidad.
- No pusiste como atributo algo que ya es una asociación.
- Están también las operaciones `create()` y `set…()` que use tu secuencia: la cátedra las escribe.
- No hay claves foráneas (`idCliente`): eso es un diagrama de base de datos, no de clases.

## 2c. Diagrama de secuencia

Hasta 2023 fue el punto que más valía, y es donde más se pierde. Aprendé el esqueleto de memoria:

![Esqueleto de la secuencia con las convenciones de la cátedra](../../assets/diagramas/sec-esqueleto.svg)

1. El actor **crea** el controlador y el controlador **crea** la interfaz (línea punteada, `create()`).
2. El controlador pide los datos y se los pasa a la interfaz.
3. La interfaz los muestra al actor. El actor responde con línea **punteada**.
4. La interfaz le avisa al controlador, y así con cada paso.
5. Con todo confirmado, el controlador ordena el alta. El sistema **crea** el objeto y lo **guarda** en su lista.
6. El controlador muestra la confirmación, destruye la interfaz y termina.

En tu diagrama no dibujes el `loop` grande del esqueleto: escribí cada ida y vuelta, en el orden de tu camino estándar.

### Los acuerdos de la cátedra

| Situación | Qué se acordó |
|:---|:---|
| Mostrar una **lista completa**, sin filtro | La puede pasar directamente el **sistema**, porque conoce todas las clases |
| **Búsqueda indexada** (por DNI, legajo, código) | Un método directo `get(valor)`, sin recorrer la lista |
| **Consultas** desde el controlador | Puede ir **directo** a la clase, sin pasar por el sistema |
| **Altas, bajas y modificaciones** | Pasan **sí o sí** por el sistema |

### Cuatro recetas

![Las cuatro recetas: lista completa, búsqueda por clave, filtro y alta](../../assets/diagramas/sec-recetas.svg)

**Cómo se nombran las líneas de vida.** `LTP(*): Paciente` es la lista completa; `LTP(p): Paciente`, el elemento *p* de esa lista; `a: Analisis`, un objeto nuevo; `:CliLab`, la clase principal, sin nombre. En UML 2 el selector va entre **corchetes**, `LTP[p]`: la cátedra lo pidió así en 2020 y la guía de 2026 usa paréntesis. Elegí uno para todo el examen. No agregues una clase `ListaPacientes`: la lista ya está en la asociación «a muchos».

### Si lo que buscás puede no estar

«El sistema **verifica que** el médico exista» son dos cosas: buscarlo y **cortar** si no está. El corte se dibuja con `break`: si se cumple la guarda, se hace lo de adentro y lo que sigue abajo **ya no se ejecuta**.

![Registrar un análisis: dos búsquedas, cada una con su break si no encuentra nada](../../assets/diagramas/sec-break.svg)

| Fragmento | Cuándo conviene |
|:---|:---|
| `break` | El error **termina** la operación. El camino bueno sigue abajo, sin meterse adentro de nada |
| `alt` | Los **dos** caminos hacen algo distinto |
| `opt` | Algo pasa **solo si** se cumple. Si no, se sigue igual |

Con tres verificaciones, tres `alt` anidados no se leen; tres `break` seguidos, sí. Así replanteó la cátedra este mismo ejercicio en 2020, y así estaba el parcial que sacó [35 sobre 35](musculo-1p.md#que-corrigio-la-catedra-en-este-parcial). También sirve adentro de un `loop`: apenas aparece lo que buscabas, salís.

**Adentro del `break` va siempre un mensaje**: qué se devuelve o qué se le avisa al actor. Vacío, te lo marcan. «Vos sabés lo que hace, pero tenés que indicarlo en el diagrama», corrigió la cátedra en 2024.

**Cómo achicarlo.** Lo largo se manda a un `ref` con nombre y se dibuja aparte. La cátedra lo hace con «buscarPaciente». El cuadro tiene que **tocar todas** las líneas de vida que usa adentro. Un `«include»` del diagrama de casos de uso también se dibuja así, siempre.

> [!NOTE] `create(datos)` o `create()` y después `set…()`
> La cátedra suele dibujar `create()` y un `set` por cada dato: `setPaciente(p)`, `setMedico(m)`. Pasar los datos en el `create` dice lo mismo con menos flechas. Usá una sola forma en todo el examen.

**Control antes de seguir**

- Seguiste **todos** los pasos del camino estándar y ninguno más.
- El actor habla **solo** con la interfaz, nunca con el controlador.
- Entre el actor y la interfaz van **acciones en palabras** («elige un horario»): una persona no tiene operaciones. De la interfaz hacia adentro, operaciones con sus parámetros.
- Primero se **verifica** y recién después se **crea**.
- Cada mensaje que recibe un objeto es una **operación** de su clase.
- Los objetos nuevos aparecen **a la altura** de su `create()`.
- Lo que se crea se **guarda**: va a una lista (`add`) o se lo pasás a otro objeto que ya se guarda. Si no, se pierde. Fijate que cada `1 ◆— *` del diagrama de clases tenga su `add` cuando creás la parte.
- Todo objeto que manda un mensaje había **recibido** uno antes.

## Pseudocódigo y navegabilidad

Lo pidieron en la [parte práctica de 2026](nodocircular.md): elegir una de las tarjetas CRC y **derivar su código**. En los finales todavía no salió. La regla:

| En el diagrama | En el código |
|:---|:---|
| Navegable, hacia **muchos** | `private List<X> xs;` |
| Navegable, hacia **uno** | `private X x;` |
| **No** navegable | No hay ninguna referencia |
| Navegable en los **dos** sentidos | Cada clase tiene una referencia a la otra |

```java
public class LDS {
    private string direccion;
    private List<Persona> personas;
    private List<Pago> pagos;
    public agregarJugadora(…)
}
public class Jugadora extends Persona {
    private Tutor tutor;
    private List<Pago> pagos;
}
```

El ejercicio completo está resuelto en [Las Leonas del Sur](leonas-del-sur.md), y el del examen, en [NodoCircular](nodocircular.md).

**¿Cuándo hacerla bidireccional?** Depende del negocio. Facilita las consultas, pero complica la actualización: hay que mantener las **dos** referencias. La regla de la cátedra es el **equilibrio**: sin relaciones innecesarias.

## 2. Diseñar la página

Te piden una pantalla y se evalúa si sabés **decidir**. **Consejo**: dibujala prolija y agregá al lado 5 o 6 decisiones con su porqué. Eso convierte un dibujo en un diseño.

**Primero, qué tipo de página es**

| Si es… | Lo que tiene que resolver | Qué usar |
|:---|:---|:---|
| **Formulario** (contratar, pedir) | Que se complete sin errores | Campos agrupados, etiquetas arriba, controles que evitan escribir, errores al lado del campo |
| **Seguimiento o consulta** | Que se entienda el estado de un vistazo | Etapas, tabla de estados, próximo paso, contacto |
| **Listado** | Que se encuentre algo | Buscador, filtros, orden, paginado |

**Qué control poner**

| Dato | Control |
|:---|:---|
| Una opción entre pocas (2 a 5) | Botones de opción |
| Varias a la vez | Casillas de verificación |
| Una entre muchas | Lista desplegable, o buscador si son demasiadas |
| Una fecha | Calendario, con las no disponibles deshabilitadas |
| Filas con varios datos | Grilla o tabla |
| Datos relacionados | Agrupados bajo un título |

**Cómo justificar.** La guía de usabilidad de la cátedra está hecha con *No me hagas pensar*, de Steve Krug. Estas son las ideas que más sirven:

| Recomendación de la guía | Cómo se ve en tu página |
|:---|:---|
| 1. Clara y obvia, sin que haya que descifrarla | Títulos y botones que dicen lo que hacen: «Elegir menú», no «Continuar» |
| 2. La gente hojea, no lee | Lo importante arriba, frases cortas |
| 3. Jerarquía visual, convenciones, zonas definidas, poco ruido | Logo arriba a la izquierda, un solo botón principal, bloques separados |
| 4. Importa la claridad de cada clic, no la cantidad | Opciones sin ambigüedad |
| 5. Omitir palabras innecesarias | Sin discurso de bienvenida ni instrucciones largas |
| 6. Navegación coherente | Mismo menú en todas las páginas, sección actual marcada, «Ayuda» y «Salir» |
| 10. Usable en pantallas chicas | Una columna en el celular |
| 11. Confianza | No esconder precios ni pedir datos de más |
| 12. Accesibilidad | El estado se entiende sin depender del color |

Las trece, con su explicación, están en [Interfaces web](../teoria/2.3-web-y-ux.md#las-trece-recomendaciones-de-la-catedra). Sumá las [reglas de Shneiderman y los componentes de Nielsen](../teoria/2.2-interfaces-graficas.md) si te las acordás.

**Diagrama de navegación.** La cátedra lo hace con notación de actividades: las pantallas son nodos y las transiciones llevan `[condición] / acción`. No lo piden en los finales; si te sobra tiempo, suma.

**Si piden un informe** en vez de una página, van dos cosas: el diseño impreso y su diagrama de Warnier. Los dos están resueltos en [Repuestos de motos](repuestos-de-motos.md#3-informe-de-demanda), y cómo hacerlos, en la [guía 1](../guias/1-entradas-y-salidas.md).

## 3. La máquina de estados

En octubre de 2026 valió **18 puntos**, tanto como la secuencia. El enunciado te da los estados: son los adjetivos que pone entre comillas o repite, como *disponible*, *reservada* o *vencida*.

1. **Elegí el objeto que te piden**, y solo ese. Si piden la reserva, los estados de la bicicleta no van.
2. **Anotá los estados** y, al lado de cada uno, qué lo hace entrar y qué lo hace salir.
3. **Cada flecha lleva su evento**: `evento [guarda] / efecto`. Los plazos van con `after(10 min)`.
4. **Poné el inicial y el final.** Si dos estados terminan igual, comparten el final.
5. **Buscá los que tienen algo adentro**: un estado compuesto te ahorra flechas repetidas.

**Control antes de seguir**

- Cada estado tiene entrada y salida, o es final.
- Ninguna flecha quedó sin evento, salvo las de finalización.
- Los nombres son los mismos que en la enumeración o la clase *Estado* de tu diagrama de clases.
- Lo que hace pasar de un estado a otro es una **operación** de esa clase.

Para practicar: [Bicicletas](bicicletas.md), las siete de la [guía 6](../guias/6-estados.md) y las de [Solicitudes de compra](compras-2p.md), [Off-Side](off-side-2p.md) y [Pinturas](pinturas.md). La teoría está en [Máquina de estados](../teoria/3.2c-maquina-de-estados-y-actividades.md).

## Control final: que todo cierre

| Si está en… | Tiene que estar en… |
|:---|:---|
| Un paso del camino estándar | Un grupo de mensajes de la secuencia |
| Un mensaje de la secuencia | Una operación de la clase que lo recibe |
| Una colaboración de una CRC | Una asociación del diagrama de clases, o una dependencia si es de paso |
| Una responsabilidad de «hacer» | Una operación de esa clase |
| Una línea de vida | Una clase del diagrama |
| El caso de uso descripto | El diagrama de casos de uso, con el **mismo nombre** |
| Un estado de la máquina | Un valor de la enumeración o de la clase *Estado* |

## Los errores más caros

1. La secuencia llama a operaciones que no están en el diagrama de clases.
2. El actor le habla directo a una entidad.
3. El objeto nuevo se crea y nadie lo guarda.
4. Se filtra una lista «por arte de magia», sin `loop`.
5. El camino estándar dice «hace clic en el botón».
6. Los dos alternativos son «datos mal cargados».
7. Falta la clase principal o falta la cardinalidad en uno de los extremos.
8. La página está linda, pero no tiene ni una justificación.

> [!TIP] Te lo pueden preguntar en el oral
> «Relacioná el PUDS con lo que hacés en el examen práctico» ya salió. La respuesta está en [Proceso unificado](../teoria/5.1-proceso-unificado.md): el caso de uso guía todo, la realización es **análisis y diseño**, y la secuencia más el diagrama de clases son el modelo de diseño.

*Fuentes: Larman c. 6 (pruebas para casos de uso); guías de trabajos prácticos 1 a 4 y guía 5, «Realización de casos de uso» (2026); diapositivas «Realización de CU», con los acuerdos de la cátedra; «Reeplanteo del profesor» de CliLab (2020), de la carpeta «Material para final»; consigna del TPI 2 (2026); los doce finales prácticos, de 2014 a 2026.*
