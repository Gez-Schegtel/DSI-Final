---
title: "Guías anteriores: ejercicios que ya no están"
corto: "Ejercicios de años anteriores"
subtitle: "Informes, pantallas, clases y estados de las guías de 2015 a 2025"
---

> [!IMPORTANT] Cómo usarla
> - Son los ejercicios que salieron de las guías entre 2015 y 2025. Los temas **siguen** en el programa 2026: es práctica extra.
> - Hacé primero las [guías de 2026](1-entradas-y-salidas.md). Volvé acá si un tema no te cerró.
> - Las resoluciones son **propias**. Lo que se corrigió en clase está aclarado.

| Si te cuesta… | Hacé |
|:---|:---|
| Distinguir lo constante de lo variable | El **10** |
| Los seis objetivos de una salida | El **15** |
| El informe con Warnier | El **1**, el **3** y el **10** |
| Las pantallas y la navegación | El **2**, el **4** y el **11** |
| Los criterios de usabilidad | El **12** |
| Elegir entre clase abstracta, atributo y multiplicidad | El **6** |
| Reconocer un Composite, y explicar Liskov con un ejemplo | El **13** |
| Separar una cosa de las veces que ocurre | El **14** |
| Las máquinas de estado | El **8** y el **9** |

## Ejercicio 1. Cartas a clientes morosos

Un usuario precisa enviar a los clientes morosos cartas de reclamos, donde conste exclusivamente su condición de cuenta regular sin detalles de la misma, para facilitar la tarea necesita que se confeccionen etiquetas autoadhesivas donde conste:

1. Nº de cliente
2. Nombre y Apellido
3. Domicilio (incluyendo localidad, código postal y provincia)

Necesita también disponer de un listado de control donde se resuma ordenado según localidad y dirección las cartas que se envían, el total de las mismas por localidad y general.

Plantee la estructura jerárquica de la salida impresa.

### Resolución

Son **tres** salidas, y cada una es para alguien distinto: la carta es para el cliente, la etiqueta para el correo y el listado para quien controla el envío.

**La carta** dice que la cuenta tiene un saldo por regularizar y cómo comunicarse. **Sin montos ni facturas**: es la única condición que puso el usuario.

**La etiqueta** va en el orden que lee el cartero. No lleva título ni rótulos de más.

![Etiqueta autoadhesiva con número de cliente, nombre y domicilio](../../assets/diagramas/gx-etiqueta.svg)

**El listado de control**

![Layout del control de envíos, con corte de control por localidad](../../assets/diagramas/gx-envios.svg)

![Diagrama de Warnier del control de envíos](../../assets/diagramas/gx-envios-warnier.svg)

Lo que se corrigió en clase:

- **El número y el nombre del cliente no van** en el listado: no los piden. Piden localidad, dirección y totales.
- El número de **página** va arriba y la **fecha**, abajo.
- «Ordenado según localidad» y «total por localidad» es un **corte de control**. El código postal va en la cabecera del corte, porque es de la localidad.

La columna «Cartas» existe porque en una misma dirección pueden vivir dos clientes.

## Ejercicio 2. Consultas de la cuenta corriente

Para el sistema de Cuenta Corriente, para el cual diseñaron las etiquetas y el listado de cartas enviadas a clientes morosos, ahora deberá diseñar las pantallas que crea convenientes para brindar la siguiente información en línea:

- Lista de clientes con posibilidad de seleccionar el orden (código de cliente, apellido o zona geográfica).
- Lista de clientes en la cual se muestre el saldo de la cuenta de cada uno.
- Datos personales del cliente.
- Detalle de la composición del saldo de un cliente. (Nº de factura, monto, pagado o no)

En el diseño deberá tener en cuenta la posibilidad de navegar por las distintas pantallas a efectos de obtener la información deseada por el usuario.

Confeccione el diagrama de estados que represente la navegación entre pantallas.

### Resolución

**Cuatro pedidos, dos pantallas.** Las dos listas son la misma, con el saldo como una columna más. Y los datos del cliente con su saldo se miran juntos.

![Pantalla de clientes con su saldo y pantalla de la cuenta de un cliente](../../assets/diagramas/gx-cuenta.svg)

| Decisión | Por qué |
|:---|:---|
| El orden se elige **en** la lista | Con una pantalla previa para elegirlo habría que volver atrás cada vez |
| El detalle abre con las **impagas** | Son las que componen el saldo. Las pagadas están a un clic |
| El saldo se ve en las dos pantallas | Es lo que la persona vino a buscar |

![Diagrama de navegación de la cuenta corriente](../../assets/diagramas/gx-cuenta-nav.svg)

**Cada pantalla es un estado** y cada clic que cambia de pantalla, una transición. Ordenar y filtrar **no** cambian de pantalla: son transiciones **internas**.

## Ejercicio 3. Estacionamiento medido

En la ciudad se utiliza el Estacionamiento Medido Inteligente, que funciona de la siguiente manera:

1. La ciudad está dividida en zonas: A, B y C; las cuales a su vez están compuestas por lo que se denomina número de posta, que están representadas por las cuadras que componen la zona. Así un auto puede estacionar en la zona A, Nº de posta 12.
2. En las esquinas de las cuadras se encuentran los operadores EMI, los cuales cuentan con una aplicación en su celular; donde puede: realizar cargas de crédito, iniciar y finalizar un estacionamiento. El crédito también puede ser cargado en comercios habilitados, caja municipal o desde el celular a través de una aplicación que se puede bajar desde la página de la municipalidad.
3. Cuando una persona estaciona su automóvil debe tener crédito o cargar nuevo crédito, la base es de $ 3. El operador EMI solicita la patente del automóvil y carga crédito si fuese necesario e inicia la hora de estacionamiento.

Con la información del funcionamiento del Estacionamiento Medido Inteligente diseñar las siguientes salidas:

1. El comprobante de compra de crédito en un comercio adherido, teniendo en cuenta que debe contener como mínimo la patente, el importe y los datos del comercio.
2. El comprobante de inicio de estacionamiento informado a un operador EMI.
3. Las pantallas del operador EMI donde el mismo podrá: autenticarse, cargar crédito, iniciar y finalizar horario de estacionamiento.
4. Se requiere un ranking de los 10 usuarios que más crédito han cargado, ya que al finalizar el mes se les beneficiará con un bonus para su estacionamiento.
5. Realizar un informe mensual con los montos recaudados por punto de carga: Comercios Adheridos (se debe incluir como mínimo nombre del Comercio, dirección, número de comercio asignado por la municipalidad), Caja Municipal (Número identificador de la caja municipal, dirección) y Operadores EMI (Ubicación).

La guía agregaba preguntas frecuentes de la página municipal. Lo que hace falta de ahí:

- La hora vale $ 3, y cada media hora más hasta completar dos horas, $ 1,50. Dos horas es el máximo en un mismo lugar.
- El crédito se carga a una **patente**, no vence y no se pasa a otro auto.
- La carga, el alta y la baja se pueden hacer en lugares distintos.
- Si nadie da la baja, se da sola a las dos horas o al terminar el horario (12:30 y 20:30; sábados, 13:00).

### Resolución

| Salida | Qué lleva | Lo que se suele olvidar |
|:---|:---|:---|
| **1.** Compra de crédito | Nombre, dirección y número del comercio; fecha y hora; patente; importe | El **crédito total** que quedó y un número de comprobante para reclamar |
| **2.** Inicio de estacionamiento | Patente, zona, posta, hora de inicio y operador | **Hasta qué hora** le alcanza el crédito. Es lo que la persona necesita saber |
| **4.** Ranking del mes | Puesto, patente y total cargado, de mayor a menor | Son **patentes**, no personas: el crédito es del auto. Y el mes, en el título |

**3. Las pantallas del operador**

![Ingreso, búsqueda por patente, finalizar estacionamiento y cargar crédito en el celular](../../assets/diagramas/gx-emi.svg)

- Todo empieza por la **patente**. Con eso el sistema ya sabe el crédito y si está estacionado, y muestra **una** opción: iniciar o finalizar.
- La zona y la posta están fijas arriba. El operador no las escribe en cada auto.
- El importe se repite en el botón, «Cargar $ 6,00»: es plata, y está parado en la calle.

**5. El informe mensual**

![Layout de la recaudación mensual, con tres secciones](../../assets/diagramas/gx-recaudacion.svg)

![Diagrama de Warnier de la recaudación mensual](../../assets/diagramas/gx-recaudacion-warnier.svg)

> [!TIP] No es un corte de control
> En un corte, el mismo bloque se **repite** con distinto valor: «Localidad (l veces)». Acá los tres bloques tienen **columnas distintas**. Son tres secciones, y cada una va **1 vez**.

## Ejercicio 4. La firma de abogados

Una firma de abogados dedicada a la Administración de propiedades desea tener un sistema de información para facilitar la gestión de la información de sus clientes, es decir de las distintas comunidades de vecinos que administra.

La firma tiene varios abogados y cada uno de ellos ejerce de administrador de una o más comunidades de vecinos por lo que cobra a cada una de ellas honorarios anuales.

Una comunidad de vecinos es gestionada por un único administrador (Nombre, DNI y N° de colegiado). Las funciones de un administrador, sobre las que en este caso interesa guardar información consisten en llevar la contabilidad de la comunidad, gestionando los recibos que pagan los vecinos mensualmente, así como los pagos a las distintas compañías que proporcionan algún servicio a la comunidad (limpieza, ascensores, seguridad, luz, etc.)

De las empresas que tienen contratadas las distintas comunidades se guardan su nombre, CUIT, dirección, teléfono y una persona de contacto.

De cada comunidad de vecinos gestionada por la firma de abogados interesa almacenar un código identificador, su nombre, calle, código postal y población. Cada comunidad consta de una serie de propiedades que pueden ser de tres tipos (vivienda particular, local comercial y oficina). Cada propiedad se caracteriza por un número de edificio, planta y letra, un nombre y apellidos del propietario con su dirección completa (que puede ser esta u otra) y un teléfono de contacto con porcentaje de participación en los gastos de la comunidad así como los datos de la cuenta bancaria en la que el propietario desea le domicilie el pago de los recibos.

Si la vivienda es particular se guardará el número de habitaciones de la que dispone; si es un local comercial se almacenará el tipo de comercio que se desarrolla en él y el horario (en caso de que esté en uso); si es una oficina se guardará la actividad a la que se destina.

1. Diseñar la interfaz con el usuario para uso y manipulación de los datos referentes a las propiedades.
2. Diseñar la interfaz con el usuario para uso y manipulación de los datos referentes a los abogados que tienen a cargo comunidades de vecinos, además de la asignación de los mismos.
3. Diseñar las pantallas que crea conveniente para mostrar la siguiente información en línea:

   a. Listado de propiedades que administra la firma discriminada por abogados.

   b. Listado de empresas contratadas por las comunidades, indicando en cada caso la comunidad que lo contrató.

   c. Listado de las propiedades discriminada por tipo de propiedad y abogado que la administra, indicando los totales por tipo y por abogado.

4. Los socios de la firma de abogados, necesitan contar con la siguiente información:

   a. Comparativa de los años 2009-2012 de cantidad de comunidades administradas.

   b. Listado de propiedades, indicando en cada caso tipo de propiedad y datos del propietario.

   c. Listado de empresas contratadas por las comunidades, indicando en cada caso las comunidades de vecinos que hacen uso del mismo.

### Resolución

**1 y 3. Alta de una propiedad, y los listados a y c en una sola pantalla**

![Formulario de propiedad, con campos según el tipo, y cuadro de propiedades por abogado y tipo](../../assets/diagramas/gx-propiedad.svg)

| Decisión | Por qué |
|:---|:---|
| **Un** formulario, y el tipo cambia la parte del medio | Tres formularios casi iguales obligan a elegir antes de empezar |
| El horario aparece solo si el local está **en uso** | Es la condición del enunciado |
| «Es la misma que la de la propiedad» | Evita escribir dos veces lo que el sistema ya sabe |
| **Cuadro de doble entrada** para el 3c, con el detalle al hacer clic | Piden dos totales a la vez. Con dos cortes anidados, el total de cada abogado queda repartido entre los tipos |
| El **a** sale del mismo cuadro | Es la columna «Total» |

**2. Abogados.** Los datos (nombre, DNI, nro. de colegiado) y, abajo, sus comunidades, con «Asignar comunidad». La regla del enunciado se ve en la pantalla: una comunidad tiene **un** administrador. Si la que eligen ya tiene, no es un error, es un cambio: «Torres del Sol la administra Iván Sosa. ¿Pasarla a Laura Díaz?».

**3b y 4c. Son el mismo listado en dos medios.** Una empresa, y adentro las comunidades que la contrataron: corte por **empresa**. En pantalla lleva un buscador. En papel, título, página y fecha.

**4a. La comparativa** son cuatro números. Un gráfico de **columnas** con el valor escrito arriba de cada una y, al lado, la diferencia con el año anterior. A un socio le interesa si crece, no la lista.

## Ejercicio 5. Los repuestos de una empresa de transporte

El usuario de una empresa de transporte necesita para resolver su problema de control de stock de repuestos, los siguientes elementos a ser consultados mediante una terminal de vídeo:

- **a)** Por cada repuesto, identificado por el código de fábrica, necesita conocer: descripción, número de la última factura de fábrica, número, nombre y dirección del último proveedor, número, nombre y dirección de por lo menos cinco proveedores alternativos, precio unitario de la última compra, existencias al cierre del último ejercicio contable; total de unidades ingresadas en este ejercicio, existencia actual, valor de la existencia según último precio de compra.
- **b)** Por cada repuesto necesita conocer el detalle de las veces en que fue utilizado, para ello deberá mostrar: fecha de utilización, chapa patente de la unidad que recibió el repuesto, kilometraje de la unidad, cantidad utilizada, causa de la utilización (rotura, desgaste, vencimiento) correspondiente a un período de tiempo seleccionado por el usuario.
- **c)** Por cada unidad de transporte el usuario desea desplegar los siguientes datos: chapa patente que identifica la unidad, número de motor, número de chasis, fecha de compra y el detalle de todos los repuestos utilizados por la unidad en un período de tiempo previamente elegido por el usuario detallando código, descripción de repuesto utilizado y kilometraje de la unidad.

Además de las salidas solicitadas por pantalla el usuario necesita:

- **d)** listado resumen de existencias del ejercicio donde conste el código de repuesto, descripción, fecha y número de la última factura, precio de la última compra, existencia anterior, total de compras, total de repuestos utilizados, existencia actual y valorización a precio de última compra, de este último valor un total general.
- **e)** Ficha por unidad de transporte de utilización de repuestos con estructura similar a la pantalla de consulta por unidad pero orientada a ser archivada en la carpeta del vehículo.

### Resolución

**Las tres pantallas** salen de dos búsquedas: por código de repuesto (a y b) y por patente (c).

- **a)** Tiene veinte datos. Agrupalos: *Repuesto*, *Última compra*, *Existencias* y *Proveedores alternativos*, este último en una grilla porque son «por lo menos cinco».
- **b)** Es una pestaña de la misma pantalla: ya sabés qué repuesto es. Arriba, el período; abajo, la grilla y el total utilizado.
- **c)** Los datos de la unidad arriba, el período y la grilla. La patente de la **b** es un enlace a esta pantalla, y el código de esta, uno a la **a**.

**d) El resumen de existencias**

![Layout apaisado del resumen de existencias, con diez columnas y total general](../../assets/diagramas/gx-existencias.svg)

- Diez columnas no entran en vertical: la hoja va **apaisada**. Decilo en el diseño.
- No hay corte de control, solo un total general. En el Warnier: *Página (n veces)*, *Repuesto (r veces)* y el total en el pie del informe.
- **Los números se controlan solos:** `Actual = Anterior + Compras – Utilizados` y `Valor = Actual × Último precio`. Por eso van en ese orden.

**e) La ficha para la carpeta** tiene los datos de la **c**, y cambia lo que cambia siempre al pasar de la pantalla al papel: el período va **impreso en el título**, porque después nadie sabe qué filtro se usó. Lleva además número de página y fecha de emisión, y un margen izquierdo más ancho para perforar.

## Ejercicio 6. Un juego de plataformas

WGE es un juego de plataformas 2D en el que el jugador encarna al héroe que debe salvar al universo a través de 10 niveles y posee solo 3 vidas. Cada nivel cuenta con varios tipos de elementos como los enemigos (monstruos, naves y tanques) que pueden moverse de manera autónoma, disparar, chocar, etc. o elementos del escenario con los que no se interactúa y están fijos, aunque pueden tener animaciones.

Construya el diagrama de clases completo, analice que tipos de relaciones puede aplicar en cada caso, use su criterio para completar atributos y métodos más importantes.

### Resolución

![Diagrama de clases del juego WGE](../../assets/diagramas/gx-wge.svg)

| Decisión | Por qué |
|:---|:---|
| `mover()` y `disparar()` están en `Enemigo`, **no** en `Elemento` | Un árbol del fondo no dispara. Si lo heredara vacío, se rompe el principio de [Liskov](../teoria/3.3-solid-y-grasp.md) |
| `Elemento` y `Enemigo` son **abstractas** | No existe «un enemigo» a secas: es monstruo, nave o tanque |
| `actualizar()` se declara en `Elemento` y cada uno la hace a su modo | `Nivel` recorre la lista y llama a `actualizar()`, sin preguntar de qué tipo es. Eso es **polimorfismo** |
| **Composición** entre juego, niveles y elementos | Un nivel no existe sin su juego, ni un enemigo sin su nivel |
| `Heroe` cuelga del **juego**, no del nivel | Es el mismo en los diez, y arrastra las vidas |

> [!TIP] ¿Multiplicidad o atributo?
> **10 niveles** es una multiplicidad: cada nivel es un objeto con sus cosas. **3 vidas** es un atributo con valor inicial, `vidas: int = 3`: una vida no tiene nada propio, solo se cuenta.

## Ejercicio 7. Préstamo y devolución en la biblioteca

Considere el ejercicio 4 de la guía anterior ([biblioteca](4-casos-de-uso.md#ejercicio-4-biblioteca-y-cajero-automatico)), haga la realización de los casos de uso vinculados a préstamo y devolución de libros.

### Resolución

En 2026 este ejercicio creció y pasó a ser [BiblioUTN](../practico/biblioutn.md). Ahí están completos los dos, con descripción, tarjetas CRC, clases, secuencia y código: [registrar préstamo](../practico/biblioutn.md#ejercicio-2-registrar-prestamo) y [registrar devolución](../practico/biblioutn.md#ejercicio-3-registrar-devolucion).

Con el enunciado viejo te sobran las sanciones, las renovaciones y la lista de espera. Lo demás es igual: `UIRegistrarPrestamo`, `CTRLRegistrarPrestamo`, `Biblioteca`, `Prestamo`, `Ejemplar` y `Libro`.

La trampa es la misma: se presta un **ejemplar**, no un libro.

## Ejercicio 8. El ascensor, con memoria

Es la segunda variante de [el ascensor](6-estados.md#ejercicio-2-el-ascensor):

Desarrollar un modelo de ciclo de vida para un objeto ascensor. El ascensor puede encontrarse detenido, subiendo, o bajando. Los eventos que puede recibir el ascensor son: solicitud de ir a un piso determinado; se ha alcanzado un piso.

El ascensor puede memorizar hasta cinco solicitudes. Considerar que el ascensor fija la prioridad de detenciones no según el orden en que ingresaron las peticiones sino su ubicación.

### Resolución

![Máquina de estados del ascensor que memoriza cinco pedidos](../../assets/diagramas/gx-ascensor-memoria.svg)

- **La memoria es un atributo**, `pedidos`, con lugar para cinco. No son estados nuevos: con cinco pedidos y diez pisos no terminarías nunca.
- `solicitar(p)` ahora se atiende también **andando**: es una transición **interna**, con la guarda `[hay lugar]`. El sexto pedido se descarta.
- **Nadie ordena la lista.** Para en los pedidos a medida que pasa por ellos: eso es priorizar por ubicación.
- **El rombo** decide al parar. Mientras pidan más arriba, sigue subiendo, aunque hayan pedido antes uno de abajo.
- **El sentido no hace falta guardarlo**: ya lo dice el estado en el que está.

## Ejercicio 9. El caminaparedes

El caminaparedes es un ente (objeto) cuyo objetivo es resolver laberintos. Para alcanzar su objetivo el caminaparedes realiza su recorrido siempre pegado a una de las paredes del camino sin despegarse de ella. Cuando llega a una esquina, el caminaparedes puede encontrarse con un vacío en frente o con una pared en frente. En tal caso el caminaparedes debe rotar según corresponda y continuar su camino.

Desarrolle un modelo de estados para un caminaparedes.

### Resolución

![Máquina de estados del caminaparedes, con Avanzando y Rotando](../../assets/diagramas/gx-caminaparedes.svg)

- **Dos esquinas, dos giros opuestos.** Si tiene una pared enfrente, gira hacia el lado libre. Si la pared se le termina, gira hacia ella para no despegarse.
- Son dos **eventos** distintos que llevan al **mismo estado**. Lo que cambia es el **efecto** de la transición, que deja dicho el sentido.
- `avanzar` y `girar` son **actividades** (`do /`): duran. Fijar el sentido es una **acción**: es instantánea.
- La vuelta a *Avanzando* **no tiene evento**. Es una transición de **finalización**: sale sola cuando termina de girar.

También está bien con dos estados, *Girando a la izquierda* y *Girando a la derecha*. En ese caso no hace falta el atributo.

## Ejercicio 10. Tres documentos de la facultad

En los siguientes ejemplos de informes, realiza las siguientes actividades:

1. Identificar información variable y constante.
2. Plantear el diagrama de Warnier.

**Caso A**

![Formulario «Autorización de viáticos y reintegro de pasajes», con varios campos en blanco](../../assets/diagramas/gx-doc-viaticos.svg)

**Caso B**

![Informe «Auditoría trimestral de cuentas», con seis secciones de texto](../../assets/diagramas/gx-doc-auditoria.svg)

**Caso C**

![«Solicitud Nº 398» de suministro, con dos ítems y tres proveedores por ítem](../../assets/diagramas/gx-doc-suministro.svg)

### Resolución

En amarillo, lo **variable**. Todo lo demás es constante, y no aparece en el Warnier.

**Caso A. Autorización de viáticos**

![Autorización de viáticos con los datos variables marcados](../../assets/diagramas/gx-doc-viaticos-variable.svg)

![Diagrama de Warnier de la autorización de viáticos](../../assets/diagramas/gx-doc-viaticos-warnier.svg)

- **Un campo en blanco también es variable.** Lo constante es el rótulo, «Convenio:». El dato falta en esta hoja y puede estar en la siguiente.
- **(0,1 vez)** va en los que pueden faltar. El importe del pasaje, por ejemplo: quien viaja en su auto no saca pasaje.
- **No hay nivel de página.** Es un formulario y entra en una hoja.
- **Las firmas y el «Pase a…»** se completan a mano. Cambian en cada hoja, pero no los imprime el sistema: en el papel va el espacio. Si los ponés en el pie, «(1 vez)», aclaralo.
- **«Las Malvinas son argentinas»** es constante, pero solo por un año: fue la leyenda obligatoria de [2022](https://www.boletinoficial.gob.ar/detalleAviso/primera/256041/20220113). Un texto así no se escribe adentro del programa, se guarda como un parámetro.

**Caso B. Auditoría trimestral**

![Auditoría trimestral con los datos variables marcados](../../assets/diagramas/gx-doc-auditoria-variable.svg)

![Diagrama de Warnier de la auditoría trimestral](../../assets/diagramas/gx-doc-auditoria-warnier.svg)

- **Lo difícil es el texto.** La frase que sale igual en todas las auditorías es constante, aunque lleve un dato en el medio («del ejercicio **2018**»). Lo que se escribe para esta es variable, aunque ocupe cuatro renglones.
- **La opinión es lo más importante del informe.** Parece relleno, y es lo que más cambia.
- **El período y el área salen dos veces**, arriba y en «Resultados». Son el mismo dato, y el diagrama lo muestra en los dos lugares.
- Acá hay **dos** puntos de énfasis y **una** salvedad. En otra auditoría puede haber tres, o ninguna: por eso se repiten.
- «Legal» **no está** en el diagrama. Es todo constante.

**Caso C. Solicitud de suministro**

![Solicitud de suministro con los datos variables marcados](../../assets/diagramas/gx-doc-suministro-variable.svg)

![Diagrama de Warnier de la solicitud de suministro](../../assets/diagramas/gx-doc-suministro-warnier.svg)

- **Una repetición adentro de otra.** Cada ítem tiene **varios** proveedores. Como están en una sola celda, es fácil anotarlos como un dato: «Proveedores (1 vez)».
- **«Página 1 de 1»** avisa que puede haber más de una: va el nivel de página.
- La justificación y la fecha van en el pie **del informe**, no en el de la página. Salen una vez, al final.
- Hay un total por ítem y **no hay total general**. El diagrama cuenta cómo es el informe, no cómo debería ser.

Este formulario es el que reemplaza el sistema del [segundo parcial de 2023](../practico/compras-2p.md).

## Ejercicio 11. SIDEM, estacionar con una aplicación

Es el [ejercicio 3](anteriores.md#ejercicio-3-estacionamiento-medido) puesto al día, de la guía de 2025.

La ciudad de Resistencia tiene una nueva aplicación para autogestionarse el estacionamiento medido “SIDEM”.

La guía mostraba capturas de la página de la municipalidad. Esto es lo que dicen:

- **¿Cómo doy de alta un estacionamiento?** 1. Botón principal de Parking. 2. Ingresar N° de Box a ocupar. 3. Botón Comenzar.
- **¿Cómo finalizo un estacionamiento?** 1. Seleccionar tarjeta en curso. 2. Botón Finalizar.
- **¿Cómo ingreso dinero a mi cuenta?** 1. Botón Cargar Saldo. 2. Seleccionar forma de pago (O bien, localizá un Punto de Venta).
- **Dá de Alta tu Estacionamiento.** Activá tu estacionamiento al instante al detenerte en un box disponible. La app te permite iniciar y finalizar tu sesión sin tener que acercarte a ningún parquímetro. Además, recibí notificaciones en tiempo real para evitar olvidos.
- **Cargá Saldo de Manera Simple.** Agregá crédito a tu cuenta de estacionamiento en pocos pasos desde tu celular. Pagá con billeteras virtuales, tarjetas de crédito/débito o a través de bancos adheridos. También podés operar desde los Puntos de Venta adheridos.
- **Recibí beneficios por ser buen contribuyente.** Accedé a una bonificación en la tarifa del SIDEM si tu dominio está registrado en Resistencia y estás al día con los pagos. La app reconoce tu compromiso y te recompensa automáticamente.

Se pide:

1. Diseñar la aplicación móvil para cubrir las siguientes funciones: Alta de Estacionamiento, Carga de Crédito, Fin de Estacionamiento.
2. Para dar solución a aquellas personas que no poseen la aplicación, existe la posibilidad de cargar crédito, estacionar y finalizar el mismo a través de distintos comercios adheridos. En este caso los comercios tendrán un cliente web que permitirá realizar todas estas funciones. Diseñar las pantallas web correspondientes.
3. Diseñar las siguientes salidas:

   a. Se requiere un listado de las personas que recibieron beneficios por “buen contribuyente” por un período de tiempo determinado.

   b. Realizar un informe mensual con los 10 N° de box que mayor recaudación obtuvieron en dicho mes.

### Resolución

Antes de dibujar, mirá **qué cambió** con respecto al ejercicio 3. El tema es el mismo y los datos no:

| Con los operadores EMI | Con SIDEM |
|:---|:---|
| Zona y **posta**, que es la cuadra | **N° de box**, que es el lugar exacto |
| Atiende un operador en la calle | Se atiende uno mismo, o en un comercio |
| El crédito es de una **patente** | El saldo es de una **cuenta**, que puede tener varios autos |
| Todos pagan igual | La patente del buen contribuyente tiene una **bonificación** |

**1. La aplicación**

![Cuatro pantallas de celular: inicio sin estacionamiento, estacionar, inicio con uno en curso y cargar saldo](../../assets/diagramas/gx-sidem-app.svg)

| Decisión | Por qué |
|:---|:---|
| El inicio muestra **Estacionar** o el estacionamiento **en curso**, nunca los dos | Es lo que se hace parado al lado del auto, y cada uno se necesita en un momento distinto |
| Al escribir el box aparece la **calle** | Con un número mal escrito se paga otro lugar. La dirección lo muestra antes de comenzar |
| El vehículo ya viene elegido | Casi siempre es el mismo |
| La tarifa ya tiene la bonificación | El texto dice que la app «te recompensa **automáticamente**»: no hay que pedirla |
| El importe se repite en el botón, «Cargar $ 5.000» | Es plata: que se lea justo antes de tocar |

**2. La página de los comercios**

![Pantalla del comercio con un vehículo sin estacionar, y la misma con un estacionamiento en curso](../../assets/diagramas/gx-sidem-web.svg)

- **Se entra por la patente.** Quien no usa la aplicación no tiene usuario: la patente es lo único que puede dar.
- **Las tres funciones están en una pantalla**, porque hay alguien esperando del otro lado del mostrador. Se ve solo lo que corresponde: si ya está estacionado, aparece *Finalizar* en lugar de *Estacionar*.
- **«Cobrar y cargar $ 2.000»** recuerda que primero se cobra.
- El comprobante se puede **imprimir**. Es lo único que se lleva quien no tiene la aplicación.
- Arriba dice **qué comercio** es. Lo que cobra se lo rinde a la municipalidad.

**3a. El listado de beneficios**

![Layout de los beneficios por buen contribuyente](../../assets/diagramas/gx-sidem-beneficios.svg)

![Diagrama de Warnier de los beneficios](../../assets/diagramas/gx-sidem-beneficios-warnier.svg)

- La bonificación la tiene la **patente**, pero el listado es de **personas**. Quien tiene dos autos aparece **una** vez, con dos renglones de patentes. Es una repetición adentro de otra, como los proveedores del [ejercicio 10](anteriores.md#ejercicio-10-tres-documentos-de-la-facultad).
- «Por un período de tiempo determinado»: el desde y el hasta van en el **título**.

**3b. Los diez boxes**

![Layout de los diez boxes que más recaudaron](../../assets/diagramas/gx-sidem-boxes.svg)

![Diagrama de Warnier de los diez boxes](../../assets/diagramas/gx-sidem-boxes-warnier.svg)

- Son diez: entran en una hoja, así que **no hay nivel de página** y la repetición es un número, «(10 veces)».
- El porcentaje dice si esos diez pesan mucho o poco. Se calcula sobre **todos** los boxes, y ese total va en el pie: no es la suma de la columna.
- La **ubicación** va al lado del número. Quien lee el informe decide sobre calles.

## Ejercicio 12. Las pantallas de Sysacad

Original: [consigna](../../material/practica/sysacad.pdf), [las pantallas](../../material/practica/sysacad.pdf#page=3) y [un diagrama de estudiantes](../../material/practica/sysacad.pdf#page=11).

Realizar una análisis objetivo de las pantallas del sysacad desde la vista del usuario “Docente”. La captura de pantallas se adjunta a la asignación. Para realizar el análisis tener en cuenta los criterios de usabilidad de la GUI. Además se deberá entregar el diagrama de navegación.

Las capturas son de 2020. Esto es lo que tiene cada una:

| Pantalla | Qué tiene |
|:---|:---|
| **1.** Ingreso | «Alumno» y «Docente» con una tilde cada uno, legajo, contraseña y «Acceder» |
| **2.** Inicio | El menú a la izquierda, que está en todas: *Materias dictadas*, *Tribunales que integra*, *Actas de Examen*, *Cambio de contraseña*, *Cambio de Email* y *Salir*. El centro está vacío |
| **3.** Materias dictadas | Materia, curso, cargo, alumnos, año y obs. Están las de todos los años, con las de este arriba. Algunos textos salen cortados: «JTP a carg» |
| **4.** Una materia | El título dice materia, comisión y año. Botones *Exportar Notas*, *Importar Notas* y *Estadisticas Comision*; P1 a P6, R1 a R6, *Nota Final* y *Regularidad*. Abajo, la tabla de estudiantes |
| **5.** Cargar notas P1 | Un campo por estudiante, que ya viene con un **0**. «Grabar», arriba de la tabla |
| **6.** Regularidad | Una lista por estudiante: Libre, Regular, Promocionado o ApDirecta. «Grabar», arriba |
| **7.** Exportar notas | La ventana del navegador para abrir o guardar la planilla |
| **8.** Importar notas | Un aviso en mayúsculas («QUE NOTA DESEA CARGAR? TENGA EN CUENTA QUE DEBERA RESPETAR LA RELACION "COLUMA DE EXCEL - EXAMEN"…»), un dibujo de la planilla, una casilla por columna, «File: Examinar…» e «Importar» |
| **9.** Examinar | La ventana de Windows para elegir el archivo |
| **10.** Estadísticas | Un gráfico de torta por examen, E1 a E6 y R1 a R6: aprobados, desaprobados y no rindieron, con su porcentaje |
| **11.** Tribunales que integra | Especialidad, materia, fecha, insc., H.P. y H.T. Once filas sin fecha y con 0 inscriptos |
| **12.** Actas de Examen | Una tabla por materia: fecha, tomo, folio, PD y el enlace «Alumnos» |
| **13.** Un acta | Estudiantes y nota |
| **14.** Cambio de contraseña | Actual, nueva, repetir y el botón «**Acceder**» |
| **15.** Cambio de email | Actual, nuevo, repetir y el botón «Cambiar» |

### Resolución

**El análisis.** Los criterios son los [cinco componentes](../teoria/2.2-interfaces-graficas.md#los-cinco-componentes-de-nielsen) de la usabilidad:

| Criterio | A favor | En contra | Qué cambiaría |
|:---|:---|:---|:---|
| **Aprendizaje** | Seis opciones, siempre en el mismo lugar | El botón para cambiar la contraseña dice «Acceder». PD, H.P. y H.T. no se explican | Que el botón diga lo que hace, «Cambiar contraseña». Escribir la palabra entera |
| **Eficiencia** | Se puede importar una planilla en lugar de escribir setenta notas | «Grabar» está arriba: al terminar de cargar hay que volver | Repetirlo abajo |
| **Memorabilidad** | El título dice materia, comisión y año | El mismo examen es **P1** al cargarlo y **E1** en las estadísticas. El menú no marca dónde estás | Un solo nombre, «Parcial 1». Marcar la opción actual |
| **Errores** | La contraseña nueva se pide dos veces. La condición se elige de una lista | Las notas vienen con **0**: a quien te saltees le queda un cero | Campos vacíos y un aviso al grabar: «32 notas guardadas, faltan 3» |
| **Satisfacción** | Los gráficos usan siempre los mismos colores | Aviso en mayúsculas y con errores, «File» en inglés, y poco contraste sobre un fondo con dibujo | Minúsculas, castellano y un fondo liso |

> [!TIP] Qué quiere decir «objetivo»
> «Es fácil e intuitivo» y «depende de cada persona» no son un análisis: nadie los puede comprobar. Cada frase necesita **criterio, prueba y mejora**: qué principio, en qué pantalla se ve y qué harías.

**El diagrama de navegación**

![Navegación de Sysacad: un estado compuesto «Sesión iniciada» con las pantallas adentro](../../assets/diagramas/gx-sysacad-nav.svg)

- **El menú está en todas las pantallas.** Por eso sus opciones salen del **borde** del estado compuesto: una sola flecha vale para todas las de adentro. «Salir», igual.
- **Quince capturas no son quince estados.** La 7 y la 9 son ventanas del navegador y de Windows: al cerrarlas seguís donde estabas. Son transiciones **internas**.

Lo que suele salir mal en este ejercicio:

- Dibujar *Tribunales* o *Contraseña* con una flecha que entra y ninguna que sale. Así, quien entra no puede volver.
- Poner en la flecha el nombre de la pantalla de destino («Materia»). Va **lo que hace la persona**: «elegir materia».

## Ejercicio 13. Un editor gráfico

Original: [la resolución de estudiantes](../../material/practica/objetos-y-secuencias.pdf#page=2).

De esta práctica quedó solo una resolución, sin el enunciado. Esto está armado con lo que dicen sus tarjetas CRC:

Un editor gráfico permite crear, editar y eliminar documentos. Un documento tiene hojas, y cada hoja contiene objetos representables: textos, objetos geométricos y grupos. Un grupo junta objetos representables, y se puede deshacer. Los objetos geométricos son círculos, elipses, rectángulos, líneas y cuadrados.

1. Haga el diagrama de clases.
2. La resolución que circula relaciona las clases así. Tiene tres errores: encuéntrelos.
   - `Textos` 1 — 1 `Objetos representables`
   - `Objetos representables` 1 — 1..* `Objetos geométricos`
   - `Grupos` 1 — 1..* `Objetos representables`, y `Grupos` asociada consigo misma
   - `Círculo`, `Elipses`, `Rectángulos`, `Líneas` y `Cuadrados` heredan de `Objetos geométricos`

### Resolución

![Diagrama de clases del editor gráfico, con Grupo como compuesto](../../assets/diagramas/gx-editor.svg)

| El error | Por qué |
|:---|:---|
| `Textos` y `Objetos geométricos` están **asociados** con `Objetos representables` | Un texto **es** un objeto representable: va herencia. Con una asociación, cada texto tendría además otro objeto al lado |
| `Grupos` está asociada **consigo misma** | Un grupo también **es** un objeto representable. Si hereda, ya puede tener otros grupos adentro, sin una línea más |
| Los nombres están en **plural** | Una clase describe a **un** objeto: `Texto`, `Hoja`, `Grupo` |

- **Es un [Composite](../teoria/6.1-patrones-de-diseno.md#composite-estructural-de-objeto).** `Grupo` guarda objetos representables y no sabe si son círculos u otros grupos. Cuando le piden `dibujar()`, se lo pide a cada uno: eso es **polimorfismo**.
- **El rombo del grupo es blanco.** «Se puede deshacer»: el grupo desaparece y los objetos siguen en la hoja. El de la hoja es negro, porque si se borra la hoja se borra todo.
- **`Cuadrado` no hereda de `Rectangulo`**, aunque en geometría un cuadrado sea un rectángulo. Al estirar un rectángulo cambia un lado y el otro no, y un cuadrado no puede cumplir eso. Es el ejemplo clásico de [Liskov](../teoria/3.3-solid-y-grasp.md#l-sustitucion-de-liskov-lsp).

> [!TIP] Para el oral
> Con este dibujo contestás tres preguntas que toman seguido: Composite, Liskov y polimorfismo. Practicá hacerlo de memoria.

## Ejercicio 14. Las matrículas de una universidad

De la misma práctica, y también sin enunciado. Esto está armado con las tarjetas CRC de la resolución:

Una universidad necesita un sistema para gestionar las matrículas de sus estudiantes. De cada estudiante se conoce el DNI, el nombre, la dirección y el estado civil. Algunos tienen una beca, de la que interesan el código y el importe. De cada asignatura se conoce el código, el nombre, el curso y el profesor responsable. El sistema tiene que dar de alta, de baja y modificar estudiantes y asignaturas, matricular a un estudiante, registrar sus notas, y listar los estudiantes de una asignatura, las asignaturas de un estudiante y las actas.

Haga el diagrama de clases.

### Resolución

![Diagrama de clases de las matrículas](../../assets/diagramas/gx-alumnado.svg)

La primera versión que circula tiene una sola clase en el medio, «Estudiantes por asignatura». En la **corregida** son dos, y esa es la clave:

| Clase | Qué es | Qué guarda |
|:---|:---|:---|
| `Materia` | La del plan de estudios. Es una sola | Código, nombre y curso |
| `Cursada` | Esa materia dictada **un año** | Año y profesor |
| `Matricula` | **Un estudiante** en una cursada | Fecha y nota |

- **¿Y si alguien recursa?** Tiene dos matrículas de la misma materia, cada una con su nota. Si la nota estuviera en `Estudiante` o en `Materia`, la segunda taparía a la primera.
- Es la misma idea que libro, ejemplar y préstamo en [BiblioUTN](../practico/biblioutn.md): **la cosa, cada vez que existe y quién la usa**.
- **La beca no es una subclase.** «Becario» se empieza a ser y se deja de ser, y un objeto no cambia de clase. Va `Beca`, con `0..1`.
- **El acta la imprime `Cursada`**, porque es quien conoce sus matrículas: patrón [Experto](../teoria/3.3-solid-y-grasp.md#experto-en-informacion).

## Ejercicio 15. Evaluar una boleta de patente

Es una actividad de clase de 2020. Los datos son inventados.

Evaluar la salida «Boleta patente» de acuerdo a los objetivos vistos en clase. Tanto aspectos positivos como negativos.

![Boleta de patente en papel amarillo, con dos columnas, tres cuerpos repetidos y un talón](../../assets/diagramas/boleta-original.svg)

### Resolución

Se recorre con los [seis objetivos](../teoria/2.1-entradas-y-salidas.md#los-seis-objetivos), uno por uno. En cada uno, algo que está bien y algo que no.

| Objetivo | A favor | En contra |
|:---|:---|:---|
| **1. Propósito** | Sirve para pagar y queda de comprobante. El talón le sirve al ente recaudador. El código de barras ahorra tiempo y errores | Mezcla otros propósitos: denuncias, escombros. El pago único vence con la primera cuota: en las boletas siguientes ya no sirve |
| **2. Usuario** | Quien paga ve cuánto debe, el detalle y cómo viene de años anteriores | Hay que **descifrar** las letras P, D, F, # y E. No explica de dónde sale el importe |
| **3. Cantidad** | Está todo lo que hace falta para pagar | **Sobra**: cada detalle se repite tres veces, en letra chica, y en partes se encima |
| **4. Lugar** | Llega al domicilio, donde se necesita | Si se pierde o te mudaste, no hay otra forma de tenerla. Podría llegar también por mail |
| **5. Tiempo** | Se reparte antes del vencimiento | Si llega tarde, no sirve: ya no se puede pagar a tiempo |
| **6. Método** | En papel la puede usar cualquiera, y se paga en ventanilla | Falta la versión digital. El fondo amarillo baja el contraste: mejor papel blanco |

> [!IMPORTANT] Lo que corrigieron en clase
> - El problema principal es la **sobrecarga de información**.
> - **No figura por qué cobran lo que cobran.** Le faltan datos al contribuyente.
>
> Fijate que las dos valen a la vez: sobra información y también falta. La cantidad apropiada no es «menos», es la que esa persona **necesita**.

**Cómo quedaría mejor.** La propuesta es propia, con los mismos importes:

![Propuesta de boleta: total y vencimiento arriba, cómo se calcula, y un solo talón](../../assets/diagramas/boleta-mejorada.svg)

- **Total y vencimiento**, arriba y grandes: es lo que se busca primero.
- Los datos del vehículo, **una sola vez**.
- El importe, **con la cuenta que lo explica**.
- «Debés la cuota 6 de 2019», en lugar de una grilla con códigos.
- Un solo talón. Los avisos, afuera.

*Fuentes: guías de trabajos prácticos 1, 2, 5 y 6 de 2015 a 2025, G. Gaona, V. Sandobal y M. B. Marín (cátedra), las actividades de clase de 2020 (Sysacad y boleta de patente) y una resolución de la práctica 8, «Modelado de objetos», sin fecha; correcciones en clase anotadas en un cuaderno de práctica de 2015; Decreto 17/2022. Resoluciones propias.*
