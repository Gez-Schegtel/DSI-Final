---
title: "Guías anteriores: cohesión, acoplamiento y módulos"
corto: "Cohesión y acoplamiento"
subtitle: "Los ejercicios de diseño estructurado que se dieron hasta 2023"
---

> [!IMPORTANT] Cómo usarla
> - Estas guías **no están** en el programa 2026. Pero «cohesión y acoplamiento» es de lo que más preguntan en el oral, y acá se practica con casos.
> - Si tenés poco tiempo, hacé **Cohesión 1**, **Cohesión 2** y **Acoplamiento 6**. Con esos tres alcanza para el oral.
> - Las resoluciones son **propias**. Cuando se conserva lo que se dijo en clase, lo aclaro.
> - Los de módulos sirven solo si vas a hacer los [exámenes viejos](../examenes/viejos.md).

## Antes de empezar

La teoría está en [diseño estructurado](../examenes/diseno-estructurado.md). Para poner el nivel de **cohesión**, preguntá de abajo hacia arriba y quedate con el primero que se cumpla:

![Los siete niveles de cohesión, de casual a funcional](../../assets/diagramas/coh-niveles.svg)

Para el **acoplamiento**, mirá cuatro cosas de cada llamada:

| Miro | Mejor | Peor |
|:---|:---|:---|
| **Conexión** | Mínima: solo llamadas, con todo por parámetro | Patológica: toca algo de adentro del otro |
| **Interfaz** | Pocos datos, a la vista y con nombres claros | Registros enteros, globales, nombres oscuros |
| **Flujo** | Datos | Banderas de control |
| **Ligado** | Al ejecutar | Al escribir el código |

> [!TIP] El acoplamiento no se marca con una cruz
> «¿Hay acoplamiento?» casi siempre es que sí: si dos módulos trabajan juntos, algo tienen que decirse. Lo que se evalúa es **cuánto** y **de qué tipo**.

## Cohesión 1. Quince módulos

Determine el nivel de cohesión de los módulos que se enuncian a continuación en base a las descripciones textuales correspondientes.

| Módulo | Descripción |
|:---|:---|
| `AftIn1` | Ingresa los ítems de control, los suma, y verifica totales |
| `AftIn2` | Ingresa ítems de control, graba cinta de prueba, suma ítems de control, verifica totales |
| `GenRept` | Genera reportes: de ventas, de estado del proyecto, o de transacciones de clientes |
| `SintCh` | Chequea la exactitud de la sintaxis de una oración |
| `OutTran` | Imprime una transacción y la copia a disco con igual formato |
| `UpCredOut` | Actualiza el registro de crédito corriente y lo graba en disco |
| `StartIt` | Abre archivos, obtiene el primer registro de transacción y maestro, e imprime la cabecera de página |
| `NewTran` | Actualiza registro en el archivo y obtiene la siguiente transacción |
| `CircDisp` | Produce el diagrama del circuito a partir de una matriz de conexión |
| `Redondeo_en_5 (numero)` | Procedimiento que contiene una estructura condicional múltiple, que de acuerdo al valor decimal del número recibido: si es menor a 0,30, devuelve el mismo número sin decimal; si es igual a 0,50, devuelve el mismo número con decimal 0,50; si es mayor a 0,50, devuelve el número incrementado en uno, sin decimal |
| `Tratar_Suba_Dolar (precio)` | Procedimiento que recibe el nuevo valor del dólar y actualiza la lista de precios (en pesos) multiplicando el valor en dólares del producto por el nuevo precio recibido. Además actualiza el almacén que contiene el precio del dólar con que se calcularon los precios |
| `Generar_Lista_XML` | Procedimiento que, primero lee el almacén PRECIO_DEL_DOLAR, en base a esto, actualiza el almacén LISTA_DE_PRECIOS y en base a este almacén genera un documento XML con los precios actualizados de cada artículo |
| `JustificarDerecha` | Dada una cadena de texto como entrada devuelve otra cadena de texto con un relleno de espacios en blanco a la izquierda hasta completar una cierta longitud dada también como entrada |
| `TratarDeudores` | Recorre el almacén de deudores y obtiene la cantidad de deudores y el monto de la deuda total |
| `ActualizarPrecios (IncFijo, IncPorc)` | Procedimiento de actualización de precios que recibe un incremento fijo y un porcentaje de actualización, para los artículos de Categoria1 aplica el incremento fijo, mientras que para el resto de los artículos utiliza el porcentaje de actualización |

### Resolución

| Módulo | Cohesión | Por qué |
|:---|:---|:---|
| `AftIn1` | **Secuencial** | Lo que entra se suma, y esa suma es lo que se verifica |
| `AftIn2` | **De comunicación** | Grabar y sumar usan los mismos ítems, pero ninguno usa lo que hizo el otro |
| `GenRept` | **Lógica** | Tres informes distintos que solo se parecen. Una bandera elige cuál |
| `SintCh` | **Funcional** | Un verbo y un objeto |
| `OutTran` | **De comunicación** | La misma transacción va a dos lados |
| `UpCredOut` | **Secuencial** | Graba el registro que acaba de actualizar |
| `StartIt` | **Temporal** | Es «todo lo que se hace al empezar» |
| `NewTran` | **De procedimiento** | La transacción que obtiene no tiene nada que ver con el registro que actualizó: solo es el paso que sigue en el ciclo |
| `CircDisp` | **Funcional** | Una sola cosa |
| `Redondeo_en_5` | **Funcional** | Las tres ramas son casos del mismo redondeo |
| `Tratar_Suba_Dolar` | **De comunicación** | Dos actualizaciones con el mismo dato: el precio nuevo |
| `Generar_Lista_XML` | **Secuencial** | Dólar, lista actualizada, XML: cada paso usa el resultado del anterior |
| `JustificarDerecha` | **Funcional** | Una sola cosa |
| `TratarDeudores` | **De comunicación** | Dos resultados distintos de los mismos registros |
| `ActualizarPrecios` | **De comunicación** | Dos actualizaciones distintas, con parámetros distintos, sobre la misma lista |

Tener un `si` adentro **no** baja la cohesión. Compará `Redondeo_en_5` con `GenRept`: en el primero decide el **dato**; en el segundo, **quien llama**.

> [!TIP] Las tres discutibles
> - `AftIn2`: si la cinta guardara otros datos, bajaría a **de procedimiento**. Así la contestó alguien en 2015.
> - `NewTran`: si dijera «actualiza la transacción y la graba», sería **secuencial**.
> - `ActualizarPrecios`: si la política es una sola, «subir los precios según la categoría», se defiende **funcional**.
>
> En el oral pesa más la justificación que el nivel. Nombrá **qué dato comparten** y vas a estar bien.

## Cohesión 2. Cuatro frases

Suponiendo que las siguientes frases describen módulos, determine el grado de cohesión de cada uno. Justifique su respuesta:

- **a.** Se arman las líneas de impresión de los distintos informes que se necesita obtener.
- **b.** Primero se obtienen todos los registros de compras de un determinado proveedor, después se toman los pedidos no recibidos y se calcula el monto adeudado.
- **c.** En un proceso de liquidación de sueldos, se toma la cantidad de días trabajados, se multiplica por pago diario y se le retienen los adelantos. La salida es el sueldo neto.
- **d.** Se limpian las variables del sistema para que no queden datos del proceso que se ha realizado.

### Resolución

| | Cohesión | La pista está en… |
|:---|:---|:---|
| **a** | **Lógica** | «los **distintos** informes»: tareas parecidas, sin relación entre sí |
| **b** | **Secuencial** | «primero… después»: los registros se filtran y con lo filtrado se calcula |
| **c** | **Funcional** | «la salida es el sueldo neto»: todos los pasos hacen falta para **un** resultado |
| **d** | **Temporal** | «se limpian»: es lo que se hace al terminar. Las variables no tienen relación |

La **b** y la **c** se parecen: las dos tienen pasos encadenados. La diferencia es que la **c** es una cuenta indivisible, y la **b** se podría partir en «obtener pedidos pendientes» y «calcular la deuda», que sirven por separado.

## Cohesión 3. Las máquinas tragamonedas

El programa que se presenta a continuación corresponde a la implementación de una estructura modular, cuyo objetivo es obtener una estadística impresa de ocurrencias de fallas en máquinas tragamonedas.

Para ello existen dos almacenes de datos: FALLAS, que contiene un registro por cada falla posible, con los campos `cod_f`, `nomb_f` y `costo_f` y el almacén NOVFALLAS, que contiene un registro por cada falla que se produce y entre los campos que lo componen el único relevante para el proceso en cuestión es `falla_n` que indica el código de la falla producida. Ambos almacenes se encuentran ordenados por código de falla.

Se propone procesar secuencialmente NOVFALLAS, con un corte de control por código de falla.

```
INICIO
  Total, testigo, gen, marca, totcosto, gencosto: enteros
  HACER inicializar(total, gen, marca, totcosto, gencosto)
  HACER apertura
  LEER Novfallas AL FIN marca:=1
  Testigo:=falla_n
  HACER proceso(total, testigo, marca, gen, totcosto, gencosto, falla_n) MIENTRAS marca=0
  HACER corte(testigo, total, gen, totcosto, gencosto, falla_n)
  HACER imprimo("TOTAL GENERAL", gen, gencosto)
  HACER final
FIN

RUTINA inicializar(total, gen, marca, totcosto, gencosto)
  Total:=0   Marca:=0   Gen:=0   Totcosto:=0   Gencosto:=0

RUTINA apertura
  ABRIR fallas
  ABRIR novfallas

RUTINA proceso(total, testigo, marca, gen, totcosto, gencosto, falla_n)
  SI testigo = falla_n
    HACER acumular(total)
    LEER novfallas AL FIN marca:=1
  CONTRARIAMENTE
    HACER corte(testigo, total, gen, totcosto, gencosto, falla_n)
  FIN SI

RUTINA acumular(total)
  Total:=total + 1

RUTINA corte(testigo, total, gen, totcosto, gencosto, falla_n)
  BUSCAR testigo EN fallas
  HACER calcosto(totcosto, costo_f)
  HACER imprimo(nomb_f, total, totcosto)
  Gen:=gen+total
  Gencosto:=gencosto+totcosto
  Total:=0
  Totcosto:=0
  Testigo:=falla_n

RUTINA calcosto(totcosto, costo_f)
  Totcosto:=totcosto+costo_f

RUTINA imprimo(nomb_f, total, totcosto)
  IMPRIMIR nomb_f + " " + total + " " + totcosto

RUTINA final
  CERRAR fallas
  CERRAR novfallas
```

Evalúe el grado de cohesión que presenta cada uno de los módulos especificados.

### Resolución

| Módulo | Cohesión | Por qué |
|:---|:---|:---|
| Principal | **Funcional** | Coordina para un solo resultado: la estadística |
| `inicializar`, `apertura` y `final` | **Temporal** | Lo que se hace al empezar o al terminar |
| `proceso` | **De procedimiento** | Es el cuerpo del ciclo. Acumular y leer no comparten datos: van juntos porque el algoritmo los pone ahí |
| `acumular`, `calcosto`, `imprimo` | **Funcional** | Una tarea cada uno |
| `corte` | **De procedimiento** | Tiene una parte secuencial (buscar la falla, calcular el costo, imprimir), pero además suma generales y reinicia contadores |

**Cómo mejoraría `corte`.** La cohesión de un módulo es la del par **más flojo**. Si lo que emite la línea queda en `EmitirFalla(testigo, total, costo)`, ese módulo pasa a ser secuencial y reiniciar los contadores queda en el principal.

> [!NOTE] Hay un error en el algoritmo
> `calcosto` suma `costo_f` **una vez por corte**, no una por falla. Si una falla ocurrió 20 veces, informa el costo de una. Faltaría `Totcosto := total * costo_f`.

## Cohesión 4. Los promedios de un colegio

Dado un sistema existente en un colegio secundario que contiene los siguientes almacenes:

| Almacén | Campos |
|:---|:---|
| ALUMNOS | @Legajo, Nombre, Domicilio |
| MATERIAS | @CodMat, Descripcion |
| CURSOS | @CodCur, Descripcion |
| CALIFICACIONES | @CodMat, @CodCur, @Legajo, Trimestre_1, Trimestre_2, Trimestre_3 |
| MATERIASXCURSOS | @CodMat, @CodCur |
| ALUMNOSXCURSOS | @Legajo, @CodCur |

Se desea agregar una funcionalidad que permita, a partir de un curso ingresado por el Director, calcular el promedio (entre los tres trimestres) de cada materia de cada alumno, para luego obtener el promedio final para cada alumno en todas las materias y emitir un informe impreso que incluya todos los alumnos del curso ingresado con su promedio.

![Diagrama de flujo de datos del informe de promedios](../../assets/diagramas/coh-colegio.svg)

1. Realice agrupamientos de burbujas indicando para cada uno de ellos el grado de cohesión. Justifique.
2. Plantee un DE modular para el DFD propuesto, usando como guía los agrupamientos hechos.
3. Refine el DE utilizando el principio de acoplamiento y otras buenas prácticas vistas en clase.

### Resolución

**1. Los agrupamientos**

![El mismo diagrama con cuatro grupos de burbujas](../../assets/diagramas/coh-colegio-grupos.svg)

| Grupo | Cohesión | Por qué |
|:---|:---|:---|
| **1.** Obtener curso válido | **Secuencial** | El código que se ingresa se busca, y lo que se encuentra se valida |
| **2.** Obtener alumno | **Secuencial** | El legajo que lee uno es el que busca el otro |
| **3.** Calcular promedio del alumno | **Funcional** | Las cinco burbujas hacen falta para **un** número |
| **4.** Emitir informe | **Secuencial** | Se imprime lo que se armó |

**2. La primera estructura** sale sola: un módulo por grupo, y adentro, sus burbujas.

```
Emitir promedios por alumno
├─ Obtener curso válido
│  ├─ Ingresar curso
│  ├─ Buscar curso
│  ├─ Validar curso
│  └─ Mostrar error               (si no existe)
├─ Obtener alumno                 (por cada alumno del curso)
│  ├─ Busleer alumno
│  └─ Buscar alumno
├─ Calcular promedio del alumno   (por cada alumno del curso)
│  ├─ Busleer calificaciones      (por cada materia)
│  ├─ Calcular promedio materia
│  ├─ Acumular promedios
│  ├─ Acumular cantidad materias
│  └─ Calcular promedio final
└─ Emitir informe
   ├─ Armar informe
   └─ Imprimir informe
```

**3. El refinamiento**

| Cambio | Por qué |
|:---|:---|
| `Validar curso` se absorbe en `Obtener curso válido` | Es una pregunta: ¿lo encontró? Y así la decisión y el mensaje de error quedan bajo el mismo módulo |
| Los dos `Acumular` se absorben en `Calcular promedio del alumno` | Son una línea cada uno, y obligaban a pasar los contadores ida y vuelta |
| `Emitir informe` se parte en `Armar encabezado` y `Armar línea` | Antes, el principal tenía que **guardar todos** los promedios para pasarlos juntos. Ahora pasa uno por vez |
| `Imprimir` queda abajo de los dos | Dos módulos lo reutilizan: sube el *fan-in* |
| Se pasan `código de curso` y `legajo`, no los registros enteros | Baja la complejidad de la interfaz: nadie recibe un domicilio que no usa |

```
Emitir promedios por alumno
├─ Obtener curso válido           devuelve: curso
│  ├─ Ingresar curso
│  ├─ Buscar curso
│  └─ Mostrar error               (si no existe)
├─ Armar encabezado               recibe: curso
│  └─ Imprimir
├─ Obtener alumno                 recibe: código de curso   devuelve: legajo, nombre, fin
├─ Calcular promedio del alumno   recibe: código de curso, legajo   devuelve: promedio
│  └─ Busleer calificaciones      (por cada materia)
└─ Armar línea                    recibe: legajo, nombre, promedio
   └─ Imprimir
```

Quien no tiene notas cargadas hace dividir por cero. Lo tiene que preguntar `Calcular promedio del alumno`.

## Cohesión 5. La planilla de minutos

Debe obtenerse una planilla con el detalle de minutos trabajados por el personal de la empresa. Se dispone de dos almacenes con las siguientes estructuras:

- EMPLEADOS = {Empleado}; Empleado = Nro_legajo + Nombre + MinJornada
- NOVEDADES = {Novedad}; Novedad = Nro_legajo + Fecha + Hora_ingreso + Hora_egreso + 1er_egreso + 1er_retorno + 2do_egreso + 2do_retorno + 3er_egreso + 3er_retorno

Ambos almacenes son de acceso secuencial y están ordenados por el campo Nro_legajo. El almacén EMPLEADOS contiene un registro por cada empleado y el almacén NOVEDADES, contiene un registro por cada día trabajado por empleado.

Se propone realizar un apareo de ambos almacenes por Nro_legajo y calcular por cada empleado: minutos diarios trabajados; minutos diarios excedentes o faltantes (minutos diarios trabajados – MinJornada); duración de cada parte de salida; total de minutos diarios salidos; total de minutos realmente trabajados; total de minutos excedentes o faltantes.

La planilla de salida debe presentar el siguiente formato:

- **Primera línea:** Nro de legajo, nombre, minutos de la jornada.
- **Detalle:** por cada novedad emitir: Fecha, Hora ingreso, Hora egreso, 1er salida duración, 2da salida duración, 3er salida duración, Total salidas, Minutos diarios realmente trabajados, Minutos excedentes / faltantes.
- **Línea de totales:** total de minutos trabajados en el mes y total de minutos excedentes / faltantes.

El DFD propuesto, burbuja por burbuja:

| Proceso | Recibe | Entrega |
|:---|:---|:---|
| Leer Empleados | EMPLEADOS | empleado |
| Leer Novedades | NOVEDADES | novedad |
| Comparar legajo | empleado, novedad | los datos de los dos, ya apareados |
| Calcular Minutos Brutos | hora de ingreso y de egreso | minutos brutos |
| Calcular 1er, 2da y 3er Salida (tres burbujas) | egreso y retorno de cada una | salida1, salida2, salida3 |
| Sumar Salidas | las tres salidas | total de salidas |
| Calcular Minutos Trabajados | minutos brutos, total de salidas | minutos netos |
| Calcular Desvío Min | minutos netos, MinJornada | desvío |
| Acumular Min Netos y Acumular Desvío Min | minutos netos; desvío | los dos acumulados |
| Armar Encabezado Empleado | empleado | encabezado |
| Armar Detalle Nov Empleado | novedad, las tres salidas, total, netos, desvío | detalle |
| Armar Totales Empleado | los dos acumulados | totales |
| Imprimir | encabezado, detalle, totales | la planilla |

La consigna es la misma: agrupar burbujas con su cohesión, plantear el DE y refinarlo.

### Resolución

| Grupo | Burbujas | Cohesión |
|:---|:---|:---|
| Obtener novedad del empleado | Las dos lecturas y comparar | **Funcional**: las tres hacen falta para aparear |
| Calcular salidas | Las tres salidas y la suma | **Funcional**: un solo resultado, el tiempo que estuvo afuera |
| Calcular minutos del día | Brutos, trabajados y desvío | **Secuencial**: brutos, netos y desvío, cada uno a partir del anterior |
| Obtener totales | Los dos acumular y armar totales | **De comunicación**: arman la misma línea con datos distintos |

Juntar «Armar encabezado», «Armar detalle» y «Armar totales» en un módulo «Armar líneas» sería cohesión **lógica**: es la frase **a** del ejercicio 2.

```
Emitir planilla de minutos
├─ Obtener novedad del empleado   devuelve: empleado, novedad, cambió de legajo, fin
│  ├─ Leer empleados
│  └─ Leer novedades
├─ Armar encabezado               (al empezar un legajo)
│  └─ Imprimir
├─ Calcular minutos del día       recibe: las ocho horas, minutos de la jornada
│  └─ Duración                    recibe: desde, hasta   devuelve: minutos
├─ Armar detalle                  (por cada novedad)
│  └─ Imprimir
└─ Armar totales                  (al terminar un legajo)
   └─ Imprimir
```

**El refinamiento que vale la pena.** `Calcular Minutos Brutos` y las tres `Calcular Salida` son **la misma cuenta**: una hora menos otra. Con un solo módulo `Duración(desde, hasta)`, llamado cuatro veces, sacás tres módulos y cualquier error se corrige en un lugar.

## Acoplamiento 1. El informe de productos

Se desea determinar para los productos vendidos, los totales de venta por cada producto agrupados por zona de venta, además se debe averiguar aquellos productos que no tuvieron ninguna venta.

| Almacén | Campos |
|:---|:---|
| FACTURAS | factura, fecha, producto, cantidad, precio_uni, total, cliente |
| PRODUCTOS | codigo, nombre, precio, stock, tipo |
| CLIENTES | cod_cli, nombre, dirección, postal, zona_vta |

Se considera producto no vendido a aquel que no existe en el almacén FACTURAS. Los almacenes FACTURAS y PRODUCTOS son secuenciales y están ordenados por código de producto. El almacén CLIENTES es de acceso directo. Por simplicidad cada factura solo contiene un tipo de producto.

![Diagrama de estructura modular del informe de productos](../../assets/diagramas/aco-productos.svg)

En el original, los datos que viajan por C, D y E se llaman `xx` (es cliente), `yy` (es zona_vta), `ll` (es zona_vta), `p` (es producto), `cc` (es cantidad) y `t` (es tabla).

1. Fije la atención en el diagrama de estructura modular, e indique si existe acoplamiento entre los siguientes módulos: **a.** Productos no vendidos y Leo Producto; **b.** Comparación y Trato zona; **c.** Consulta y Comparación; **d.** Leo producto y Leo Factura.
2. Indique si existe acoplamiento basado en flujos de control. En caso de respuesta afirmativa especifique entre que módulos.
3. Indique si existe acoplamiento basado en flujos de datos. En caso afirmativo indique entre que módulos.
4. Indique que elementos tiene para medir la complejidad de la conexión. Analice la interfaz existente cuando el modulo Trato-zona invoca a Busco-Cliente y la interfaz existente cuando el modulo Trato-zona invoca a Sumo-zona/pro. Compárelas.

### Resolución

**1.** La pregunta es: si cambio uno, ¿tengo que mirar el otro?

| | ¿Hay? | Por qué |
|:---|:---|:---|
| **a** | **Sí**, indirecto | No se llaman, pero B sale de uno y llega al otro. Si cambia el código de producto, hay que tocar los dos |
| **b** | **No** | Los dos reciben datos de Consulta, y ninguno usa lo que hace el otro |
| **c** | **Sí**, directo | Consulta lo llama, le pasa G y recibe la marca |
| **d** | **No** | Cada uno lee su almacén |

**2.** Sí, uno solo: Comparación le devuelve a Consulta la **marca**. Se ve porque la cupla tiene el círculo **lleno**.

**3.** Sí, en todas las llamadas que llevan cuplas con el círculo vacío:

- **Consulta** con Leo Productos (B), Leo Facturas (A), Trato Zona (A y F), Comparación (G) e Imp. Estadística (F).
- **Trato Zona** con Busco Cliente (C y D) y con Sumo Zona/Pro (E y F).
- **Comparación** con Prod. No Vend. (B).

**4.** La complejidad de la interfaz se mide por la **cantidad**, la **accesibilidad** y la **estructura** de lo que pasa.

| | Trato Zona → Busco Cliente | Trato Zona → Sumo Zona/Pro |
|:---|:---|:---|
| Cantidad | 2 | 4: tres datos y una tabla |
| ¿Directa? | Sí: viaja el dato mismo | La tabla no: hay que ir a ver cómo está armada |
| ¿Local? | Sí, por parámetro | Sí, por parámetro |
| ¿Obvia? | **No**: `xx` y `yy` no dicen nada | **No**: `ll`, `p`, `cc` y `t` tampoco |
| Estructura | Lineal | Lineal |

Está más acoplada la **segunda**. Las dos mejoran gratis con nombres: `BuscarCliente(cliente, zonaVenta)` y `SumarVenta(zona, producto, cantidad, tabla)`.

## Acoplamiento 2. La otra estructura

Dada la siguiente estructura modular alternativa para el ejercicio 1, realice el análisis comparativo de esta estructura modular con la planteada en el ejercicio 1 respecto a los flujos de control y de datos. Determine en función de los factores que influyen en el acoplamiento, que estructura modular es menos acoplada y porque.

![Segunda estructura modular del informe de productos](../../assets/diagramas/aco-productos-2.svg)

### Resolución

| | Primera | Segunda |
|:---|:---|:---|
| **Flujos de control** | Uno: la marca | Dos: marca y señal |
| **¿Quién decide si es «no vendido»?** | Comparación, y ella misma llama a Prod. No Vend. | Comparación2 lo descubre, avisa con una bandera y Consulta **vuelve a preguntar** |
| **Alcance de efecto** | Adentro del de control | Afuera: la decisión está en un módulo y lo que depende de ella, en otro |
| **Flujos de datos** | A Comparación le llega el nombre, que solo pasa de largo | Comparación2 recibe un dato menos, pero devuelve G |

**Es menos acoplada la primera.** La segunda ahorra un dato y agrega una bandera, y el flujo de control acopla más que el de datos: Consulta tiene que saber qué significa cada valor de la señal.

> [!TIP] La regla que sirve en objetos también
> Una bandera que sube es un módulo que dice «vos hacé tal cosa». Que haga la cosa quien tiene la información. Es *Tell, don't ask*, y es el [Experto en Información](../teoria/3.3-solid-y-grasp.md) de GRASP.

## Acoplamiento 3. Tres firmas para lo mismo

El procedimiento **JustificarDerecha** recibe cadena de texto como entrada y devuelve otra cadena de texto con un relleno de espacios en blanco a la izquierda hasta completar una cierta longitud dada también como entrada. Considere estas posibles signaturas para el procedimiento anterior:

1. `JustificarDerecha(datos, textoSalida)` donde datos está compuesto por dos campos: txtEntrada y LongRelleno.
2. `JustificarDerecha(textoEntrada, LongitudRelleno, textoSalida)`
3. `JustificarDerecha(datos1, datos2)` donde datos1 es el texto de entrada y datos2 es el texto de salida, en este caso la longitud se toma de una variable de entorno común.

Analice el acoplamiento según la complejidad de la interfaz. Justificar cada punto.

### Resolución

| | 1 | 2 | 3 |
|:---|:---|:---|:---|
| Cantidad | 2 | 3 | 2, más una **escondida** |
| ¿Directa? | **No**: hay que ver qué trae `datos` | Sí | Sí |
| ¿Local? | Sí | Sí | **No**: la longitud está en otro lado |
| ¿Estándar? | **No**: hay que armar un registro solo para llamar | Sí | **No** |
| ¿Obvia? | **No**: «datos» puede ser cualquier cosa | Sí | **No**: `datos1` y `datos2` |

**La mejor es la 2**, aunque tenga más parámetros: la llamada se entiende sin abrir nada. La peor es la **3**. Suma acoplamiento de **entorno común**: cualquiera puede cambiar la longitud, y leyendo la llamada ni te enterás de que existe.

## Acoplamiento 4. El precio de los productos

Actualizar el precio de productos, en un 7 % más, aquellos cuyo tipo sea igual a 1 y en un 10 % más, aquellos cuyo tipo sea igual a 2. A excepción de los productos con código 101 y 104, que si son de tipo igual a 1 se actualizarán en un 8 % y si son de tipo igual a 2 se incrementaran en un 9 %.

```
INICIO
  x, y, marca: enteros son GLOBALES
  HACER comienzo
  HACER evalúo A lectura MIENTRAS marca=0
  HACER final
FIN

RUTINA comienzo
  ABRIR producto
  marca:=0
  HACER lectura

RUTINA evalúo
  SI código = 101 O código = 104 ENTONCES
    x:=8
    y:=9
  CONTRARIAMENTE
    x:=7
    y:=10
  FIN SI

RUTINA calculo
  SI tipo = 1 ENTONCES
    precio := precio + ((precio * x)/100)
  CONTRARIAMENTE
    precio := precio + ((precio * y)/100)
  FIN SI

RUTINA actualizo
  REGRABAR reg-producto

RUTINA lectura
  LEER producto AL FIN marca:=1

RUTINA final
  CERRAR producto
```

Evalúe el algoritmo propuesto e indique si se trata de una estructura mínimamente conectada o normalmente conectada. Justifique la respuesta. En caso de que sea normalmente conectada, proponga una estructura mínima.

Consideraciones: el pseudocódigo usado permite la invocación a subrutinas incluyendo o no parámetros, la ejecución de un rango de subrutinas consecutivas, invocando solamente sus extremos, y la definición de variables globales, es decir vistas por todos los módulos.

### Resolución

Es **normalmente conectada**.

- `HACER evalúo A lectura` ejecuta también `calculo` y `actualizo` **sin llamarlos**: les toca por estar escritos en el medio. Si alguien cambia el orden de las rutinas, el programa se rompe.
- A `lectura` se llega de **dos formas**: con una llamada desde `comienzo` y cayendo desde `actualizo`.
- `x`, `y` y `marca` son globales: las interfaces no dicen qué entra ni qué sale.

**No es patológica**: nadie usa algo definido adentro de otro módulo.

En la **mínima**, cada rutina se llama por su nombre y todo va por parámetro:

```
INICIO
  x, y, marca: enteros
  ABRIR producto
  HACER leer(reg, marca)
  MIENTRAS marca = 0
    HACER evaluar(reg.código, x, y)
    HACER calcular(reg.tipo, x, y, reg.precio)
    HACER regrabar(reg)
    HACER leer(reg, marca)
  FIN MIENTRAS
  CERRAR producto
FIN
```

`comienzo` y `final` desaparecen: eran cohesión temporal, de una línea cada uno.

> [!NOTE] Y un detalle del original
> El `CONTRARIAMENTE` de `calculo` agarra **todo** lo que no es tipo 1. Si mañana hay un tipo 3, le sube un 10 % que nadie pidió.

## Acoplamiento 5. La distancia entre dos puntos

Bajo las pautas del ejercicio anterior, evalúe el siguiente algoritmo que permite el cálculo de la distancia, indicando si se trata de un sistema conectado patológicamente, en forma mínima o normal. En cualquiera de los casos justifique la respuesta y proponga un Sistema mínimamente conectado.

```
INICIO
  x1, x2, y1, y2, distancia: enteros
  x1:=x2:=y1:=y2:=0
  HACER entrada
  HACER calcular(x1, y1, x2, y2, distancia)
  HACER imprimir(distancia)
FIN

RUTINA entrada
  x1:=1   y1:=1   x2:=5   y2:=8

RUTINA calcular(x1, y1, x2, y2, distancia)
  Dx, dy, dx2, dy2, sum: enteros
  dx := diferencia(x1, x2)
  dy := diferencia(y1, y2)
  dx2 := potencia(dx)
  dy2 := potencia(dy)
  sum := suma(dx2, dy2)
  distancia := raiz(sum)

RUTINA diferencia(origen, fin)
  diferencia:= fin-origen

RUTINA potencia(op)
  potencia:= op*op

RUTINA suma(op1, op2)
  suma:=op1+op2

RUTINA raiz(op)
  raiz:= SQR(op)

RUTINA imprimir(distancia)
  MOSTRAR distancia
```

### Resolución

**El problema es uno solo: `entrada`.** Cambia `x1`, `y1`, `x2` e `y2`, que se declaran en el principal, y no los recibe. Todo lo demás ya es mínimo.

Cómo se llama depende de esas variables:

- Si son **del principal**, `entrada` se mete en su interior: es una conexión **patológica**.
- Si son **globales**, como en el ejercicio anterior, es acoplamiento de **entorno común**.

Decí cuál suponés. El arreglo es el mismo:

```
INICIO
  x1, y1, x2, y2: enteros
  distancia: real
  HACER entrada(x1, y1, x2, y2)
  HACER calcular(x1, y1, x2, y2, distancia)
  HACER imprimir(distancia)
FIN
```

`distancia` tiene que ser **real**: entre (1, 1) y (5, 8) da 8,06. Y `suma` y `diferencia` son módulos de una operación. Partir solo para achicar no ayuda.

## Acoplamiento 6. Cuatro llamadas

Analice la complejidad en términos de la interfaz para las siguientes opciones. Indique cual sería la mejor.

- **(a)** `CALL LABEL01 USING Nombre, Dirección, Ciudad, Estado, CodPost.`
- **(b)** `CALL LABEL02 USING Cliente_DirPost.`
- **(c)** `CALL LABEL03 USING Registro_de_Compra_del_Cliente.`
- **(d)** `CALL LABEL04 USING nz, sas, ciudad` (donde nz = Nombre + Cod.Post y sas = Dirección)

### Resolución

| | Parámetros | ¿Directa? | ¿Obvia? | |
|:---|:---|:---|:---|:---|
| **a** | 5 | Sí | Sí | **La mejor**: leés la llamada y sabés todo lo que usa |
| **b** | 1, un registro | No | Sí | Aceptable: trae justo lo que hace falta y el nombre lo dice |
| **c** | 1, un registro | No | No | Para imprimir una etiqueta recibe la compra entera. Si cambia la compra, hay que revisar la etiqueta |
| **d** | 3 | No: `nz` junta dos cosas sin relación | No | **La peor**: nadie adivina qué es `nz` |

Así se resolvió en clase: la mejor es la **(a)** y la peor, la **(d)**. **Menos parámetros no es menos acoplamiento**: lo que importa es cuánto hay que averiguar.

## Acoplamiento 7. Los colores de la pantalla

Ante el requerimiento de un usuario, es necesario cambiar los colores del fondo de pantalla, de las letras y el tipo de las mismas que se muestran en el Sistema por el solicitado. Para poder cumplir con este objetivo existen tres alternativas:

- **a)** Colocar el color del fondo de pantalla, el color de las letras y el tipo de las mismas, como tres parámetros en un almacén, al que se accede al mostrar las pantallas.
- **b)** Colocar el color del fondo de pantalla, el color de las letras y el tipo de las mismas, en tres variables de entorno común, a las que se acceden al mostrar las pantallas.
- **c)** Colocar el color del fondo de pantalla, el color de las letras y el tipo de las mismas, en cada uno de los programas encargados de mostrar pantallas.

Indique cuál de las alternativas reduce el acoplamiento en función del tiempo de ligado. Justifique la respuesta.

### Resolución

| | ¿Cuándo se fija el color? | Para cambiarlo hay que… |
|:---|:---|:---|
| **a** | Al **ejecutar** | Editar el almacén. No se toca ningún programa |
| **b** | Al **compilar** | Cambiar un lugar y volver a compilar |
| **c** | Al **escribir** | Buscar el color en todos los programas, sin olvidarse de ninguno |

La **a**. Cuanto **más tarde** se liga, menos acoplamiento hay.

## Acoplamiento 8. Cambiar de base de datos

Suponga que tiene una aplicación que gestiona el control de stock de una organización, la misma debe poder conectarse a diferentes fuentes de datos. Es decir, la aplicación cliente tiene que conectarse a diferentes bases de datos.

1. Evalúe tres opciones distintas para modificar la base de datos con la cual se está conectando el cliente, obteniendo tres grados de acoplamiento diferentes de acuerdo al tiempo de ligado.
2. Justifique su respuesta.

### Resolución

| Opción | Se liga | Para cambiar de base |
|:---|:---|:---|
| La dirección está escrita en cada módulo que consulta | Al **escribir** | Tocar todos los módulos |
| Una constante en un solo lugar | Al **compilar** | Cambiar una línea y volver a instalar |
| Un archivo de configuración que se lee al arrancar | Al **ejecutar** | Editar el archivo y reiniciar |

De arriba hacia abajo, el acoplamiento **baja**. El precio también cambia: con el archivo, un error de tipeo se descubre recién cuando la aplicación arranca.

> [!TIP] Cómo se dice hoy
> Es [inversión de dependencias](../teoria/3.3-solid-y-grasp.md): la aplicación conoce una **interfaz** `FuenteDeDatos` y la clase concreta se elige al arrancar. Quien la crea es una [fábrica](../teoria/6.1-patrones-de-diseno.md). Buen ejemplo para el oral: une acoplamiento, SOLID y patrones.

## Módulos 1. Actualizar el maestro

Se desea actualizar el saldo de cada cuenta con las transacciones informadas. Deben leerse secuencialmente los archivos Maestro y de Transacciones realizando apareo por el campo COD-CTA. Por cada registro del archivo Maestros pueden venir varios registros en el archivo de Transacciones. Transacciones fuera de secuencia o sin maestro se grabarán en un archivo de transacciones con error, a imagen de su entrada. La lectura y grabación se realizará de a bloques de 512 bytes.

- TRANSACCIONES = {Transacción}; Transacción = Cod-Cta + Importe + Cod-Mov
- MAESTRO = {Maestro}; Maestro = Cod-Cta + Apenom + Saldo

El DEM propuesto tiene un Principal que llama a Leer Maestros, Leer Transacciones, Aparear por Cod-Cta, Grabar Error Transacción y Acumular Saldo; este último llama a Grabar Maestro. Trae solo tres cuplas: Leer Maestros devuelve `maestro`, Aparear recibe `maestro` y Acumular Saldo recibe `cod_cta + importe + cod_mov`.

De acuerdo con el escenario y el DFD desarrollado, deberá completar el DEM propuesto.

### Resolución

| Principal llama a… | Baja | Sube |
|:---|:---|:---|
| Leer Maestros | | maestro, **fin de maestros** |
| Leer Transacciones | | transacción, **fin de transacciones** |
| Aparear por Cod-Cta | maestro, transacción | **resultado** |
| Grabar Error Transacción | transacción | |
| Acumular Saldo | cod-cta, importe, cod-mov, saldo | saldo |
| Grabar Maestro | cod-cta, apenom, saldo | |

En negrita, los flujos de **control**. Faltaban además:

- **El ciclo**, que abraza todas las llamadas.
- **Dos rombos**: se graba el error solo si no hay maestro, y se acumula solo si coincide la cuenta.

**Y un cambio.** `Grabar Maestro` colgaba de `Acumular Saldo`: se grabaría una vez **por transacción**. Como una cuenta puede tener varias, va colgado del Principal y se llama cuando **cambia** la cuenta.

## Módulos 2. Liquidación de servicios

El proceso de liquidación de servicios se realizará en forma masiva procesándose secuencialmente el almacén de conexiones desde el primero al último registro. Para cada conexión hacer:

1. Calcular el consumo según el siguiente criterio: TipoLectura = 1, consumo = LectActual – LectAnterior; TipoLectura = 2, consumo = LectAnterior – LectActual; TipoLectura = 3, consumo = LectActual.
2. Obtener tarifa básica del almacén perfiles.
3. Evaluar la siguiente fórmula correspondiente al primer vencimiento: Total1erVto = TarifaBasica * consumo.
4. Calcular el importe correspondiente al segundo vencimiento, tomando el total del primer vencimiento, incrementándolo en un 1 %, en concepto de interés.
5. Generar un registro en el almacén FACTURAS, indicando número de conexión, monto 1er vencimiento, monto 2do vencimiento y consumo.

| Almacén | Acceso | Campos |
|:---|:---|:---|
| CONEXIONES | Secuencial, directo | @NroConexion, Domicilio, LectAnterior, LectActual, TipoLectura, TipoUsuario |
| PERFILES | Directo | @TipoUsuario, TarifaBasica |
| FACTURAS | Directo | @NroConexion, ImportePrimerVto, ImporteSegVto, Consumo |

El DFD tiene seis procesos: Leer conexiones, Calcular Consumo, Buscar perfil, Calcular 1er Vencimiento, Calcular 2do Vencimiento y Grabar Factura, encadenados en ese orden.

A partir del DFD, derive el DEM del programa correspondiente.

### Resolución

```
Liquidar servicios                (por cada conexión)
├─ Leer conexiones         devuelve: conexión, fin
├─ Calcular consumo        recibe: tipo de lectura, lectura anterior, lectura actual   devuelve: consumo
├─ Buscar perfil           recibe: tipo de usuario   devuelve: tarifa básica
├─ Calcular vencimientos   recibe: consumo, tarifa   devuelve: importe 1, importe 2
└─ Grabar factura          recibe: nro. de conexión, importe 1, importe 2, consumo
```

- **Los hermanos no se hablan.** En el DFD, el consumo va de una burbuja a la otra. En el DEM **sube** al principal y **baja** al que lo necesita.
- Los dos vencimientos van juntos: el segundo es el primero más un 1 %.
- `Calcular consumo` recibe tres datos, no la conexión entera: el domicilio no le importa.

## Módulos 3. Los informes de productos

Es el mismo escenario y los mismos almacenes de [Acoplamiento 1](cohesion-y-acoplamiento.md#acoplamiento-1-el-informe-de-productos), pero acá hay que dibujar la estructura. El DFD tiene estos procesos: Leer Producto, Leer Factura, Aparear producto con facturas, Imprimir Producto No Vendido, Buscar Cliente, Aparear producto vendido con zona, Ordenar por producto y zona, Acumular ventas e Imprimir Productos Vendidos.

A partir del DFD, derive el DEM del programa correspondiente.

### Resolución

```
Emitir informes de productos
├─ Leer producto                  devuelve: código, nombre, fin
├─ Leer factura                   devuelve: producto, cantidad, cliente, fin
├─ Imprimir producto no vendido   (si no tiene facturas)   recibe: código, nombre
├─ Acumular venta por zona        (si la factura es de ese producto)   recibe: producto, cantidad, cliente, tabla
│  └─ Buscar cliente              recibe: cliente   devuelve: zona de venta
└─ Imprimir ventas                (al final)   recibe: tabla
```

El **apareo** queda en el principal, porque de esa comparación dependen tres llamadas: si el código del producto es menor que el de la factura, no se vendió; si es igual, se acumula y se lee otra factura.

Compará con las dos estructuras de Acoplamiento 1 y 2: esta no necesita **ninguna** bandera, salvo las de fin de archivo.

## Módulos 4. Los clientes deudores

El programa que se presenta a continuación corresponde a la implementación de una estructura modular, cuyo objetivo es obtener un detalle impreso de los clientes deudores. Para ello se procesa secuencialmente el almacén de deudores y por cada uno de ellos se genera una línea impresa indicando: nombre del cliente, monto de la deuda en números y monto de la deuda en letras. Almacén a procesar: Deudores = {Deudor}; Deudor = @nombre + monto.

```
INICIO
  Marca: entero, Letras: caracter SON DE ENTORNO COMUN.
  HACER comienzo
  HACER proceso MIENTRAS marca = 0
  CERRAR Deudores
FIN

RUTINA comienzo
  ABRIR Deudores
  IMPRIMIR "Detalle de Clientes Deudores"
  LEER Deudores AL FINAL marca:=1
  Marca:=0
  Letras:= " "

RUTINA proceso
  HACER convletras(monto, letras)
  IMPRIMIR "Cliente: " + nombre + " Deuda: " + monto + " Son Pesos " + letras
  LEER Deudores AL FINAL marca:=1
```

Proponga el Diagrama de Estructura Modular que represente el algoritmo presentado.

### Resolución

![Diagrama de estructura modular de los clientes deudores](../../assets/diagramas/dem-deudores.svg)

Lo que se corrigió en clase con este ejercicio:

- `Leer Deudores` e `Imprimir` son módulos **preexistentes**: van con doble línea a los costados. Abrir y cerrar se pueden poner, pero normalmente no se ponen.
- La `marca` la devuelve **la lectura**, no `Comienzo`. Es una bandera: círculo lleno.
- El ciclo va en la llamada a `Proceso`. Está escondido en el `MIENTRAS` del inicio.
- `Imprimir` va **abajo** de los dos que lo llaman. Hay que respetar la jerarquía.
- No existen actores, almacenes ni salidas en un DEM. Eso es del DFD.

> [!NOTE] Otro error en el original
> `comienzo` lee y **después** pone la marca en 0. Si el archivo está vacío, la lectura la pone en 1, la línea siguiente la borra y el ciclo procesa un deudor que no existe.

## Módulos 5. Transacciones de un período

El programa que se presenta en el Diagrama de Estructura Modular, se encarga de leer secuencialmente un archivo de transacciones e imprimir aquellas que se encuentran dentro de un rango de fechas previamente ingresado por el usuario. En el encabezado imprime el rango de fechas y el título del reporte.

![Diagrama de estructura modular del reporte de transacciones](../../assets/diagramas/dem-periodo.svg)

Escriba el pseudocódigo correspondiente al Diagrama de Estructura Modular presentado.

### Resolución

```
PRINCIPAL
  HACER obtenerPeríodo(período)
  HACER armarEncabezado(período)
  HACER leerTransacciones(transacción, eof)
  MIENTRAS NO eof
    SI transacción.fecha ESTÁ EN período ENTONCES
      HACER armarLínea(transacción.concepto, transacción.monto)
    FIN SI
    HACER leerTransacciones(transacción, eof)
  FIN MIENTRAS
FIN

RUTINA obtenerPeríodo(período)
  REPETIR
    INGRESAR período.desde, período.hasta
    error := período.desde > período.hasta
    SI error ENTONCES HACER mostrarError
  HASTA NO error

RUTINA armarEncabezado(período)
  encabezado := "Transacciones del " + período.desde + " al " + período.hasta
  HACER imprimir(encabezado)

RUTINA armarLínea(concepto, monto)
  línea := concepto + " " + monto
  HACER imprimir(línea)
```

Lo que les faltó a las resoluciones que circulan:

- **Filtrar** por el período. Es lo que pide el enunciado, y el DEM no lo muestra porque es un `si` del principal.
- **Leer antes** del ciclo y otra vez al final de cada vuelta. Si no, se pierde la primera transacción o se imprime el fin de archivo.
- Pasar `eof` por parámetro: es la bandera que se ve en el diagrama.

> [!TIP] Leer, buscar y busleer
> Son tres módulos preexistentes distintos. **Leer** devuelve el registro que sigue y no recibe nada. **Buscar** recibe una clave y devuelve **uno**. **Busleer** recibe un criterio y devuelve el **próximo** que coincide: se llama varias veces, hasta el fin.

*Fuentes: guías de trabajos prácticos 8 (diagramas de estructura modular), 9 (acoplamiento) y 10 (cohesión), G. Gaona y V. Sandobal (cátedra); «Clase DEM», apuntes de una corrección en clase; apunte «Leer vs. Buscar vs. BusLeer»; G. Torossi, «Diseño Estructurado», 4.1; cuadernos de práctica de 2015 y 2020. Resoluciones propias.*
