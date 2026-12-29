---
title: "Final de abril de 2023: repuestos de motos"
corto: "Repuestos de motos"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué se practica
> Es el final del 4 de abril de 2023, y el más nuevo con **informe impreso y diagrama de Warnier**. No pide tarjetas CRC. Trae además una entrega **corregida por la cátedra**, que sacó 40: abajo está qué le marcaron.
>
> El enunciado es literal. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial.

## Enunciado

Original: [enunciado](../../material/examenes/final-2023-04-04-repuestos.pdf) y [la entrega corregida](../../material/examenes/final-2023-04-04-repuestos.pdf#page=2).

Un reconocido concesionario de motocicletas de la zona desea optimizar la gestión de inventario de su sector de ventas y provisión interna de repuestos. En una reunión con el jefe del sector se mencionó que en algunas ocasiones se han encontrado con faltantes inesperados, o con la dificultad de hallar algunos repuestos, dada la inmensa variedad que manejan. Algunos procesos que se realizan dentro del sector son: identificación de productos para la venta, control de stock, almacenamiento entre otros.

En particular para identificar los productos que se venderán, es importante tener una lista completa de todos los repuestos de motos que se venderán, así como información detallada sobre cada repuesto, incluyendo el número de pieza, descripción, precio de venta y cantidad disponible.

El control de stock es un proceso continuo para garantizar que el inventario esté actualizado y en la cantidad correcta. Los repuestos que se venden más rápidamente deben tener un stock mayor para evitar la falta de inventario, y aquellos que se venden con menor frecuencia pueden tener un stock menor.

La información obtenida puede utilizarse para ajustar la cantidad de inventario disponible para cada producto. Además, el jefe del sector debe programar pedidos en función de la demanda de los productos. Es importante no realizar pedidos demasiado grandes para evitar costos innecesarios de almacenamiento y obsolescencia del inventario.

Cuando llegan los pedidos, el empleado del sector debe verificar que se hayan recibido los productos correctos y que estén en buen estado. Los repuestos se deben etiquetar y registrar en el sistema de inventario.

Específicamente al momento de almacenar cada producto, el empleado encargado de hacerlo debe tomar la lista de productos ya verificados provenientes del proveedor. La idea es que el sistema le diga exactamente dónde debe ir ubicado (estantería, fila y columna). En base a esta información el empleado deberá verificar la existencia real de espacio, de ser así indicará cuantas etiquetas deberá imprimir para ese producto. Cada paquete por almacenar deberá tener pegada una etiqueta con el código de producto, la ubicación y la cantidad que contiene. Esta actividad se repite hasta terminar con el lote. Si no llega a existir más lugar el empleado deberá indicar el lugar dónde puede ubicarse.

El empleado de atención al público es quien registra las ventas o la provisión de repuestos al sector de talleres, en el primer caso es por cuenta de un cliente externo y en el segundo es por pedido del jefe de taller, en cualquiera de los dos casos se debe actualizar el inventario después de cada venta para garantizar que la cantidad de inventario disponible sea precisa. Esto se puede realizar manualmente o mediante un sistema automatizado de gestión de inventario.

Para el dominio planteado debe realizar:

1. Modelado de casos de uso

   a. Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(15)**

   b. Describir el caso de uso "Almacenar producto", incluyendo el camino estándar y dos caminos alternativos significativos. **(15)**

2. Realización del caso de uso "Almacenar producto"

   a. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(25)**

   b. Desarrollar el diagrama de secuencia UML para el camino estándar, mostrando solo la interacción necesaria para el correcto almacenamiento del producto. **(30)**

3. Diseñe el informe que necesita el Jefe del sector para conocer la demanda de los productos. Incluir diagrama de Warnier **(15)**

## Las trampas del enunciado

> [!WARNING] Lo que hay que ver antes de dibujar
> - **Hay un lote, y se repite.** «Esta actividad se repite hasta terminar con el lote»: en la secuencia es un `loop`, y en las clases, un `Lote` con sus ítems.
> - **El sistema propone la ubicación; la persona mira si hay lugar.** El sistema no puede verificar el espacio real.
> - **La etiqueta no es una clase.** Es un papel con datos que ya están en otras. Lo que existe es el **paquete**.
> - **La ubicación son tres datos**: estantería, fila y columna. Si la guardás como un texto, no se puede buscar.
> - **Clientes, jefe de taller y proveedor no usan el sistema.** No son actores.
> - **Los productos llegan verificados.** Verificar es otro caso de uso, y acá es la precondición.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso del inventario de repuestos](../../assets/diagramas/mot-cu.svg)

- **Venta y provisión a talleres** van separadas: una es para un cliente que paga y la otra, un movimiento interno. Las dos descuentan stock, y eso es un **paso**, no otro caso de uso.
- **Etiquetar** es parte de *Almacenar producto*.
- **«Controlar el stock»** no es un caso de uso: es lo que se logra con todos los otros.
- La entrega corregida usó un actor *Usuario* general, con *Registrar* y *Autenticar*, del que heredan los demás. Le dieron los **15 puntos**: también vale.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Almacenar producto»**

**Actor:** Empleado del sector.

**Precondición:** está autenticado y hay un lote verificado sin almacenar.

**Poscondición:** los productos del lote quedaron guardados y etiquetados, se registró en qué lugar está cada paquete y el stock aumentó.

**Camino estándar**

1. El empleado indica que quiere almacenar productos.
2. El sistema muestra los lotes verificados que faltan almacenar.
3. El empleado elige un lote.
4. El sistema muestra un producto del lote, la cantidad recibida y su ubicación: estantería, fila y columna.
5. El empleado comprueba que haya lugar e indica cuántas etiquetas necesita y cuánto lleva cada paquete.
6. El sistema imprime las etiquetas, con el código del producto, la ubicación y la cantidad.
7. El empleado confirma que guardó los paquetes.
8. El sistema registra dónde quedaron y suma la cantidad al stock. *(Los pasos 4 a 8 se repiten por cada producto del lote.)*
9. El sistema informa que el lote quedó almacenado.

**Caminos alternativos**

**5.a No hay lugar en la ubicación indicada**

1. El empleado informa que no hay lugar.
2. El sistema solicita otra ubicación.
3. El empleado indica la estantería, la fila y la columna donde entra.
4. El sistema muestra el producto con la nueva ubicación.
5. Ir a 5.

**6.a Los paquetes no suman la cantidad recibida**

1. El sistema informa la diferencia.
2. El empleado corrige las cantidades.
3. Ir a 6.

> [!TIP] El primero te lo regalan
> «Si no llega a existir más lugar el empleado deberá indicar el lugar» está escrito en el enunciado. El segundo sale de pensar qué puede fallar en una **cantidad**.

## 2a. Diagrama de clases

![Clases que realizan «Almacenar producto»](../../assets/diagramas/mot-clases.svg)

**Decisiones**

- **`Repuesto` y `ItemLote` son distintos.** El repuesto es la pieza del catálogo; el ítem dice **cuántas** llegaron en este lote.
- **`Repuesto` → `Ubicacion`** es donde **debería** ir. **`Paquete` → `Ubicacion`** es donde **quedó**. Son la misma casi siempre, salvo en el alternativo 5.a.
- **`Lote` ◆— `ItemLote` ◆— `Paquete`**: cada uno existe adentro del anterior.
- **`stock` es un atributo** que se actualiza. También se podría calcular sumando paquetes y restando ventas, pero hay que recorrer todo cada vez.
- **`precioVenta`** no se usa en este caso. Está porque lo nombra el enunciado.

## 2b. Diagrama de secuencia

![Secuencia del camino estándar de «Almacenar producto»](../../assets/diagramas/mot-secuencia.svg)

**`ref` Buscar lotes por almacenar** (paso 2)

![Buscar los lotes que faltan almacenar](../../assets/diagramas/mot-ref-buscar.svg)

**`ref` Registrar almacenamiento** (paso 8)

![Registrar los paquetes y sumar el stock](../../assets/diagramas/mot-ref-registrar.svg)

- **«Solo la interacción necesaria»** quiere decir que no hace falta mostrar el inicio de sesión ni cómo se arma cada etiqueta.
- Para contestar `faltaAlmacenar()`, el lote mira si está verificado y le pregunta a sus ítems con `estaAlmacenado()`.
- **Los paquetes se crean al confirmar**, no al imprimir: si la persona se arrepiente, no queda nada a medias.
- Suma el stock el **repuesto**, que es quien lo conoce.
- **Es una modificación**, así que pasa por `SectorRepuestos`.

> [!NOTE] Las siglas
> `LL`: lista de lotes. `LLP`: lista de lotes por almacenar. `LI`: lista de ítems del lote. `ub`: ubicación. `LC`: lista con la cantidad de cada paquete. `LPq`: lista de paquetes.

## 3. Informe de demanda

**Para quién y para qué:** el jefe del sector lo usa para decidir **qué pedir y cuánto**. Por eso no alcanza con lo vendido: hace falta compararlo con el stock.

![Diseño impreso del informe de demanda](../../assets/diagramas/mot-papel.svg)

![Diagrama de Warnier del informe de demanda](../../assets/diagramas/mot-warnier.svg)

- **Corte de control por nivel de demanda**: alta, media y baja. Sale del texto: los que se venden rápido necesitan más stock. Adentro de cada grupo, de mayor a menor.
- **Clientes y taller por separado.** Son dos demandas distintas, y el enunciado las distingue.
- **«Alcanza»** es el stock dividido por lo que sale por día. Es el dato que **decide** el pedido: los demás obligan a hacer la cuenta.
- **El período va en la cabecera.** Una demanda sin fechas no dice nada.
- En el Warnier va **solo la información variable**: ni el título ni los nombres de las columnas.

> [!NOTE] Un supuesto para escribir
> El enunciado no dice cuándo la demanda es alta, media o baja. Poné el criterio al lado: por ejemplo, que los límites los configura el jefe del sector.

## Qué le corrigieron a una entrega real

Es la copia que está en el [original](../../material/examenes/final-2023-04-04-repuestos.pdf#page=2). Quedó **desaprobada con 40**.

| Parte | Puntos | Qué marcaron |
|:---|:---:|:---|
| 1a. Casos de uso | **15** de 15 | Nada |
| 1b. Descripción | **13** de 15 | Dos detalles, abajo |
| 2a. Clases | **0** de 25 | No la entregó |
| 2b. Secuencia | **12** de 30 | Sin las clases, no se puede controlar si las operaciones existen |
| 3. Informe | **0** de 15 | No lo entregó |

> [!IMPORTANT] La lección de esta entrega
> Lo que hizo, lo hizo bien: **28 de 30** en casos de uso y descripción. Desaprobó por dejar **40 puntos sin entregar**. Unas clases a medias suman más que una descripción perfecta. Repartí el tiempo antes de empezar.

**La descripción que sacó 13**, textual:

> **Actor:** Empleado de Ventas.
>
> **Precondición:** El empleado de ventas debe estar autenticado en el sistema. El empleado de ventas verificó que se recibieron los productos correctos y que están en buen estado.
>
> **Postcondición:** Paquete con productos correctamente ubicado en la estantería del depósito. Paquete de productos cargado en el sistema. Etiqueta del paquete impresa. Stock total del producto incrementado en el sistema.
>
> **Camino Estándar**
>
> 1. El sistema muestra todas las opciones disponibles para el rol de Empleado de Ventas.
> 2. El empleado de ventas elige la opción "Almacenar paquete de productos".
> 3. El sistema le pide al empleado en un formulario que ingrese todas las características del paquete a guardar (dimensiones, código del producto a guardar, cantidad del producto a guardar, etc).
> 4. El empleado de ventas ingresa las características del paquete y selecciona la opción "Buscar ubicación".
> 5. El sistema muestra una ubicación sugerida para guardar el paquete (estantería, fila, columna).
> 6. El empleado de ventas verifica la existencia real del espacio sugerido y selecciona la opción para confirmar que la ubicación es útil.
> 7. El sistema imprime la etiqueta correspondiente al paquete y muestra la opción para confirmar que el paquete ha sido guardado.
> 8. El empleado de ventas selecciona la opción para confirmar que el paquete ha sido almacenado.
>
> **Caminos Alternativos**
>
> **3a. Código de producto desconocido (producto nuevo).** a.1 El sistema muestra un formulario para cargar todas las características del producto nuevo y muestra una opción para confirmar. a.2 El empleado de ventas carga todas las características del producto nuevo y confirma el envío del formulario. a.3 La ejecución sigue en el paso 3 del Camino Estándar.
>
> **6a. Ubicación sugerida por el sistema no es útil.** a.1 El empleado de ventas verifica que la ubicación sugerida no es útil para guardar el paquete. a.2 El empleado de ventas elige la opción de cargar otra ubicación para el paquete. a.3 El sistema muestra el formulario para cargar la nueva ubicación (estantería, fila, columna). a.4 El empleado carga la nueva ubicación y confirma. a.5 La ejecución sigue en el paso 7 del Camino Estándar.

| Qué escribió la cátedra | Dónde | Qué quiere decir |
|:---|:---|:---|
| «Fin del CU» | Al terminar el paso 8 | El camino estándar tiene que decir dónde **termina** |
| «¿de vuelta debería ingresar todo?» | En a.3 del 3a, sobre el «paso 3» | Volver al 3 obliga a cargar **otra vez** el formulario entero. Un alternativo tiene que volver al paso **justo** |

Fijate que no le descontaron por nombrar «opciones» ni «formularios», aunque la cátedra prefiere que la descripción no hable de la interfaz.

## Autocorrección

- [ ] La carga del lote está en un `loop`
- [ ] No hice una clase para la etiqueta
- [ ] Estantería, fila y columna son tres datos
- [ ] El stock aumenta, y lo hace el repuesto
- [ ] Mis alternativos vuelven al paso justo
- [ ] El informe compara la demanda con el stock
- [ ] El Warnier no tiene títulos ni nombres de columnas
- [ ] Entregué **algo** de cada punto

*Fuentes: final práctico del 4 de abril de 2023 y una entrega corregida por la cátedra; convenciones de la cátedra (guías 1, 4 y 5, 2026); Kendall c. 11 (diseño de salidas).*
