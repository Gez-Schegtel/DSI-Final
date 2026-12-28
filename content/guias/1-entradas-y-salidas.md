---
title: "Guía 1: entradas y salidas"
corto: "Guía 1: entradas y salidas"
subtitle: "Pantallas, navegación, informes impresos y Warnier"
---

> [!IMPORTANT] Cómo usarla
> - Son los **siete ejercicios** de la cátedra, con su enunciado completo. Hacé cada uno en papel y después abrí la resolución.
> - Las resoluciones son **propias**: la guía no publica respuestas. Tu diseño puede ser distinto y estar bien. Lo que no puede faltar está en las tablas de decisiones.
> - Si tenés poco tiempo, hacé el **3**, el **6** y el **7**. Entre los tres hay pantallas por rol, navegación, celular, corte de control simple y doble.

Para resolver sin ver las respuestas, bajá el original: [guía 1, en PDF](../../material/2026/guia-1-entradas-y-salidas.pdf).

## Antes de empezar

La teoría está en [entradas y salidas](../teoria/2.1-entradas-y-salidas.md) y en [interfaces gráficas](../teoria/2.2-interfaces-graficas.md). Estas son las cosas que la cátedra corrigió en clase y en los parciales:

| Si es un **informe impreso** | Si es una **pantalla** |
|:---|:---|
| Se entregan **dos** cosas: el layout y el Warnier | Título que diga dónde estoy y un solo botón principal |
| Lleva título con el **período**, número de página y **fecha de emisión** | El botón dice lo que hace: «Enviar reclamo», no «Aceptar» |
| Las **cubetas** van solo en lo que cambia. Los rótulos van escritos | Un botón se distingue de un campo |
| En el Warnier va **solo** la información variable | El error aparece al lado del campo y dice cómo arreglarlo |
| Los niveles van en **singular**: «Reclamo (r veces)» | «Volver» lleva a una pantalla, no al final |
| Si se agrupa, el corte se ve en **los dos**, con su subtotal | Cada rol ve solo lo que puede hacer |

El tamaño se aclara y alcanza con nombrarlo, «A4, vertical»: una medida estándar no hace falta explicarla.

## Ejercicio 1. Profesionales médicos

Una consultora requiere de una aplicación web para llevar una agenda para mantener datos de profesionales. De cada profesional se registra su nombre, apellido, número de matrícula y profesión. De las distintas profesiones interesa registrar un nombre y una descripción. Además, se mantiene información de los puntos de contacto de cada profesional. Estos puntos de contacto representan formas de ponerse en contacto con el profesional. En la agenda se registran tres tipos de puntos de contacto: dirección postal, teléfono y dirección de e-mail. Los puntos de contacto se clasifican en primarios y secundarios según la probabilidad de encontrar al profesional en dicho punto. Un punto de contacto puede cambiar su prioridad. Se debe poder agregar un nuevo profesional a la agenda, indicando sus datos y todos sus puntos de contacto. Las direcciones postales se registran con su calle, número y localidad. De una localidad interesa su nombre y código postal. Los teléfonos se registran indicando, aparte del número, si son fijos o móviles. Del e-mail se registra simplemente su dirección. Todos pueden actualizarse.

1. Diseñar la interfaz con el usuario para uso y manipulación de los datos referentes a los profesionales, incluyendo alta de profesional, edición de los datos y un listado de consulta de los profesionales.
2. Diseñar las pantallas que crea conveniente para mostrar la siguiente información en línea:

   a) Listado de nuevos profesionales en rango de fecha.

   b) Listado de profesionales discriminado por localidad, indicando cantidades en cada caso.

### Resolución

**Alta de un profesional**

![Pantalla «Nuevo profesional», con los datos personales y la grilla de puntos de contacto](../../assets/diagramas/g1-prof-alta.svg)

La **edición** es la misma pantalla con los datos cargados y otro título, «Editar profesional». Así la persona aprende una sola.

**Consulta, nuevos por fecha y por localidad**

![Listado de profesionales, nuevos en un rango de fechas y cantidad por localidad](../../assets/diagramas/g1-prof-listados.svg)

| Decisión | Por qué |
|:---|:---|
| Los puntos de contacto van en una **grilla**, y se agregan de a uno | No se sabe cuántos hay. Tres juegos de campos fijos sobran para uno y no alcanzan para otro |
| Un botón por tipo: «Teléfono», «Dirección postal», «E-mail» | Cada tipo pide datos distintos. Se muestran solo los que corresponden |
| La prioridad se cambia en la misma fila | El enunciado dice que cambia: no hace falta borrar y volver a cargar |
| «Agregar profesión» al lado de la lista | Si falta una, no se pierde lo que ya se escribió |
| El listado muestra solo el contacto **primario** | Es el que se usa. Los demás están en «Ver» |
| En el informe por localidad, los nombres se despliegan | Primero la cantidad, que es lo que piden; el detalle, a pedido |

> [!NOTE] Son consultas en línea, no informes impresos
> Por eso no llevan layout ni Warnier: llevan filtros, orden y paginado. Si dijera «reporte impreso», sería al revés.

## Ejercicio 2. Venta de artículos electrónicos

Una empresa minorista dedicada a la venta de artículos electrónicos a través de su tienda virtual y sus locales físicos permite realizar los reclamos por mal funcionamiento de los dispositivos que comercializa. De los clientes registrados se tienen sus datos personales: apellido y nombre, DNI, teléfono de contacto. Para realizar el reclamo el artefacto debe estar en garantía. El cliente ingresa del artefacto que quiere realizar el reclamo los siguientes datos: descripción, tipo, nro. serie, fecha y una descripción general del error.

Se necesita obtener los siguientes reportes impresos:

a) Listado de los reclamos realizados en un mes, discriminado por tipo. Se debe indicar datos mínimos del cliente y la descripción del reclamo.

b) Ficha de un cliente determinado con todos los datos necesarios para que el encargado de atención al público pueda contactarse con el mismo.

c) Listado de los artefactos que han obtenido más reclamo en el último mes.

### Resolución

**a) Reclamos del mes, por tipo.** «Discriminado por tipo» es un **corte de control**: cabecera con el tipo, filas y subtotal.

![Layout de los reclamos del mes por tipo de artefacto](../../assets/diagramas/g1-reclamos.svg)

![Warnier-Orr de los reclamos del mes](../../assets/diagramas/g1-reclamos-warnier.svg)

**b) Ficha del cliente.** No tiene corte ni página: entra en una hoja. El teléfono es el dato que se vino a buscar, así que se destaca. Los reclamos abiertos están porque quien llama necesita saber **de qué** va a hablar.

![Layout de la ficha de contacto](../../assets/diagramas/g1-ficha.svg)

![Warnier-Orr de la ficha de contacto](../../assets/diagramas/g1-ficha-warnier.svg)

**c) Artefactos con más reclamos.** Está ordenado, pero **no** agrupado: no hay corte, y la página lleva directo a las filas.

![Layout del ranking de artefactos](../../assets/diagramas/g1-ranking.svg)

![Warnier-Orr del ranking de artefactos](../../assets/diagramas/g1-ranking-warnier.svg)

> [!TIP] Cómo controlar un Warnier
> Recorré el layout de arriba abajo con el dedo. Por cada **cubeta** tiene que haber una hoja del Warnier, y por cada hoja, una cubeta. Si sobra algo de un lado, está mal uno de los dos.

En la «Ficha», *Notas del llamado* no está en el Warnier: es un espacio en blanco para escribir a mano, no un dato del sistema.

## Ejercicio 3. Venta de artículos electrónicos, parte 2

Siguiendo con el ejercicio 2, para realizar el reclamo es necesario que el cliente esté registrado en el sitio web para poder realizar algún tipo de reclamo. Luego, se seguirá el proceso mencionado en el ejercicio 1.

Una vez realizado el contacto con el cliente el encargado de atención al público deberá actualizar el estado de reclamo, que puede ser finalizado (se ha solucionado el problema), en servicio técnico (cuando el encargo de atención al público no pudo remediarse). En este último caso se enviará un técnico a domicilio, él evaluará la situación y tomará la decisión de trasladarlo a los talleres para una inspección más detallada, una vez allí es posible que se solucione el problema directamente, que se deba esperar por un repuesto o que sea conveniente reemplazar el producto por uno nuevo. Si el problema se soluciona en el taller se dará por finalizado el reclamo; por otro lado, si es necesario solicitar repuestos deberá actualizar el estado de reclamo como «en espera de repuesto». Si el técnico decide reemplazar por uno nuevo se actualizará el estado del reclamo a «cambio y finalizado».

Se solicita:

- Diseñar las pantallas necesarias para realizar el reclamo.
- Diseñar las pantallas necesarias para actualizar el estado del reclamo, teniendo en cuenta los diferentes usuarios que pueden realizar cada acción.
- Listado de clientes, para visualizarlo por pantalla, que un técnico deberá visitar porque su reclamo no fue solucionado por el personal de atención al cliente.
- Realizar el diagrama de navegación para poder acceder a las pantallas solicitadas.

Aclaración: tenga en cuenta que se está desarrollando un sitio web.

### Resolución

**Empezá por los estados.** Dibujar la vida del reclamo antes que las pantallas te dice **qué opciones** tiene cada rol. No lo piden, y te ordena todo lo demás.

![Máquina de estados de un reclamo](../../assets/diagramas/g1-reclamo-estados.svg)

«Pendiente de contacto» y «En taller» son supuestos: el enunciado no les pone nombre. También supuse que el técnico puede reparar en el domicilio.

**Hacer el reclamo**

![Mis compras, nuevo reclamo y confirmación](../../assets/diagramas/g1-reclamo.svg)

**Actualizar el estado, según quién entra**

![Resultado del llamado, resultado de la revisión y clientes para visitar](../../assets/diagramas/g1-reclamo-estado.svg)

| Decisión | Por qué |
|:---|:---|
| El reclamo empieza en **Mis compras**, no en un formulario vacío | El artefacto, el tipo y la serie ya se saben. La persona no los copia de una etiqueta |
| Si no hay garantía, no hay botón | Se previene el error, en vez de avisarlo después de llenar todo |
| Queda «Cargalo a mano» | La empresa también vende en locales: puede no estar en la lista |
| La confirmación dice el número, el estado y **qué pasa ahora** | Es lo que hace que no llame para preguntar |
| Cada rol ve **solo sus opciones** | El encargado no puede poner «en espera de repuesto»: no le toca |
| «Repuesto» aparece solo si falta uno | Es la condición de esa opción |
| Las visitas se ordenan por las más **antiguas** | El técnico tiene que saber por dónde empezar |

**Navegación**

![Diagrama de navegación del sitio de reclamos](../../assets/diagramas/g1-reclamo-nav.svg)

Se entra una sola vez y el rol decide adónde: por eso las tres guardas salen de «Ingresar».

## Ejercicio 4. Carrito de libros

Una editorial académica desea desarrollar una aplicación web para la gestión y venta de libros digitales. El sistema permitirá a los usuarios registrarse, iniciar sesión y navegar por un catálogo de libros organizados por categorías como informática, derecho y administración. Cada libro contará con información detallada, incluyendo título, autor, descripción, precio y una vista previa.

Los usuarios podrán buscar libros utilizando distintos criterios, como palabras clave, autor o categoría, y aplicar filtros para refinar los resultados. Una vez seleccionado un libro, podrán agregarlo a un carrito de compras y posteriormente confirmar la compra mediante un proceso sencillo que incluirá la revisión del pedido y la selección de un medio de pago. Luego de la compra, el usuario podrá acceder a su biblioteca personal para visualizar o descargar los libros adquiridos.

*La guía no trae consigna: diseñá las pantallas del catálogo y de la compra, y la navegación.*

### Resolución

![Catálogo con filtros y revisión del pedido](../../assets/diagramas/g1-libros.svg)

![Diagrama de navegación de la tienda de libros](../../assets/diagramas/g1-libros-nav.svg)

| Decisión | Por qué |
|:---|:---|
| Buscador arriba, en todas las páginas | Es la forma más usada de encontrar un libro que ya se conoce |
| Los filtros dicen **cuántos** hay en cada categoría | Nadie elige una opción que da cero |
| El catálogo se recorre **sin iniciar sesión** | Se pide recién al pagar. Registrarse para mirar espanta |
| Título, autor, precio y vista previa en cada libro | Alcanza para decidir sin abrirlo |
| No hay «cantidad» ni dirección de envío | Es un libro **digital**: nadie compra dos ni lo espera en su casa |
| El botón dice «Pagar $ 12.000» | Se confirma sabiendo por cuánto |
| Si el pago se rechaza, se vuelve al carrito | Con los libros adentro, para probar con otro medio |

> [!WARNING] Lo que suele aparecer sin que nadie lo pida
> Cantidad, costo de envío, dirección, seguimiento del paquete: son de una tienda **física**. Copiar un carrito conocido sin leer el enunciado es el error más fácil de este ejercicio.

## Ejercicio 5. Escenario integrador

Partiendo del escenario integrador «Club Deportivo Las Leonas del Sur», se solicita lo siguiente:

1. Considerando el supuesto de que existe tanto una aplicación web como una móvil, diseñar las pantallas de registrar pago de cuotas tanto en versión web como mobile.
2. Listado de todas las jugadoras ordenadas por categoría: infantiles, sub12, sub14, etc. para un año determinado.
3. Detalle de pagos que permita filtrar una fecha desde y una fecha hasta y el total recaudado.

### Resolución

Está en [Las Leonas del Sur](../practico/leonas-del-sur.md), con el resto del escenario: las [pantallas de pago](../practico/leonas-del-sur.md#pantallas-registrar-el-pago-de-cuotas) web y móvil, y los [dos listados](../practico/leonas-del-sur.md#listados), que parten de la resolución oficial.

## Ejercicio 6. Consejo de Abogados

El consejo de abogados de la provincia del Chaco desea poner en marcha un programa de fidelización de sus asociados, mediante un beneficio de descuentos en distintos comercios de la provincia. Para ellos se desarrolló un sistema web que contempla la administración del Consejo de abogados; en esta segunda etapa se solicita el desarrollo de una aplicación móvil tanto para asociados como para comercios adheridos. Como información general el sistema Web para la administración del consejo de Abogados contempla: el registro de los administrativos encargados del manejo del sistema, el seguimiento de los asociados registrados en la aplicación móvil, manejo de categorías de descuentos (alimentación, salud, tecnología, moda, etc.), definición de rango de fechas de validez de cada descuento y alertas a los administradores cuando un descuento está por caducar, control de la cantidad de veces que un descuento puede ser utilizado (por ejemplo, «descuento válido solo una vez por mes»), entre otras funcionalidades.

En esta segunda etapa la aplicación móvil deberá permitir el registro tanto de los asociados que deberán indicar datos personales básicos más su matrícula y lugar de trabajo; como de los comercios que deberán indicar datos como la razón social, el CUIT, dirección; en ambos casos datos que serán utilizados para la validación con el sistema web del Consejo de Abogados. El asociado podrá marcar los descuentos como favoritos, realizando búsquedas por ubicación para que puedan encontrar fácilmente los descuentos cercanos, por categoría de descuento (alimentación, salud, tecnología, moda, etc.) o por comercio; una vez seleccionado deberá indicar si quiere o no recibir notificaciones relacionadas con el descuento marcado como favorito (nuevo descuento activado, cuando se esté por vencer, al cambiar las condiciones de utilización o de porcentaje del descuento, etc.). Para la interacción con los comercios se deberá generar un código QR único para cada transacción y cambiar después de ser escaneado para evitar fraudes o reutilización; además luego de la utilización del descuento el asociado podrá calificar al comercio y dejar los comentarios que considere pertinentes.

En cuanto a los comercios se podrá visualizar el historial de descuentos otorgados a los asociados con sus respectivas fechas y montos. Deberá alertar en caso de que un descuento esté caducado o un socio no esté habilitado, la aplicación puede generar una alerta instantánea para evitar que se realice una transacción no válida. Al momento de escanear un código QR se requiere una verificación adicional para asegurarse que sea aplicable por lo cual se mostrará un resumen con la información del descuento (porcentaje, monto, comercio). Es fundamental que cada vez que un comercio valide un descuento, el sistema web se actualiza en tiempo real para que el Consejo de Abogados pueda monitorizar el uso de los beneficios de manera eficiente.

1. Diseñar la interfaz con el usuario para administración del consejo de Abogados.
2. Considerando la 2da etapa para la aplicación móvil: diseñar la interfaz para el usuario en su perfil de asociado como de comercio.
3. Diseñar las pantallas que crea conveniente para mostrar la siguiente información en línea:

   a) Listado de comercios adheridos al Programa de Fidelización.

   b) Historial de descuentos otorgados a los asociados con sus respectivas fechas y montos.

4. El consejo de abogados para poder realizar un seguimiento del impacto de la aplicación del Programa de Fidelización solicita los siguientes informes:

   a) Asociados incorporados mensualmente en un período de tiempo.

   b) Comercios adheridos mensualmente en un período de tiempo.

   c) Utilización mensual de los beneficios otorgados discriminados por comercios, con el subtotal y total correspondiente.

### Resolución

#### 1 y 3. La web del Consejo

![Administración de descuentos, con el aviso de los que están por vencer](../../assets/diagramas/g1-consejo-web.svg)

![Alta de un descuento, comercios adheridos y descuentos otorgados](../../assets/diagramas/g1-consejo-web-2.svg)

#### 2. La aplicación del asociado

![Buscar, ver un descuento, generar el código y calificar](../../assets/diagramas/g1-consejo-asociado.svg)

#### 2. La aplicación del comercio

![Escanear, revisar, no se puede aplicar e historial](../../assets/diagramas/g1-consejo-comercio.svg)

| Decisión | Por qué |
|:---|:---|
| La web usa tablas y filtros; el celular, tarjetas y un botón grande | Uno administra sentado, con muchos datos. El otro está parado en una caja |
| «Cerca de mí» viene activado | El enunciado pide encontrar los descuentos **cercanos** |
| Dice cuántos usos **te quedan** | El límite se ve antes de ir al comercio, no en la caja |
| El código dura unos minutos y sirve una sola vez | Es la regla contra el fraude, dicha en la pantalla |
| Antes de aplicar, el comercio ve **cuánto cobrar** | Es la verificación adicional que piden, y le ahorra la cuenta |
| El error dice **qué** pasó y **qué** hacer | «No cobres con descuento» se entiende con una persona esperando |
| Calificar es opcional y viene después | Que no frene lo que la persona vino a hacer |

#### 4. Los informes

**a) Asociados incorporados por mes.** Un corte de control por mes. El **b)** es el mismo informe con otra fila: fecha de alta, razón social, CUIT y dirección.

![Layout de los asociados incorporados por mes](../../assets/diagramas/g1-asociados.svg)

![Warnier-Orr de los asociados incorporados por mes](../../assets/diagramas/g1-asociados-warnier.svg)

**c) Uso de los beneficios.** «Mensual» y «discriminado por comercio» son **dos** cortes, uno dentro del otro. Cada uno tiene su propio total.

![Layout del uso mensual de los beneficios por comercio](../../assets/diagramas/g1-beneficios.svg)

![Warnier-Orr del uso mensual de los beneficios por comercio](../../assets/diagramas/g1-beneficios-warnier.svg)

> [!TIP] Cómo saber cuál corte va afuera
> Preguntate cuál se repite adentro del otro. Por cada **mes** aparecen de nuevo todos los comercios, así que el mes va afuera. Si pidieran «por comercio, mes a mes», sería al revés.

## Ejercicio 7. Fundación Urunday

La Fundación Urunday, reconocida por su labor en la promoción del arte y la cultura, organiza cada dos años la bienal, un Concurso Internacional de Esculturas, un evento que reúne a artistas de todo el mundo en un espacio de creatividad y expresión artística. Con el objetivo de mejorar la experiencia de los visitantes y fomentar la participación del público, la fundación ha decidido desarrollar una aplicación móvil oficial del concurso. Esta aplicación tendrá dos funciones principales:

**1. Consulta de la grilla de eventos**

- Los usuarios podrán ver la programación completa del concurso, con fechas, horarios y ubicaciones de cada actividad (teniendo en cuenta que habrá distintos escenarios en donde se realizarán las actividades).
- Se incluirán detalles de conferencias, talleres, exhibiciones y otros eventos paralelos.
- Se podrá activar notificaciones para recordar eventos de interés. Esto implica que la persona que está navegando por la grilla de eventos detecta uno que es de su interés, ya sea porque aplicó algún filtro específico o porque lo encontró mirando todos los eventos. Para activar un recordatorio debe ingresar a los detalles del evento y marcar un ícono específico que se encontrará en un lugar visible de la pantalla. La aplicación le dará opciones de notificación (por email, por WhatsApp, notificación de la aplicación o todas ellas), y luego agendará la notificación correspondiente. Por supuesto debe tener en cuenta que si el evento ya pasó no podrá agendarse su notificación. La aplicación enviará notificaciones de cada evento a todas las personas que estén suscriptas al mismo, según el tipo de notificación que haya seleccionado cada uno.

**2. Votación de la mejor escultura**

- Una vez finalizada la competencia, el público podrá votar por su escultura favorita desde la app.
- Cada escultura tendrá una ficha con imágenes, el nombre del artista y una breve descripción de la obra.
- Se establecerán medidas de seguridad para garantizar que cada usuario solo pueda emitir un voto.

La aplicación permitirá una interacción más dinámica entre los visitantes y el evento, promoviendo la participación ciudadana y el acceso a la información en tiempo real. Además, ayudará a fortalecer la difusión del certamen, atrayendo a un público más amplio y brindando mayor visibilidad a los artistas participantes.

Para asegurar el voto único, al momento de registrarse en la aplicación, se solicitará la validación contra el sistema del RENAPER (registro nacional de las personas), a través del dni y reconocimiento facial.

1. Realizar el diseño de pantallas y diagrama de navegación de: votación de la mejor escultura; consulta de grilla de eventos.
2. Realizar el layout y diagrama de Warnier de los siguientes informes: grilla de todo el evento ordenada por fecha y escenario; listado de cantidad de votos obtenidos en un período determinado por cada escultor.
3. Teniendo en cuenta la votación de niños, ¿qué estrategia propondría para la votación de los mismos? ¿Qué tipo de aplicación propondría? Defina, justifique y mencione los cambios que realizaría en las pantallas para adaptar a este tipo de público.

### Resolución

#### 1. Pantallas y navegación

![Grilla, aviso de un evento, ficha de una escultura y confirmación del voto](../../assets/diagramas/g1-urunday.svg)

![Diagrama de navegación de la aplicación de la bienal](../../assets/diagramas/g1-urunday-nav.svg)

| Decisión | Por qué |
|:---|:---|
| Los días son botones; escenario y tipo, filtros | El día es lo primero que alguien quiere elegir |
| La grilla se ve **sin registrarse** | Pedirle el DNI y la cara a quien busca un horario no tiene sentido. El registro aparece recién al votar |
| El ícono de aviso está arriba, en el detalle | Es lo que pide el enunciado: «en un lugar visible» |
| Los medios de aviso son **casillas** | Se puede elegir más de uno, «o todas ellas» |
| Si el evento ya pasó, el botón no está | La guarda `[no pasó]` de la navegación |
| Antes de votar, una pantalla que **resume** y avisa que no se puede cambiar | Es una acción única e irreversible: necesita confirmación |
| Las obras se recorren con «Anterior» y «Siguiente» | Se comparan sin volver a la lista |

#### 2. Informes

**Grilla de todo el evento.** «Ordenada por fecha y escenario»: la fecha es el corte de afuera y el escenario, el de adentro.

![Layout de la grilla de la bienal](../../assets/diagramas/g1-grilla.svg)

![Warnier-Orr de la grilla de la bienal](../../assets/diagramas/g1-grilla-warnier.svg)

**Votos por escultor.** El escultor es la **fila**, no un corte: hay una sola línea por cada uno.

![Layout de los votos por escultor](../../assets/diagramas/g1-votos.svg)

![Warnier-Orr de los votos por escultor](../../assets/diagramas/g1-votos-warnier.svg)

#### 3. La votación de los chicos

Es una pregunta para **justificar**. Una respuesta posible:

- **La estrategia: una votación aparte**, «La favorita de los chicos», con su propio premio. Un nene de seis no compite con el voto adulto, y su resultado interesa por sí mismo.
- **El problema del voto único.** No tienen celular propio ni conviene pedirles reconocimiento facial: son datos biométricos de menores. La identidad la garantiza **el lugar**: a cada chico le dan en la entrada una pulsera con un código que sirve para un voto.
- **El tipo de aplicación: una pantalla táctil en el predio**, un tótem, que corre la misma aplicación web a pantalla completa. No hay que instalar nada, funciona para quien no tiene celular y hay alguien de la organización al lado.

| Pantalla para adultos | Qué cambia para chicos |
|:---|:---|
| Texto con la descripción de la obra | Foto grande, nombre corto y un botón para **escuchar** la descripción |
| Lista de obras con filtros | Pocas por pantalla, sin filtros ni menús |
| Botones de texto | Botones grandes con dibujo **y** palabra: algunos todavía no leen |
| Registro con DNI y rostro | Acercar la pulsera |
| «Tenés un solo voto y no se puede cambiar» | «¿Elegís esta?», con la foto, un «Sí» y un «Quiero ver otras» |
| Comprobante escrito | Una animación corta que festeja, y vuelve sola al inicio |

Los nombres de [usabilidad](../teoria/2.2-interfaces-graficas.md) que justifican esto: **reconocer** en vez de recordar, **prevenir** errores, conocer al **usuario** y reducir la carga de memoria.

## Extra. ColorMix

La empresa ColorMix Distribuciones S.A. desea desarrollar una aplicación para optimizar sus procesos de venta, gestión de pedidos, logística y control de stock.

Para poder realizar un pedido, los clientes deben estar registrados en el sistema. En caso de no estarlo, deberán completar sus datos básicos, información de contacto y dirección de entrega. Un cliente registrado podrá navegar por el catálogo de productos, donde visualizará: diferentes tipos de pinturas (látex, esmaltes, impermeabilizantes, etc.), colores disponibles, presentaciones (litros, baldes, aerosoles), especificaciones técnicas y precios. Para realizar un pedido, el cliente deberá: seleccionar los productos, indicar cantidades, elegir forma de entrega (retiro en sucursal o envío a domicilio), seleccionar forma de pago (transferencia bancaria, billeteras virtuales o cuenta corriente para clientes habilitados). El cliente podrá realizar el seguimiento del estado del pedido.

El personal de depósito podrá visualizar los pedidos pendientes de acuerdo a una prioridad (alta, moderada, baja) definida por el cliente al momento de la carga. Al procesar un pedido, se debe verificar la disponibilidad de stock: si hay stock suficiente, se reserva la cantidad requerida, se preparan los productos (considerando embalaje adecuado para transporte de materiales) y el pedido queda en estado «Listo para despacho». Si no hay stock suficiente, el pedido queda en estado «Pendiente por falta de stock» y se notifica al encargado de compras. Además, el personal de depósito podrá: realizar controles de inventario, informar productos dañados o en mal estado, verificar niveles mínimos de stock.

El administrador de logística podrá: asignar pedidos a choferes teniendo en cuenta la disponibilidad de los choferes, la ubicación geográfica de los pedidos a entregar. Cada chofer tendrá acceso a la aplicación para visualizar sus entregas asignadas. El sistema integrará funcionalidades de geolocalización (GPS) para el seguimiento de entregas. Durante la entrega: el chofer confirmará la entrega desde la aplicación. Si el cliente no se encuentra disponible: se registra la incidencia y se habilita la reprogramación de la entrega.

El encargado de compras podrá: visualizar pedidos de productos faltantes, preparar pedidos a proveedores y luego de la recepción de las ofertas generar órdenes de compra; como así también luego de la recepción de los productos solicitados las órdenes de pago. La recepción de los productos estará a cargo del personal de depósito.

El gerente de la empresa podrá visualizar los siguientes informes: productos más vendidos por tipo de pintura ordenado por localidad, clientes con mayor volumen de compra y estado de los pedidos.

1. Realizar el layout y Diagrama de Warnier del informe «productos más vendidos por tipo de pintura ordenado por localidad» solicitado por el gerente.
2. Teniendo en cuenta que los choferes contarán con una aplicación móvil para realizar las funciones detalladas en el escenario, se solicita diseñar las pantallas y diagrama de navegación para que un chofer realice todas las funciones descritas.

### Resolución

**1. El informe**

![Layout de los productos más vendidos, con corte por localidad y por tipo de pintura](../../assets/diagramas/ext-colormix.svg)

![Diagrama de Warnier de los productos más vendidos](../../assets/diagramas/ext-colormix-warnier.svg)

- **Son dos cortes.** «Ordenado por localidad» manda afuera; «por tipo de pintura», adentro. Si los das vuelta, el gerente no puede leer una localidad completa.
- **«Más vendidos» te obliga a decidir dos cosas** que el enunciado no dice: **en qué período**, que va en el título, y **cuántos** se listan, por ejemplo los cinco primeros de cada tipo. Escribilas.
- Dentro de cada tipo van de mayor a menor. La columna «Puesto» lo hace evidente.

**2. La aplicación del chofer**

![Cuatro pantallas de celular: mis entregas, entrega, confirmar entrega y no se pudo entregar](../../assets/diagramas/ext-colormix-pantallas.svg)

| Decisión | Por qué |
|:---|:---|
| Abre en las **entregas de hoy**, en el orden del recorrido | Es su tarea: una entrega atrás de otra |
| «Cómo llegar» y «Llamar» abren el GPS y el teléfono | Nadie escribe una dirección arriba del camión |
| Al confirmar se pide **quién recibió** | Es la prueba de la entrega |
| El motivo se **elige** y el comentario es libre | Es rápido con una mano, y después se pueden contar |
| Dice qué pasa después: «queda para reprogramar» | El chofer sabe que no tiene que volver a intentar por su cuenta |

![Diagrama de navegación de la aplicación del chofer](../../assets/diagramas/ext-colormix-nav.svg)

> [!NOTE] ¿Quién reprograma?
> El enunciado dice que «**se habilita** la reprogramación», no quién la hace. Acá la hace logística, que es quien asigna según la disponibilidad. Si lo interpretás distinto, aclaralo en una línea.

*Fuentes: guía de trabajos prácticos 1, «Diseño de entradas y salidas» (cátedra, 2026). Las resoluciones, los supuestos y los diagramas son propios. Los criterios de «Antes de empezar» salen de la guía, de las correcciones de los parciales de 2020 y 2021 y de una clase de consulta de 2020.*
