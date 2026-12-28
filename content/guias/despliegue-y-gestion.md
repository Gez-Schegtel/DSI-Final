---
title: "Guía de estudio: despliegue y gestión del modelo"
corto: "Despliegue y gestión"
subtitle: "Nodos, artefactos y paquetes, con todos los casos de la guía 2026"
---

> [!IMPORTANT] Cómo usarla
> - Es la guía que la cátedra dio en 2026 para estudiar dos vistas **por tu cuenta**. No va al práctico: va a la teoría y al cuestionario 11.
> - Trae tres actividades y varios casos. Están **todos** acá, con resolución **propia**.
> - Además tiene unas 150 preguntas cortas. Al final están las que más se confunden. El resto se contesta con la [teoría](../teoria/3.2d-diseno-despliegue-y-paquetes.md).
> - Lo que piden no es memorizar: es **justificar**. Contestá siempre con un «porque».

Para resolver sin ver las respuestas, bajá el original: [guía de estudio, en PDF](../../material/2026/guia-de-estudio-despliegue-y-gestion.pdf). Trae también las 150 preguntas.

## Antes de empezar: cuatro relaciones que se mezclan

| Relación | Une | Contesta |
|:---|:---|:---|
| **Despliegue** `«deploy»` | Un artefacto con un nodo | ¿**Dónde** corre? |
| **Manifestación** `«manifest»` | Un artefacto con un componente u otro elemento del modelo | ¿**Qué** implementa? |
| **Comunicación** | Un nodo con otro nodo | ¿Con quién **habla** y cómo? |
| **Uso** | Un artefacto con otro artefacto | ¿Qué otro archivo **necesita**? |

## Actividad 1. ¿Qué puede ser un nodo?

Indicá si los siguientes elementos podrían representarse como nodos y justificá la respuesta: servidor de aplicaciones, archivo `.jar`, motor PostgreSQL, PC del usuario, clase `Pedido`, contenedor Docker, biblioteca `.dll`, sistema operativo Linux, teléfono con Android, máquina virtual Java.

### Resolución

La pregunta que decide: **¿ahí adentro se ejecuta algo?** Si sí, es un nodo. Si es un archivo que se copia, es un artefacto.

| Elemento | ¿Nodo? | Justificación |
|:---|:---|:---|
| Servidor de aplicaciones | **Sí** | Si es la máquina, un dispositivo. Si es el programa (Tomcat), un entorno de ejecución |
| Archivo `.jar` | No | Es un **artefacto**. Se despliega **en** un nodo |
| Motor PostgreSQL | **Sí** | Entorno de ejecución: corre consultas. Las **tablas** que guarda son artefactos |
| PC del usuario | **Sí** | Dispositivo: tiene memoria y procesamiento |
| Clase `Pedido` | No | Es un elemento **lógico**. Llega al nodo adentro de un artefacto |
| Contenedor Docker | **Sí** | Entorno de ejecución. La **imagen** de la que sale, en cambio, es un artefacto |
| Biblioteca `.dll` | No | Artefacto: un ejecutable la usa |
| Sistema operativo Linux | **Sí** | Entorno de ejecución |
| Teléfono con Android | **Sí** | Son dos: el teléfono es el dispositivo, y Android, un entorno adentro |
| Máquina virtual Java | **Sí** | Entorno de ejecución: ahí corren los `.jar` |

## Caso. Un servidor con Docker

Un sistema web se ejecuta en un servidor físico. Sobre ese servidor hay un sistema operativo Linux. Sobre Linux se ejecuta Docker. Dentro de Docker se ejecuta un contenedor con una API desarrollada en Java. La API se comunica con una base de datos PostgreSQL instalada en otro servidor.

1. ¿Cuáles son los dispositivos?
2. ¿Cuáles son los entornos de ejecución?
3. ¿Qué artefactos podrían desplegarse en cada entorno?
4. ¿Qué nodos deberían comunicarse entre sí?
5. ¿Qué elementos serían innecesarios si se quisiera hacer un diagrama de despliegue de alto nivel?
6. ¿Qué elementos convendría incluir si el objetivo fuera documentar la instalación real?

### Resolución

![Detalle de instalación: Linux, Docker y el contenedor adentro del servidor de aplicaciones, unido por JDBC al servidor de datos](../../assets/diagramas/gd-docker.svg)

1. Los **dos servidores** físicos.
2. Linux, Docker, el contenedor (con su máquina virtual Java) y el motor PostgreSQL. Van **anidados**.
3. En el contenedor, `api.jar`. En PostgreSQL, el esquema y las tablas. En Docker, la imagen de la API.
4. Los dos servidores. Para ser exacto, el contenedor con el motor, por JDBC.
5. Linux, Docker y el contenedor. Alcanza con dos cubos y una línea: *Servidor de la API* — `«JDBC»` — *Servidor de datos*.
6. Todo lo anterior, más versiones, puertos, nombres de cada equipo (`srv1`, `srv2`) y archivos de configuración.

La respuesta a «¿cuánto detalle?» es siempre otra pregunta: **¿quién lo va a leer y para qué?**

## Actividad 2. Clasificar artefactos

Clasificá los siguientes elementos como artefactos de despliegue, artefactos de producto de trabajo o artefactos de ejecución: `sistemaVentas.exe`, `accesoDatos.dll`, `crear_tablas.sql`, `Pedido.java`, `manual_usuario.pdf`, objeto creado en memoria durante la ejecución, archivo de log generado por el sistema, `sistema-turnos.war`, archivo de configuración `.yml`, imagen generada por el sistema.

### Resolución

| Tipo | Qué es |
|:---|:---|
| **De despliegue** | Lo que **hace falta** para que el sistema funcione |
| **De producto de trabajo** | Lo que quedó de **construirlo**. El sistema corre sin él |
| **De ejecución** | Lo que el sistema **crea** mientras corre |

| Elemento | Tipo | Justificación |
|:---|:---|:---|
| `sistemaVentas.exe` | Despliegue | Es el ejecutable |
| `accesoDatos.dll` | Despliegue | El ejecutable la necesita para correr |
| `crear_tablas.sql` | Producto de trabajo | Se usa para armar la base, no mientras corre. Si la instalación lo ejecuta, también vale despliegue: decilo |
| `Pedido.java` | Producto de trabajo | Es código fuente. Lo que se instala es lo compilado |
| `manual_usuario.pdf` | Producto de trabajo | Se entrega, pero nada depende de él para funcionar |
| Objeto creado en memoria | Ejecución | Existe solo mientras corre |
| Archivo de log | Ejecución | Lo genera el sistema |
| `sistema-turnos.war` | Despliegue | Es la aplicación empaquetada |
| Configuración `.yml` | Despliegue | Sin ella no arranca, o arranca mal |
| Imagen generada por el sistema | Ejecución | La crea el sistema |

**Los estereotipos** que nombra la guía van con esto: un `.jar` que arranca solo es `«executable»`, y uno que usan otros, `«library»`. Un `.sql` es `«script»`, porque se **interpreta**. `Pedido.java` es `«source»`, porque se **compila**. El manual, `«document»`.

## Caso. Qué manifiesta a qué

Dado el componente lógico *Gestión de Turnos* y los artefactos `turnos-api.jar`, `turnos-ui.war` y `turnos-config.yml`:

1. ¿Cuál o cuáles artefactos podrían manifestar el componente?
2. ¿El archivo de configuración manifiesta el componente o solo lo acompaña?
3. ¿Qué información adicional necesitarías para decidirlo?
4. ¿Cómo representarías la relación `«manifest»`?

### Resolución

1. `turnos-api.jar`, que tiene la lógica. Y también `turnos-ui.war`, si el componente abarca sus pantallas. Un componente puede estar repartido en varios artefactos.
2. **Solo lo acompaña.** No implementa nada: dice con qué valores tiene que correr. UML tiene un estereotipo para eso, `«deploymentSpec»`.
3. Qué abarca el componente (¿incluye la interfaz?) y qué hay adentro de cada archivo. Un mismo `.jar` puede manifestar varios componentes.
4. Con una flecha **punteada** de punta abierta, del **artefacto** al **componente**, y la etiqueta `«manifest»`.

## Caso. El navegador, el servidor y la base

En un sistema web, el navegador se comunica con el servidor mediante HTTPS. El servidor se comunica con la base de datos mediante JDBC.

1. ¿Cuáles son los nodos?
2. ¿Qué relaciones de comunicación existen?
3. ¿Qué protocolos o tecnologías conviene indicar?
4. ¿Qué artefactos podrían estar desplegados en cada nodo?
5. ¿Qué detalles podrían omitirse si el diagrama es de alto nivel?

### Resolución

1. Tres: el equipo del cliente, con el **navegador** como entorno de ejecución; el servidor de aplicaciones, y el de base de datos.
2. Dos: cliente con servidor y servidor con base. **El navegador nunca habla con la base.** Si dibujás esa línea, dibujaste un problema de seguridad.
3. `«HTTPS»` y `«JDBC»`. El segundo cuenta, además, que el servidor está hecho en Java.
4. En el servidor, un `.war` o un `.jar`. En la base, las tablas. En el cliente, **ninguno**: las páginas se descargan al usarlo, no se instalan.
5. Sistemas operativos, puertos, versiones y archivos de configuración.

## Caso de aplicación. Librería online

Una librería online permite que los clientes consulten libros y realicen pedidos desde un navegador web. El sistema tiene una aplicación web desplegada en un servidor de aplicaciones. Los datos se guardan en una base de datos PostgreSQL instalada en otro servidor. Además, el sistema se comunica con un servicio externo de pagos.

1. ¿Qué nodos identificarías?
2. ¿Qué artefactos principales identificarías?
3. ¿Qué relaciones de comunicación deberían aparecer?
4. ¿Qué artefactos se despliegan en cada nodo?
5. ¿Qué elemento externo debería representarse?
6. ¿Qué decisiones de arquitectura física quedan visibles en el diagrama?
7. Dibujá un diagrama de despliegue posible.
8. Explicá qué elementos decidiste omitir y por qué.

### Resolución

![Diagrama de despliegue de la librería online](../../assets/diagramas/gd-libreria.svg)

1. El equipo del cliente, el servidor de aplicaciones, el de datos y el servicio de pagos.
2. La aplicación, `libreria.war`; su configuración, y las tablas.
3. Cliente con aplicación, aplicación con datos y aplicación con pagos. **El cliente no habla con la base ni directamente con pagos.**
4. La aplicación y su configuración, en Tomcat. Las tablas, en PostgreSQL. Tomcat es un supuesto: el enunciado no dice cuál.
5. El **servicio de pagos**. Va sin nada adentro, porque no sabemos cómo está hecho ni lo administramos.
6. Que hay **tres niveles** físicos. Que la base está en otra máquina: se puede respaldar y proteger aparte. Que hay un **solo** servidor de aplicaciones: si se cae, se cae todo. Y que cobrar depende de un tercero.
7. Es el de arriba.
8. Sistemas operativos, puertos, versiones, equipos de red y copias de respaldo. Es un diagrama para discutir la arquitectura, no para instalar.

> [!TIP] La pregunta 6 es la que da puntos
> Un diagrama de despliegue sirve para **ver problemas** antes de tenerlos: cuellos de botella y puntos únicos de falla. Señalá uno y proponé la salida: dos servidores iguales detrás de un **balanceador**. Ahí el mismo `.war` queda desplegado en dos nodos.

## Ejercicio. Dos clases Pedido

Supongamos dos clases llamadas `Pedido`: `Ventas::Pedido` y `Compras::Pedido`.

1. ¿Por qué pueden tener el mismo nombre simple?
2. ¿Cuál es el nombre calificado de cada una?
3. ¿Qué problema aparecería si ambas estuvieran en el mismo paquete?
4. ¿Qué aporta el paquete como espacio de nombres?
5. ¿Cuándo conviene usar el nombre calificado completo?

### Resolución

1. Porque están en paquetes distintos, y cada paquete es un **espacio de nombres**.
2. `Ventas::Pedido` y `Compras::Pedido`.
3. Un **choque de nombres**: adentro de un paquete no se repiten.
4. **Contexto.** En Ventas, un pedido es lo que nos piden. En Compras, lo que pedimos. Cada equipo usa la palabra que usa su área, sin ponerse de acuerdo con el otro.
5. Cuando en el mismo lugar se usan las dos, o cuando quien lee puede dudar.

## Actividad 3. Paquetes de un sistema de inscripción

Para un sistema de inscripción a materias, proponé una organización en paquetes según cada criterio: por vista, por capa, por funcionalidad y por etapa del ciclo de desarrollo. Luego respondé:

1. ¿Cuál organización resulta más clara para estudiar el dominio?
2. ¿Cuál resulta más clara para diseñar la arquitectura?
3. ¿Cuál resulta más clara para dividir el trabajo del equipo?
4. ¿Cuál podría generar más dependencias innecesarias?
5. ¿Qué criterio elegirías finalmente y por qué?

### Resolución

| Criterio | Paquetes |
|:---|:---|
| **Por vista** | Casos de uso, Vista estática, Interacción, Estados, Despliegue |
| **Por capa** | Presentación, Aplicación, Dominio, Persistencia |
| **Por funcionalidad** | Alumnos, Materias (plan y correlativas), Comisiones (horarios y cupos), Inscripciones, Seguridad |
| **Por etapa** | Requisitos, Análisis, Diseño, Implementación, Pruebas |

1. **Funcionalidad.** Los nombres de los paquetes son los del negocio.
2. **Capa.** Se ve quién depende de quién.
3. **Funcionalidad.** Cada equipo toma un paquete entero, de la pantalla a los datos, y se cruza poco con los demás.
4. **Vista y etapa.** Una sola funcionalidad queda repartida en todos los paquetes, y un cambio los toca a todos.
5. **Funcionalidad primero y capas adentro.** Inscripciones tiene su presentación, su aplicación y su dominio. Se combinan los dos criterios: el equipo se divide por área y la arquitectura no se pierde.

## Análisis de ejemplo. Ventas y Varios

Evaluá los siguientes paquetes:

- **Ventas**: `Pedido`, `DetallePedido`, `Factura`, `Cliente`.
- **Varios**: `Pedido`, `Usuario`, `Sensor`, `ReporteContable`, `EmailService`.

1. ¿Cuál parece más cohesivo?
2. ¿Cuál parece más problemático?
3. ¿Qué criterio de agrupación se usó en cada caso?
4. ¿Qué cambios harías para mejorar el segundo paquete?
5. ¿Qué nuevos paquetes podrías crear a partir del paquete Varios?

### Resolución

1. **Ventas.** Las cuatro colaboran para lo mismo: vender.
2. **Varios.** El nombre lo confiesa. Quien necesite el `Usuario` termina dependiendo también de un `Sensor`.
3. En Ventas, la **funcionalidad**. En Varios, ninguno: es lo que no entró en otro lado.
4. Repartir todo y borrarlo. Y resolver el `Pedido` repetido: si es el mismo que el de Ventas, sobra; si es otro, falta decir de qué.
5. **Seguridad** (`Usuario`), **Monitoreo** (`Sensor`), **Contabilidad** (`ReporteContable`) y **Notificaciones** (`EmailService`).

## Ejercicio. Qué mostrar y qué esconder

En el paquete Inscripciones se encuentran los siguientes elementos: `Inscripción`, `SolicitudInscripción`, `ControladorInscripción`, `ValidadorCupo` y `CalculadorPrioridadInterno`.

1. ¿Cuáles harías públicos?
2. ¿Cuáles harías privados?
3. ¿Qué criterio usaste para decidir?
4. ¿Qué problemas aparecerían si todos fueran públicos?
5. ¿Qué problemas aparecerían si todos fueran privados?
6. ¿Qué elementos deberían formar parte de la interfaz del paquete?

### Resolución

1. `ControladorInscripción`, `SolicitudInscripción` e `Inscripción`.
2. `ValidadorCupo` y `CalculadorPrioridadInterno`. El segundo hasta lo dice en el nombre.
3. Público es **lo que otro paquete necesita** para usarlo. Privado, **cómo** lo hace.
4. Cualquiera podría llamar al calculador de prioridad por su cuenta. El día que cambie la fórmula se rompen paquetes que ni conocés: **alto acoplamiento**.
5. Nadie podría usarlo. Un paquete del que no se ve nada no sirve.
6. Lo que entra (la solicitud), a quién se le pide (el controlador) y lo que sale (la inscripción).

Es **encapsulamiento**, una escala más arriba: lo mismo que los atributos privados de una clase.

## Caso. Dependencias entre capas

Se propone la siguiente organización:

- Presentación → Aplicación → Dominio
- Persistencia → Dominio
- Aplicación → Persistencia

1. ¿Qué paquetes dependen de Dominio?
2. ¿Qué paquete parece central?
3. ¿La dependencia Aplicación → Persistencia es conveniente? Justificá.
4. ¿Qué pasaría si apareciera Dominio → Presentación?
5. ¿Qué dependencias deberían evitarse en una arquitectura por capas?
6. ¿Cómo podrías reorganizar las dependencias para reducir acoplamiento?

### Resolución

1. **Aplicación** y **Persistencia**, directamente. Presentación, a través de Aplicación.
2. **Dominio.** Todos apuntan a él y él no apunta a nadie: es el más estable.
3. **Funciona, y ata.** Los casos de uso quedan pegados a una tecnología de base de datos. No se pueden probar sin ella, y si cambia, cambian ellos. En un sistema chico se acepta.
4. Se cierra un **ciclo**: Presentación → Aplicación → Dominio → Presentación. Ninguno se puede probar ni reusar solo, y un cambio de pantalla llega a las reglas del negocio.
5. Las que van de **abajo hacia arriba**, los **ciclos** y las que **saltean** capas, como Presentación → Persistencia.
6. **Invirtiendo** la que molesta. El Dominio define una interfaz, Persistencia la **implementa** y Aplicación usa solo la interfaz. Es la [inversión de dependencias](../teoria/3.3-solid-y-grasp.md#d-inversion-de-dependencias-dip).

![Las dependencias entre capas, como están propuestas y con una invertida](../../assets/diagramas/gd-capas.svg)

## Ejemplo. WebShop importa ShoppingCart

Si el paquete `WebShop` importa públicamente el paquete `ShoppingCart`, responder:

1. ¿Qué elementos de `ShoppingCart` pueden usarse desde `WebShop`?
2. ¿Qué cambia si la relación es `«access»`?
3. ¿Qué ocurre con los elementos privados de `ShoppingCart`?
4. ¿Por qué esta relación puede aumentar el acoplamiento?
5. ¿Qué problemas podrían surgir si `ShoppingCart` cambia frecuentemente?

### Resolución

1. Los **públicos**, y con su nombre simple: `Carrito` en vez de `ShoppingCart::Carrito`.
2. `WebShop` los usa igual, pero la importación es **privada**. Quien importe `WebShop` no los recibe. Con `«import»`, sí: por eso se dice que es **pública**.
3. Siguen sin verse. Importar no salta la visibilidad.
4. `WebShop` queda atado a los nombres de `ShoppingCart`, y con `«import»`, también todos los que importen a `WebShop`.
5. Si le cambian el nombre a una clase, se rompe todo lo que la usaba. Si agregan una que ya existía con ese nombre, hay un **choque**. Conviene importar **solo lo que hace falta** o usar el nombre calificado.

> [!NOTE] Si estudiaste con apuntes anteriores
> Ahí `«access»` solo daba permiso, y había que escribir el nombre calificado. Es la definición de UML 1. La guía de 2026 usa la de UML 2, que es la de arriba.

## Las preguntas que más se confunden

Contestalas en voz alta antes de abrir.

**Despliegue**

1. ¿Una base de datos es siempre un nodo?
2. ¿Qué diferencia hay entre un nodo y un componente?
3. ¿Una comunicación entre nodos representa necesariamente una llamada entre clases?
4. ¿Puede un mismo artefacto desplegarse en más de un nodo?
5. ¿Puede un artefacto implementar más de un elemento del modelo?
6. ¿Qué diferencia hay entre desplegar dos artefactos en el mismo nodo y que uno dependa del otro?
7. ¿Qué diferencia hay entre un tipo de nodo y una instancia concreta de nodo?
8. ¿En qué casos un diagrama de despliegue es realmente necesario?

**Gestión del modelo**

1. ¿Qué diferencia hay entre una vista y un diagrama?
2. ¿Por qué los paquetes no aparecen como objetos del sistema en ejecución?
3. ¿Puede un mismo elemento pertenecer a dos paquetes distintos?
4. ¿La dependencia entre paquetes significa que todos los elementos de uno dependen de todos los del otro?
5. ¿Qué representa una dependencia en un enfoque *bottom-up*? ¿Y en uno *top-down*?
6. ¿Qué diferencia hay entre depender de un paquete e importarlo?
7. ¿Puede existir un paquete Utilidades bien diseñado?
8. ¿Qué diferencia hay entre un paquete común y un modelo?
9. ¿Qué es `«merge»`?

### Resolución: despliegue

1. **No.** El **motor** es un entorno de ejecución, y por eso un nodo. Los **datos** (el esquema, las tablas) son artefactos desplegados en él.
2. El componente es una parte **lógica**, con interfaces. El nodo es **dónde** corre. En el medio está el artefacto: **manifiesta** al componente y se **despliega** en el nodo.
3. **No.** Dice que los dos nodos pueden intercambiar mensajes. Puede ser un pedido HTTP, un archivo o un aviso.
4. **Sí.** Es lo normal cuando hay varios servidores iguales detrás de un balanceador.
5. **Sí**, y un elemento puede estar en varios artefactos. Es muchos a muchos.
6. Estar en el mismo nodo es **vivir en el mismo lugar**. Depender es **necesitarlo**: si falta, el otro no anda.
7. El tipo, `ServidorApp`, sirve para la arquitectura en general. La instancia, `app1: ServidorApp`, es un equipo de verdad y va subrayada.
8. Cuando el sistema está **repartido** en varios equipos o entornos. Un programa que corre entero en una PC no lo necesita.

### Resolución: gestión del modelo

1. La **vista** es un recorte del modelo: qué aspecto se mira. El **diagrama** es un dibujo que muestra parte de esa vista. Una vista puede tener muchos diagramas.
2. Porque organizan el **modelo**, no el sistema. No tienen instancias ni comportamiento: nadie hace `new Ventas`.
3. **No.** Cada elemento tiene **un** paquete propietario. Otros pueden **importarlo**, y sigue siendo del primero.
4. **No.** Alcanza con que **uno** dependa de otro.
5. *Bottom-up*, **resume** lo que ya hay: alguna clase de acá usa alguna de allá. *Top-down*, es una **regla**: a partir de ahora, solo se puede depender así.
6. Depender es **usar**. Importar es **sumar los nombres** al espacio propio, para no calificarlos. Se puede depender sin importar.
7. **Sí**, si todo lo que tiene va junto (fechas y monedas, por ejemplo), cambia poco y no sabe nada del negocio. Si sirve para esconder lo que sobra, es el paquete Varios con otro nombre.
8. El **modelo** describe el sistema **completo** desde un punto de vista: el de análisis, el de diseño. Se entiende solo. Un paquete cualquiera nada más agrupa.
9. Combina el contenido de dos paquetes con reglas propias. La guía pide solo **reconocerlo**.

*Fuentes: «Guía de estudio. UML: vista de despliegue y vista de gestión del modelo» (cátedra, 2026); Booch, Rumbaugh y Jacobson, *El lenguaje unificado de modelado. Guía del usuario*, caps. 12, 26, 27 y 31; UML 2.5.1. Las resoluciones y los supuestos son propios.*
