---
title: "Qué descuenta la cátedra"
subtitle: "Correcciones reales de finales y parciales"
---

> [!IMPORTANT] Diez cosas que bajan la nota
> 1. Falta la **entidad financiera** que autoriza el pago.
> 2. Una **entidad** le da órdenes al **control**.
> 3. Un objeto o un dato **aparece de la nada**: nadie lo pidió ni lo devolvió.
> 4. Se cobra, pero no se **registra el pago**.
> 5. Un atributo con valores fijos (estado, tipo, categoría) que no es una **clase**.
> 6. Herencia donde las hijas **no agregan nada**.
> 7. Clases en **plural** o asociaciones **sin nombre**.
> 8. Un error sin **mensaje** para la persona, o un `alt` con un solo camino.
> 9. Caminos alternativos **sin título** o sin describir.
> 10. Tarjetas CRC con **una sola responsabilidad** o sin el colaborador evidente.

Lo que está entre comillas son observaciones **literales** de exámenes corregidos entre 2020 y 2023. La columna «Qué hacer» es propia. Las *pautas* salen de un resumen de estudiantes que cursaron con Gaona. Lo más nuevo es lo que se corrigió [en clase](que-descuentan.md#lo-que-corrigen-en-clase) en 2024.

## Casos de uso

| Observación | Qué hacer |
|:---|:---|
| «¿Y la entidad bancaria?» «¿Pago?» | Si hay tarjeta o transferencia, va un actor **Entidad financiera** con su caso de uso *Autorizar pago* |
| «Faltan varios CU» | Recorrer el enunciado **verbo por verbo**. No olvidar a quien carga los datos: el administrador |
| «¿Baja impagos?» | Lo que ocurre por fecha también es un caso de uso. Lo inicia el actor **Tiempo** |
| «Mejorar la redacción y ser más claro definiendo el CU» | El nombre dice **qué se logra**, en infinitivo: *Solicitar cita*, no *Completar formulario* |
| «Hay dos CU con el mismo nombre» | Dejar **uno** y que los dos actores apunten a él |
| `«include»` y `«extend»` mal usados | *Include*: se ejecuta **siempre**. *Extend*: solo **a veces**, y la flecha va hacia el caso base |
| *Pauta:* autenticarse lo inicia el **Internauta** | Todavía no se sabe quién es. Recién después de entrar es Cliente |

## Descripción del caso de uso

| Observación | Qué hacer |
|:---|:---|
| «Internauta, no cliente» | En *Registrarse*, quien actúa todavía **no tiene cuenta** |
| «Está autenticado: ¿dónde se hace?» | Si es una precondición, ese caso de uso tiene que **estar** en el diagrama |
| «Validación del correo» | Un registro no termina sin **confirmar** el correo |
| «Ingresa todo junto» «Debería separarse los datos para poder validar los que son particulares» | Un paso por **grupo** de datos, no uno por campo ni todo en uno. Lo que hay que verificar se pide primero |
| «Está incompleto», sobre «5.a El cliente selecciona tarjeta de débito. Vuelve al 6» | Contá **qué cambia**. Un alternativo sin pasos propios no dice nada |
| «¿Qué sucede si es un equipo que ya inscribió la persona?» | El primer alternativo que hay que pensar es el **duplicado** |
| Alternativos sin título o sin describir | Cada uno lleva **título**, el paso en el que se abre y a dónde vuelve |
| «¿De vuelta debería ingresar todo?» (2023) | El alternativo volvía a un paso que obligaba a cargar todo otra vez. Volvé al paso **justo** |
| «Fin del CU» (2023) | Lo agregó la cátedra abajo del último paso. El camino estándar tiene que decir dónde **termina** |

## Tarjetas CRC

- «¿Qué clase?»: la tarjeta seguía en otra hoja, sin el nombre arriba. Hacé cada una **entera**, con nombre y propósito.
- Pocas responsabilidades, marcado con «+?». Poné **qué sabe** y **qué hace**: de tres a cinco.
- Faltaba un colaborador evidente. En una tarjeta de *Inscripción* a un torneo, el **Equipo** tiene que estar.
- No van **ni el control ni la interfaz**: el enunciado pide clases del dominio.
- «Otorga suscripciones a clientes: **no es responsabilidad de la clase**.» Era la tarjeta de *Músculo*, la clase principal: **conoce** las suscripciones, pero otorgarlas es el caso de uso entero.
- «¿Visualizar su progreso?», en la tarjeta de *Cliente*. Eso lo hace la **persona**. La clase *conoce* su progreso.

## Diagrama de clases

| Observación | Qué hacer |
|:---|:---|
| «Si se coloca TipoEstado, debe ser una clase y debería estar» | Lo que tiene **valores fijos** es una clase o una enumeración, y se **dibuja** |
| «Si tienen los mismos miembros, ¿por qué hace herencia?» | Heredar solo si la hija **agrega o redefine** algo. Si no, alcanza con una clase *Tipo* |
| «Falta la clase Pago» | El pago tiene fecha, monto, estado y número de transacción: es una clase |
| «Una FP puede estar en varios pagos; FP debería estar vinculada con Músculo» | La **forma de pago** ya existe antes de pagar. La clase raíz tiene la lista y el pago apunta a una |
| «Suscripción debe estar vinculada con Músculo» | Todo lo que el sistema **busca** cuelga de la clase raíz |
| «Los nombres de las clases debiesen ir en Singular, no Plural» | `Equipo`, no `Equipos`. El plural lo dice la multiplicidad |
| «Faltan algunos nombres de relaciones» | Nombre o rol en **cada** asociación |
| «En el diagrama tienen precedencia las asociaciones» | Si hay una línea hacia `Jugador`, no se repite como atributo |
| «¿De qué tipo es unaTransaccion?» «¿Parámetros?» | Tipo en los atributos, en los **parámetros** y en lo que se devuelve |
| «Faltaría indicar fecha de suscripción, o una clase intermedia» | Un dato que es de la **relación** pide una clase en el medio |
| «Deberían corresponderse los nombres con la realización de CU que se está desarrollando» | `CTRL_ContratarSuscripción` si el caso es *Contratar suscripción* |
| «¿Quién es el responsable?» | Cada operación, en la clase que tiene los **datos** para cumplirla |
| `idCliente`, `idSuscripcion`, `estado` y `formaPago` «no deben ir» | Si hay una línea hacia esa clase, el dato **ya está**. Los `id` de otra clase son de base de datos |
| «Vincular a la rutina», sobre *Progreso* | Lo que se registra **sobre** algo tiene que apuntar a ese algo |

## Secuencia

Es donde más se pierde, y hasta 2023 fue el punto que más valía.

| Observación | Qué hacer |
|:---|:---|
| «No se puede hacer esto. El que sabe cómo contratar es control. Una clase entidad no puede dirigir a control» | Los mensajes van **del control a las entidades**. Una entidad puede hablarle a otra, nunca al control |
| «¿De dónde obtiene esto?» «Debe enviar mensaje para obtenerlo» | Antes de usar un objeto, una flecha que lo **pide** y otra que lo **devuelve** |
| «¿Cómo sabe que este es el cliente?» | Se obtiene de la **sesión** o se busca por su identificador |
| «¿Devuelve una respuesta a un objeto que no lo invocó?» | La respuesta vuelve **a quien llamó** |
| «Es SuscripciónCliente. ¿Dónde está la colección?» | Para buscar entre muchos se necesita la **colección**, con su propia línea de vida |
| «Cuando se envía un mensaje a las colecciones por convención son tres: get, add y rem» | No inventar `buscar()` ni `agregarCita()` sobre una lista |
| «La vida del método este debería durar hasta que se termine la contratación» | La **activación** del control abarca todo lo que él dispara |
| «Falta registrar Pago» | Crear el `Pago`, cargarle transacción y fecha, y **agregarlo** |
| «¿Para qué se obtienen los clientes?» «¿Dónde se solicita?» | Ni pedir lo que no se usa, ni usar lo que no se pidió |
| «Primero, te conviene buscar el Equipo, ya que si el equipo no existe, se debería de cortar todo flujo, y luego buscar el jugador» | Validar **de lo general a lo particular** |
| «Lo activo debería buscarse desde la suscripción» | El filtro lo resuelve **quien tiene el dato** (Experto) |
| «¿Cómo pasa el control hasta aquí?» | Un objeto solo manda mensajes si **antes recibió uno**. Seguí la activación con el dedo |
| Falta el `break` | Después de verificar, algo tiene que [cortar el flujo](../practico/guia.md#si-lo-que-buscas-puede-no-estar) |

Dos pautas más:

- Poné el `alt` aunque no desarrolles el otro camino: muestra que lo viste.
- Si algo falla, mostrá el **mensaje** que recibe la persona.

## Pantallas, informes y navegación

| Observación | Qué hacer |
|:---|:---|
| «Debería poder diferenciarse lo que es un botón de un cuadro de texto» | Botones con relleno y verbo; campos con rótulo arriba |
| *Volver* llevaba al nodo final | En el mapa de navegación, *Volver* regresa a una **pantalla** |
| «¿Qué muestra de los salones?» | Una nota con los **datos** que se ven y de dónde salen |
| «Falta el corte por grupo» | Si el listado agrupa, el corte se ve en el **impreso** y en el **Warnier** |
| «¿Dimensiones?» | Aclarar tamaño y **orientación** de la hoja |
| «Cohesión: ¿por qué?» | Si piden justificar, la justificación **vale puntos** |

## Cuánto se perdió en cada punto

Puntajes reales, para ver dónde se va la nota.

> [!WARNING] El punto que no entregás es el que más caro sale
> El final de [abril de 2023](../practico/repuestos-de-motos.md#que-le-corrigieron-a-una-entrega-real) que se conserva tiene **28 de 30** en casos de uso y descripción, y está **desaprobado con 40**: no entregó las clases (25) ni el informe (15). Repartí el tiempo antes de empezar y dejá algo escrito en todos.

| Examen | Punto | Nota | Por qué |
|:---|:---|:---:|:---|
| Final de abril de 2023 | Secuencia | 12 de 30 | Sin el diagrama de clases, no se puede ver si las operaciones existen |
| Segundo parcial 2021 | Secuencia | 15 de 28 | Clientes que no se usan, forma de pago que nadie pide, pago sin registrar |
| Primer parcial 2021 | Secuencia | 17 de 35 | Buscaba lo activo donde no estaba y no lo agregaba al usuario |
| Primer parcial 2021, otra entrega | Secuencia | 25 de 35 | Un objeto que nadie llamó mandaba mensajes, y faltaba el `break`. Sacó 78 en total: **un 7** |
| Segundo parcial 2021, tres entregas | Secuencia | 15, 15 y 11 de 28 | «Incompleto». Sacaron 67, 64 y 64 |
| Primer parcial 2020 | Secuencia | 32 de 40 | Control en el objeto equivocado |
| Segundo parcial 2020, dos entregas | Secuencia | 3 y 0 de 24 | Una tenía un objeto «Sistema» que hacía todo. La otra no la entregó. Sacaron 52 y 42 |
| Segundo parcial 2021 | Clases | 4 de 8 | Sin `Pago`, sin nombres de asociación, control mal nombrado |
| Primer parcial 2021 | Clases | 28 de 35 | Categoría y video sin clase, falta la fecha de suscripción |
| Primer parcial 2020 | Clases | 27 de 30 | Parámetros sin tipo |
| Segundo parcial 2020, dos entregas | Clases | 13 y 15 de 22 | Atributos sin tipo. A una le faltaba *Inscripción* |
| Segundo parcial 2021 | Describir *Registrarse* | 3 de 8 | Actor equivocado y correo sin validar |
| Segundo parcial 2021, tres entregas | Métodos con sus signaturas | 2 y 3 de 8 | «Get y set para todos» no alcanza: van los que **usa la secuencia**, con parámetros y tipos |
| Primer parcial 2021 | Casos de uso | 10 de 15 | «Usuario» en vez de «alumno», falta *Realizar rutina* y no se sabe qué hace el instructor |
| Primer parcial 2021 | Pantallas | 8, 12 y 13 de 15 | Botones que parecen campos, navegación a medias |
| Primer parcial 2020 | Informe impreso | 25 de 30 | Sin corte por grupo, sin medidas |

La **secuencia** es la que más descuenta, casi siempre por lo mismo: algo se usa sin que nadie lo haya buscado. En las dos entregas de 2020, con ella completa el total pasaba los 60 puntos: **no la dejes para el final**.

## Lo que corrigen en clase

### En 2024: préstamo y devolución de libros

En una clase la cátedra corrigió *Registrar préstamo* y *Registrar devolución* de punta a punta. Es el mismo caso que [BiblioUTN](../practico/biblioutn.md), y lo que se marcó vale para cualquier enunciado:

| Lo que habían hecho | La corrección |
|:---|:---|
| Precondición: «existe un pedido realizado» | Va solo lo que el sistema **tiene registrado**. Si nadie cargó ese pedido, no es una precondición |
| `Cliente` | En una biblioteca hay **socios**: usá los nombres del dominio |
| Una CRC con un colaborador que ninguna responsabilidad nombra | Si está a la derecha, tiene que hacer falta para algo de la izquierda |
| `Libro` con un `stock` | No dice **cuál** se prestó, ni si es el mismo que devuelven. Falta `Ejemplar`, con su identificador, su estado y su ubicación. El ISBN es del libro |
| `Ejemplar` que hereda de `Libro` | No es un tipo de libro: es una **composición** |
| `buscarLibro()` a la interfaz | La interfaz pide datos: `solicitarNombreLibro()`. **Buscar** es del controlador hacia adentro |
| `setPrestamo(…)` al sistema | Al sistema se le pide algo con nombre propio: `agregarPrestamo(…)`. `create`, `set` y `add` van directo a la clase **dueña** del dato |
| El préstamo se crea sin decir de quién es | Al crearlo se le pasan el **socio** y el **ejemplar**, y se agrega a la lista |
| `Socio.solicitarPrestamo()` | Confunde al **actor** con la **clase**. Un método es algo que esa clase sabe hacer |
| `prestamo.getDniCliente()` | El préstamo tiene una **asociación** con el socio: `getSocio()`, y a él se le pide el DNI |
| Se compara la fecha de vencimiento sin haber buscado el préstamo | Primero se obtiene el objeto y después se le pregunta |
| Una sanción por atraso y otra por daño, en el mismo atributo | La segunda **pisa** a la primera. Son dos sanciones |
| La instancia nueva se destruye al final | Se agregó a la lista: **persiste**. Lo auxiliar es solo la lista que se arma para filtrar |

Y tres reglas que repitieron:

- **«¿Todos los métodos de la secuencia tienen que estar en el diagrama de clases?» Sí.**
- **Entre actores no se modela nada.** Quien origina la interacción es el actor que usa el sistema: el bibliotecario, no el socio que está en el mostrador.
- **La confirmación hace todo el camino**: de la entidad al controlador, a la interfaz y al actor.

### En 2024: un sistema de turnos

- Un `break` necesita un **mensaje** adentro. «Yo sé que sale del loop, pero tenés que indicarlo»: se dibuja qué se devuelve o qué se avisa.
- El marco del `loop` tiene que **abarcar** la línea de vida de la lista que recorre.
- El turno nuevo se une a la **disponibilidad** que ocupa y al **cliente** que lo toma. Crearlo no alcanza.
- Para que la persona elija de una lista, la interfaz tiene que mostrar **algún dato** de cada elemento.
- En «ingresa los datos para modificar», aclará abajo **cuáles** se pueden modificar.

### En 2021: después del parcial

- El error más común fue **un actor que falta**.
- Dos actores con el **mismo rol** en un caso de uso son uno solo, o hay una generalización. Comparten un caso de uso cuando uno es secundario: el cliente y la entidad financiera en *Comprar*.
- Los alternativos son los **propios** de ese caso de uso. «Venció la sesión» le puede pasar a cualquiera.
- La precondición no lleva **obviedades**, como que el cajero tenga electricidad.
- Cuidado con preguntar el **estado** de algo que nunca se obtuvo.
- Pedirle algo a un **sistema externo** y recibir la respuesta son dos pasos, y si no contesta hay un alternativo. La corrección completa está en [Sacar turno](../guias/4-casos-de-uso.md#ejercicio-3-sacar-turno), que es un escenario de final.
- **Un cálculo no es un caso de uso.** *Calcular estadísticas* no tiene interacción con nadie: es un paso. Un caso de uso tiene al menos dos o tres.
- **Todo `«include»` lleva su `ref`** en la secuencia, y su propia descripción. Al revés no: un `ref` puede estar solo para achicar el dibujo.
- **Primero se verifica y después se crea.** En una transferencia, crear el objeto antes de comparar las cuentas y el saldo obliga a deshacerlo.
- Los atributos son **privados** y las operaciones, **públicas**. Al revés lo marcan.
- Para devolver un libro, buscar en la lista de **todos** los préstamos es dar una vuelta. Es más corto si el `Ejemplar` conoce su **préstamo actual**; a cambio, ese enlace se crea al prestar y se borra al devolver.
- Tener una lista «total» de algo que cambia, como las estadísticas de cada materia, obliga a decir **quién la calcula y cuándo**.
- La pantalla «no es un punto de regalo: cualquier detalle lo descontamos».
- Entre dos secuencias correctas, la **más corta** es mejor.

### Antes: 2015 y 2020

Son devoluciones sobre los ejercicios de las guías. Cada una está explicada en su lugar:

| Tema | Lo que más se marcó | Dónde está |
|:---|:---|:---|
| Casos de uso | Nombres del dominio, *Consultar* que falta, préstamo y devolución separados | [Guía 4](../guias/4-casos-de-uso.md#ejercicio-4-biblioteca-y-cajero-automatico) |
| Secuencia | Selector entre corchetes, `ref` que toque todas las líneas de vida que usa | [Guía 3](../guias/3-secuencias.md) |
| Estados | Estado compuesto, inicial y final siempre, guarda con su evento | [Guía 6](../guias/6-estados.md) |
| Patrones | **Una** sola fachada, sin actores en el diagrama de clases, nada de más | [Guía 7](../guias/7-patrones.md) |

Y estas, sobre las clases y las tarjetas de la biblioteca:

- **El propósito tiene que agregar algo.** «LIBRO: representa un libro» no dice nada. Lo aceptado fue: «descripción de un **título** disponible, con al menos un ejemplar en la biblioteca». Y EJEMPLAR: «representa una **copia física** de un libro»; es quien conoce su estado.
- **Cuántas copias hay no es un atributo del ejemplar.** Un ejemplar es **uno**. La cantidad se cuenta en la relación.
- **El autor es una clase**, no un `string`: un libro puede tener varios, y se busca por autor.
- **El socio está dos veces**: como **actor**, porque usa el sistema, y como **clase**, porque el sistema guarda sus datos.
- **Una secuencia sin interfaz ni control se hace de nuevo.** Y toda descripción nombra al **actor que la inicia**.
- **«Gestionar» se abre.** En el diagrama de casos de uso alcanza con *Gestionar pacientes*. En la tarjeta CRC hay que decir dar de alta, dar de baja y modificar, y también **consultar** si de ahí sale un dato.
- **Quien valida es el objeto, no la lista.** Se saca cada paciente de la lista y se le pregunta `validar(dni): boolean`. Esa operación va en `Paciente`.
- **El que buscaste y el que creás son dos instancias.** Para registrar un paciente sin repetirlo hay dos líneas de vida: `p: Paciente`, el que salió de la lista, y `nuevo: Paciente`, el que nace si no estaba.

De entradas y salidas, sobre informes, Warnier y mapas de navegación:

- El informe lleva un **título claro**, la **fecha de emisión** y las medidas. En una etiqueta son **alto y ancho**, no largo: es de dos dimensiones. Si la hoja es A4, no hace falta explicarla.
- En el **Warnier** va solo lo que **se repite o cambia**. Lo que aparece una vez no necesita su propio cuerpo.
- En el mapa de navegación, **una flecha por sentido**, no una de dos puntas. El menú que está siempre visible no es una pantalla: la pantalla es la **principal**, con su menú. El evento se escribe con punto: `Menú.Materias dictadas`.
- Al analizar una interfaz, hacelo **pantalla por pantalla**. Los comentarios generales gustaron menos.

## Repaso antes de entregar

- [ ] Está la entidad financiera, el administrador y el actor **Tiempo**, si hacen falta.
- [ ] Todo caso de uso que aparece en una precondición está en el diagrama.
- [ ] Cada alternativo tiene título, paso de origen y paso de regreso.
- [ ] Las tres CRC son del **dominio** y tienen entre tres y cinco responsabilidades.
- [ ] Ninguna clase en plural. Todas las asociaciones con nombre y multiplicidad.
- [ ] Lo que tiene valores fijos es una clase o una enumeración.
- [ ] En la secuencia, cada objeto **fue pedido** antes de usarse.
- [ ] Ninguna entidad le manda mensajes al control.
- [ ] Los nombres de la secuencia **existen** en el diagrama de clases, con los mismos parámetros.
- [ ] Hay un `alt` donde algo puede fallar, con el mensaje a la persona.
- [ ] La máquina de estados es de **una** clase, con inicial, final y un evento en cada flecha.
- [ ] La pantalla tiene título, rótulos, botón principal y un mensaje de error de ejemplo.
- [ ] Hay **algo** escrito en cada punto que vale puntos.
- [ ] El propósito de cada CRC dice algo que el nombre de la clase no decía.

*Fuentes: finales de noviembre de 2021 (Glam Eventos) y de abril de 2023 (repuestos de motos), primer y segundo parcial de 2020 (Off-Side) y de 2021 (Músculo) con correcciones de la cátedra; clases grabadas del 16 y el 23 de junio, del 11 y el 25 de agosto y del 1 de septiembre de 2021, y del 12 de junio y del 21 de agosto de 2024; anotaciones de las clases de abril, agosto y septiembre de 2020, y pautas del resumen de estudiantes, de la carpeta «Material para final» que comparten los estudiantes.*
