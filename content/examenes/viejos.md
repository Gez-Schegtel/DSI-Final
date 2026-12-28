---
title: "Exámenes de 2002 a 2017"
subtitle: "Diseño estructurado y modelado de datos, con respuestas"
---

> [!WARNING] Otro programa
> Son de cuando la materia tenía **diseño estructurado** y **modelado de datos**. Con el programa 2026 no te toman esto. Están para que no falte ninguno y por si rendís con un programa anterior. La teoría está en [diseño estructurado](diseno-estructurado.md) y hay ejercicios más cortos, para calentar, en las [guías de módulos](../guias/cohesion-y-acoplamiento.md#modulos-1-actualizar-el-maestro).
>
> De esa época también son de este programa, y están resueltos aparte: [CLIVIXA](../practico/clivixa.md) y [Parques Nacionales](../practico/parques-nacionales.md) (2014), [El Arriero](../practico/el-arriero.md) (2014), [Sonrisa Feliz](../practico/sonrisa-feliz.md) y [Pinturas](../practico/pinturas.md) (2015).

Los enunciados son **literales**. Las estructuras y las tablas propuestas son propias, salvo donde se aclara. Las respuestas de verdadero o falso siguen la corrección que tenía el examen.

## Modelo de primer parcial 2017: Todo Limpio

Original: [el modelo](../../material/examenes/1p-2017.pdf) y [una resolución de estudiantes](../../material/examenes/1p-2017.pdf#page=5).

La empresa de venta de artículos de limpieza «Todo Limpio» realiza los envíos de las ventas realizadas desde su sitio web. El área de Despacho de la empresa, diariamente se encarga de hacer envíos al cliente a través de los pedidos generados (en estado de pendiente). Se debe generar los remitos, de acuerdo a los pedidos realizados y al stock disponible. Se debe recordar que los remitos son documentos que prueban la entrega de los artículos al cliente.

| Almacén | Campos |
|:---|:---|
| Pedidos | @idPedido, fechaPedido, estado, idCliente |
| LineaPedido | @idLineaPedido, idArticulo, cantidad |
| Articulo | @idArticulo, Descripción, Precio, stockActual |
| Cliente | @idCliente, apellidoNombre, dirección |
| Remito | @idRemito, idPedido, idCliente, estado, fechaRemito |

El diagrama de estructura modular (DEM) preliminar tenía estos módulos:

```
Despachar pedido
├─ Obtener pedido
│  ├─ Leer pedido
│  └─ Buscar línea pedido
├─ Verificar stock
│  ├─ Buscar artículo
│  ├─ Grabar remito
│  ├─ Grabar artículo
│  └─ Grabar pedido
├─ Armar remito
│  ├─ Buscar cliente
│  ├─ Armar encabezado
│  └─ Armar línea remito
└─ Imprimir
```

**Consigna**

1. Complete el DEM preliminar: flujos de datos, flujos de control y adornos faltantes. (20)
2. Elabore el DEM final, teniendo en cuenta acoplamiento, cohesión, etc. Justifique cada cambio. (25)
3. Derive el pseudocódigo de «Despachar pedido» y de un módulo no preexistente. De los demás, las signaturas. (30)
4. Diseño impreso y diagrama de Warnier del remito. (25)

### Cómo encararlo

- **Punto 1.** Lo que pasa entre módulos: `Leer pedido` devuelve *pedido* y la bandera *EOF*; `Buscar línea pedido` recibe *idPedido* y devuelve *línea* y *EOF*; `Buscar artículo` recibe *idArticulo* y devuelve *artículo*; `Buscar cliente` recibe *idCliente*. El **lazo** abarca todo el despacho, y otro más chico, las líneas del pedido.
- **Punto 2.** `Verificar stock` también **graba** remito, artículo y pedido: hace cuatro cosas y su nombre dice una. Sacar las grabaciones le sube la cohesión. `Grabar remito` tiene que depender del módulo que sabe que el despacho terminó. En una resolución de estudiantes quedan todos colgando de `Despachar pedido`; mejora el alcance de control, pero deja diez subordinados, más que los 7 ± 2 recomendados.

```
Despachar pedidos
├─ Obtener pedido pendiente
│  └─ Leer pedido
├─ Despachar línea
│  ├─ Buscar línea pedido
│  ├─ Buscar artículo
│  └─ Descontar stock
├─ Armar remito
│  ├─ Buscar cliente
│  ├─ Armar encabezado
│  └─ Armar línea remito
├─ Registrar despacho
│  ├─ Grabar remito
│  └─ Grabar pedido
└─ Imprimir remito
```

- **Punto 3**, con esa estructura:

```
DespacharPedidos()
  ObtenerPedidoPendiente(pedido, fin)
  Mientras no fin
    lineas := lista vacía
    Para cada línea del pedido
      DespacharLinea(linea, articulo, entregada)
      Si entregada entonces lineas.agregar(linea, articulo.descripcion)
    FinPara
    Si lineas no está vacía entonces
      ArmarRemito(pedido.idCliente, lineas, remito)
      RegistrarDespacho(pedido, remito)
      ImprimirRemito(remito)
    FinSi
    ObtenerPedidoPendiente(pedido, fin)
  FinMientras

DespacharLinea(linea, articulo, entregada)
  BuscarArticulo(linea.idArticulo, articulo, existe)
  entregada := existe y linea.cantidad <= articulo.stockActual
  Si entregada entonces DescontarStock(articulo, linea.cantidad)
```

- **Punto 4.** El remito es **un documento por cliente**: encabezado, cuerpo con una línea por artículo y pie con la firma.

![Diseño impreso del remito](../../assets/diagramas/limpio-papel.svg)

![Diagrama de Warnier del remito](../../assets/diagramas/limpio-warnier.svg)

## Primer parcial 2015: Latidos SRL

Original: [foto del examen, corregido](../../material/examenes/1p-2015-latidos.pdf).

La clínica «LATIDOS SRL» requiere generar un informe estadístico relacionado con la incidencia de cardiopatías en sus pacientes. La estadística deberá contar con información referida al porcentaje, la cantidad, el promedio de edad, y el promedio de peso de los pacientes afectados.

El algoritmo general consistiría en ingresar la cardiopatía, validarla y luego por cada paciente buscar si le fue diagnosticada dicha cardiopatía, para calcular finalmente las variables requeridas. La información se encuentra almacenada con la siguiente estructura:

- PACIENTES = {paciente}; paciente = @IdPac + NomYAp + DNI + FechaNac + Domicilio + Telefono + Peso
- CARDXPACIENTES = {cardxpaciente}; cardxpaciente = @IdPac + @IdCard
- CARDIOPATIAS = {cardiopatía}; cardiopatía = @IdCard + NomCard

El DEM de la figura muestra los módulos involucrados en el proceso descripto, tenga en cuenta que es una versión preliminar:

```
Principal
├─ Obtener cardiopatía
│  ├─ Ingresar cardiopatía
│  ├─ Validar cardiopatía
│  ├─ Buscar cardiopatía
│  └─ Mostrar error
├─ Leer pacientes
├─ Buscar cardx pacientes
├─ Calc porc pac cardiop
│  └─ Contar total pacientes
├─ Calcular estadística
│  ├─ Contar pacientes con cardiopatía
│  ├─ Acumular edad
│  │  └─ Promediar edad
│  └─ Acumular peso
│     └─ Promediar peso
├─ Armar informe
└─ Imprimir
```

**Consigna**

1. Complete el DEM preliminar: flujos de datos, flujos de control y adornos faltantes. (12)
2. Elabore el DEM final, teniendo en cuenta acoplamiento, cohesión, fan-in/fan-out, etc. Justifique cada cambio. (20)
3. A partir del DEM final, derive el pseudocódigo completo y funcional. (20)
4. Indique la cohesión de cada módulo especificado. Justifique. (12)
5. Diseño impreso y diagrama de Warnier del reporte «Estadística de cardiopatía». (16)

### Resolución que obtuvo la mitad de los puntos en el 2 y el 4

Es de un examen corregido, aprobado con 61. Lo que sigue completa lo que le faltó.

| Cambio en el DEM | Por qué |
|:---|:---|
| `Validar` pasa a ser parte de `Obtener cardiopatía` | Era un módulo mínimo. La decisión «¿es válida?» queda en el módulo que manda a mostrar el error: el **alcance de efecto** queda dentro del de control |
| `Contar pacientes con cardiopatía` pasa a `Calc porc pac cardiop` | Ahí hace falta para el porcentaje. Baja el **acoplamiento**: deja de viajar por el principal |
| `Promediar edad` y `Promediar peso` suben a `Calcular estadística` | Se promedia **una vez**, al final. Colgando de `Acumular` se ejecutaría por cada paciente |
| Separar **calcular edad** de **acumular** | `Acumular edad` hacía dos cosas: calcular la edad con la fecha y sumar |

| Módulo | Cohesión |
|:---|:---|
| Ingresar, Buscar, Mostrar error, Leer pacientes, Contar, Acumular, Promediar, Armar informe, Imprimir | **Funcional**: una sola tarea |
| Obtener cardiopatía | **Secuencial**: ingresa, valida lo ingresado y busca lo validado |
| Calc porc pac cardiop, Calcular estadística | **De comunicación**: varias cuentas sobre los mismos pacientes |

```
Principal()
  ObtenerCardiopatia(idCard, nomCard)
  Mientras quedan pacientes
    LeerPaciente(idPac, peso, fechaNac)
    ContarTotal(total)
    Si TieneCardiopatia(idPac, idCard) entonces
      AcumularEstadistica(peso, fechaNac, afectados, sumaPeso, sumaEdad)
    FinSi
  FinMientras
  CalcularEstadistica(total, afectados, sumaPeso, sumaEdad, porc, promPeso, promEdad)
  ArmarInforme(nomCard, afectados, porc, promPeso, promEdad, informe)
  Imprimir(informe)
```

Si no hay afectados, el promedio divide por cero: el módulo tiene que preguntarlo.

![Diseño impreso de la estadística](../../assets/diagramas/latidos-papel.svg)

![Diagrama de Warnier de la estadística](../../assets/diagramas/latidos-warnier.svg)

### Teoría

Eran cuatro puntos: elegir una expresión (2 puntos), completar una tabla de heurísticas (10), marcar principios (3) y cinco afirmaciones de verdadero o falso (5).

| Pregunta | Respuesta |
|:---|:---|
| Teniendo en cuenta el acoplamiento por complejidad de interfaz, cuál de estas expresiones es más fácil de entender: `Call Longitud(X1, Y1, X2, Y2, D)`, `Call Longitud(ORIGEN, DESTINO, D)`, `Call Longitud(PuntosX, PuntosY, D)` o `Call Longitud(LINEA, D)` | La **primera**: muestra los datos en forma directa. Las otras obligan a buscar cómo se define cada estructura |
| Heurística: *tamaño del módulo* | Que refleje una parte del problema, ni enorme ni partido por partir |
| Heurística: «es el módulo mismo y todos sus subordinados» | **Alcance de control** |
| Heurística: *amplitud de control* | Número de subordinados inmediatos (*fan-out*) |
| Heurística: *ancho de entrada* | Número de módulos que lo llaman (*fan-in*) |
| Heurística: «es la colección de todos los módulos que contienen algún procesamiento que está condicionado por una decisión» | **Alcance de efecto** |
| Los principios del diseño estructurado son (más de una opción puede ser correcta): refinamiento sucesivo, análisis de transformación, disponibilidad, abstracción, accesibilidad, ocultamiento de la información | **Refinamiento sucesivo**, **abstracción** y **ocultamiento de la información** |
| Podemos decir que existe cohesión por comunicación cuando se opera sobre el mismo conjunto de datos de entrada | **V** |
| Algunos de los principios generales de las GUI son la simplicidad, obviedad y el control | **V** |
| Si dos flujos dibujados adyacentemente son ambos necesarios para realizar una determinada transformación se dibuja entre ambos el siguiente símbolo: ⊕ | **F**: ⊕ es *uno u otro* |
| El alcance de efecto de un módulo es el módulo mismo y todos sus subordinados | **F**: ese es el de control |
| Los botones de opción son representados en grupo y se utilizan para representar atributos que no necesariamente son excluyentes | **F**: son para opciones **excluyentes**. Esta la había contestado mal |

## Segundo parcial 2008, tema 1

Original: [las dos hojas](../../material/examenes/2p-2008.pdf), [el diagrama con los flujos marcados](../../material/examenes/2p-2008.pdf#page=3) y [una estructura de estudiantes](../../material/examenes/2p-2008.pdf#page=5).

El mismo examen reaparece como «modelo de parcial» en 2013.

### Ejercicio 1: certificados de un instituto (45 puntos)

Un instituto de enseñanza privado dicta diferentes cursos de capacitación, este instituto posee un sistema para administrar toda la información generada. Recientemente el gerente ha decidido agregarle nueva funcionalidad, con el objetivo de que se puedan imprimir automáticamente los certificados de los alumnos, los que actualmente son armados manualmente con un procesador de texto. El instituto emite dos tipos de certificados, de asistencia o aprobación, para obtener el primero es necesario asistir al 80% de las clases, para el segundo debe cumplir con la condición de asistencia, y además poseer un promedio igual o superior a 60 puntos en los exámenes. El certificado deberá poseer los datos del alumno, del curso, el detalle de los exámenes y el promedio de notas y el porcentaje de asistencia.

| Almacén | Campos |
|:---|:---|
| Alumno | @DNI, ApeYNom, Fecha_Nac, Domicilio, Telefono |
| Curso | @Id_Curso, Denom_Curso, Fecha_Com, Fecha_Fin, Durac_hs |
| Inscripción | @Id_Curso, @DNI, Fecha_Insc |
| Clase | @Id_Clase, @Id_Curso, Fecha, Observaciones |
| Examen | @Id_Examen, @Id_Curso, Fecha_ex, Observaciones |
| Asistencia x Alumno | @Id_Clase, @Id_Curso, @DNI, Presente |
| Nota x Alumno | @Id_Examen, @Id_Curso, @DNI, Nota |

**Consigna**: 1. Identificar flujos y elementos aferentes, eferentes y de transformación; identificar centros de transacción (10). 2. Derivar la estructura de programa con las estrategias que correspondan, justificando cada paso (20). 3. Mejorarla con acoplamiento, cohesión y heurísticas, justificando (15).

**Una estructura posible**, por análisis de transformación:

```
Emitir certificados de un curso
├─ Obtener curso válido
├─ Obtener siguiente alumno inscripto
├─ Evaluar alumno                         ← transformación central
│  ├─ Calcular porcentaje de asistencia
│  ├─ Calcular promedio de exámenes
│  └─ Determinar tipo de certificado
└─ Emitir certificado
   ├─ Armar certificado
   └─ Imprimir
```

*Aferentes*: curso y alumnos inscriptos. *Transformación*: porcentaje, promedio y decisión del tipo. *Eferente*: certificado. La decisión «asistencia, aprobación o nada» queda en `Evaluar alumno`; el módulo que imprime recibe el certificado armado, sin banderas.

### Ejercicio 2: tráfico marítimo (35 puntos)

Una organización internacional desea construir una base de datos sobre el tráfico marítimo teniendo en cuenta algunas cuestiones comerciales, geográficas y técnicas. Para ello se cuenta con la siguiente información:

- Los barcos tienen una nacionalidad, nombre, peso, calado y fecha de bautismo y se clasifican en barcos de pasajeros, de pesca o de carga.
- Los barcos de pasajeros tienen asociados la cantidad de pasajeros que pueden transportar.
- A los barcos de pesca se les conceden permisos para trabajar normalmente en ciertas zonas. Un barco puede trabajar en muchas zonas y en una zona pueden haber trabajando varios barcos. Interesa saber en qué fecha estuvo un barco en una zona. Una zona de pesca está identificada por un código, tiene asociada un conjunto de coordenadas (latitud y longitud) de los puntos que la limitan y un conjunto de especies cuya pesca está permitida en la zona.
- Con respecto a los barcos de carga, interesa conocer su capacidad de carga, saber en qué puertos atracaron, la fecha en que lo hicieron y si cargaron o descargaron mercadería. Si hubo movimiento (cargo y/o descarga) interesa saber la cantidad asociada a cada operación.
- Las mercaderías están identificadas por un código y tienen asociada una unidad y su peso por metro cúbico.
- Los puertos están identificados por el nombre y el país, y tiene asociados la profundidad, los tipos de grúas que tiene, la capacidad en cantidad de barcos y si es de agua dulce o salada.

**Consigna**: 1. Construya el M.E.R. (20). 2. Realice las conversiones necesarias para obtener el modelo de tablas (15).

**Tablas propuestas**

| Tabla | Campos |
|:---|:---|
| Barco | @idBarco, nacionalidad, nombre, peso, calado, fechaBautismo, tipo |
| BarcoPasajeros | @idBarco, cantidadPasajeros |
| BarcoCarga | @idBarco, capacidad |
| Zona | @codZona |
| Coordenada | @codZona, @orden, latitud, longitud |
| Especie | @codEspecie, nombre |
| EspeciePermitida | @codZona, @codEspecie |
| Permiso | @idBarco, @codZona |
| Estadía | @idBarco, @codZona, @fecha |
| Puerto | @nombre, @país, profundidad, capacidadBarcos, tipoAgua |
| GrúaPorPuerto | @nombre, @país, @tipoGrúa |
| Atraque | @idBarco, @nombre, @país, @fecha |
| Movimiento | @idBarco, @nombre, @país, @fecha, @codMercadería, @operación, cantidad |
| Mercadería | @codMercadería, unidad, pesoPorM3 |

### Teoría (20 puntos)

| Afirmación | Respuesta |
|:---|:---|
| Siempre que sea posible, desearemos maximizar el ancho de salida de un módulo (*fan-out*) durante el proceso de diseño | **F**: es el de **entrada** (*fan-in*) |
| La amplitud del control es el número de subordinados inmediatos de un módulo | **V** |
| Los flujos de datos aferentes son un subconjunto de los elementos de datos aferentes | **F**. En 2002 la habían dado por verdadera |
| En un sistema Input-Driven todo el procesamiento se concentra en las ramas aferentes | **F**: sobre todo en las eferentes |
| La agregación es una abstracción a través de la cual las relaciones se tratan como entidades de nivel más alto | **V**. Es la agregación del modelo **entidad-relación**, no la de UML |
| El modelo relacional no permite atributos opcionales | **F** |
| El modelo de Entidad Relación siempre está en Tercera Forma Normal | **F** |
| Si la cardinalidad mínima de un atributo es 1 indica que el atributo es opcional | **F**: es obligatorio |
| Una entidad débil, es una entidad en la cual no puede identificarse una… | **clave primaria** |
| La forma de un diagrama de estructura es buena si es output driven | **F** |

> [!NOTE] La de los flujos aferentes
> Dos exámenes la corrigieron distinto. Con la definición del apunte, los *elementos* aferentes son el punto más abstracto de cada flujo de entrada: el elemento está en el flujo, no al revés. Por eso va **falso**.

## Segundo parcial 2002, tema 1

Original: [las dos hojas](../../material/examenes/2p-2002.pdf).

Se trata de un sistema de facturación que dispone básicamente de tres almacenes: CLIENTES, FACTURAS y CUOTAS. Cada cliente puede tener n facturas. Además por cada factura se generan n Cuotas (correspondiente a la forma en que piensa pagar el cliente esa factura) incluyendo el importe y la fecha de vencimiento de cada cuota. Lo que se necesita es una aplicación que muestre tres opciones.

a) Para generar el reporte de «Totales a cobrar por mes», en primer lugar el usuario deberá ingresar dos fechas, una de inicio y otra de finalización que condicionen el proceso a realizar. Se deberán acumular en forma mensual todos los vencimientos entre esas dos fechas, emitiendo en consecuencia los totales a cobrar por mes.

b) Para generar el informe «Detallado por cliente», en primer lugar el usuario deberá ingresar dos fechas, una de inicio y otra de finalización que condicionen el proceso a realizar. También deben acumularse todos los vencimientos entre esas dos fechas pero la impresión debe hacerse indicando un total por cada cliente procesado.

c) La tercer opción debe permitir generar un almacén de totales de un período previamente ingresado por el usuario. Los totales a guardar corresponden al acumulado del monto de cuotas impagas e importe correspondiente a la mora por cada cliente procesado. El porcentaje para realizar dicho cálculo se encuentra en el almacén de clientes.

| Almacén | Campos |
|:---|:---|
| Total | @CodCliente, Total_monto, Total_mora |
| Cliente | @CodCliente, Nombre, Domicilio, PorcentajexMora |
| Factura | @NroFact, CodCliente, Fecha, Total |
| Cuota | @NroFact, NroCuota, ImporteCuota, FechaVenc |

**Objetivo**: 1. Identificar flujos aferentes, eferentes y de transformación, y centros de transacción (5). 2. Derivar la estructura de programa, justificando (20). 3. Mejorarla con acoplamiento, cohesión y heurísticas (15).

**Una estructura posible**: el menú es un **centro de transacción** y cada opción, una rama.

```
Procesar cobranzas                        ← centro de transacción
├─ Obtener opción
├─ Emitir totales por mes
│  ├─ Obtener cuota del período  *
│  ├─ Acumular por mes
│  └─ Imprimir totales
├─ Emitir detalle por cliente
│  ├─ Obtener cuota del período  *
│  ├─ Buscar cliente             *
│  └─ Imprimir detalle
└─ Generar totales del período
   ├─ Obtener cuota impaga
   ├─ Buscar cliente             *
   ├─ Calcular mora
   └─ Grabar total
```

Los marcados con * los usan varias ramas: tienen **fan-in** alto. El período se pide una vez y se pasa como parámetro.

**Modelado de datos: Personal Quality** (MER, 20; tablas, 20). La empresa Personal Quality desea incorporar en su política de contratación criterios de calidad del personal basados en la medición de sus habilidades o capacidades.

- La empresa desea medir las habilidades intelectuales de todos sus empleados que no ocupan cargos directivos y además desea conocer las habilidades emocionales de sus directivos (por ejemplo, la capacidad de trabajo en grupo, la motivación, capacidad de liderazgo, etc.). De todas ellas se desea conocer: su código de identificación, su nombre y su descripción. Además, para cada habilidad emocional se desea conocer, lo que se ha denominado el umbral; es decir, el valor mínimo de cada habilidad por debajo del cual ningún empleado podrá ser directivo.
- Para llevar a cabo este estudio, Personal Quality ha contactado con el Emotional Skill Center quien le ha proporcionado una batería de Test. Cada habilidad está asociada a un conjunto de test que permiten medirla. Un test puede medir una única habilidad. Cada test se identifica por un nombre y debe tener asociado un conjunto de preguntas. Una pregunta solo puede pertenecer a un test.
- Cada empleado se identifica por un código interno. Además se quiere conocer el nombre, la dirección y un teléfono de contacto de cada empleado.

| Tabla propuesta | Campos |
|:---|:---|
| Empleado | @codEmpleado, nombre, dirección, teléfono, esDirectivo |
| Habilidad | @codHabilidad, nombre, descripción, tipo |
| HabilidadEmocional | @codHabilidad, umbral |
| Test | @nombre, codHabilidad |
| Pregunta | @idPregunta, texto, nombreTest |
| Medición | @codEmpleado, @codHabilidad, @fecha, valor |

**Teoría** (2 puntos cada una)

| Afirmación | Respuesta |
|:---|:---|
| La factorización implica: (a) la descomposición de una determinada tarea en una jerarquía de módulos partiendo de un módulo raíz y llegando a módulos atómicos que realizan tareas operativas; (b) la unión de uno o más módulos que presentan características similares y que al ser unidos logran una buena cohesión; (c) ninguna es correcta | Solo la **a**. En la hoja marcaron también la b, y se la tomaron como error |
| Durante el diseño de estructuras modulares, siempre que sea posible se desea maximizar el Fan-in de un módulo | **V**. Otra hoja dice «minimizar» y la da por verdadera: ahí está mal |
| Los flujos aferentes son un subconjunto de los elementos de datos aferentes | Corregida como **V**. En 2008, como F: ver la nota de arriba |
| Si analizamos la morfología de un sistema, cuando hablamos de número de niveles de la jerarquía, hablamos de …; cuando hablamos de la cantidad de módulos que tiene de ancho el diseño, hablamos de … | **Profundidad**; **amplitud** |
| Desde el punto de vista morfológico son deseables estructuras: input-driven; output-driven; ninguna de las anteriores | Corregida como **input-driven**; otra hoja, sin corregir, marca «ninguna». El apunte dice que un *output-driven* es en general menos eficiente, y que lo mejor es la **balanceada** |
| En un sistema Input-Driven todo el procesamiento se concentra en las ramas aferentes | **F** |
| Un dato secundario es un dato obtenido y actualizado a partir de movimientos externos | **F**: a partir de movimientos **internos** |
| El nivel de visión es el nivel más alto de abstracción que describe sólo partes de la base de datos completa | **V** |
| Los modelos lógicos basados en registros se utilizan para describir datos en los modelos conceptual y de visión | **F**: en los niveles conceptual y **físico** |
| Si la cardinalidad mínima de un atributo es 0 indica que el atributo es opcional | **V** |

## Segundo parcial 2002, tema 2

Original: [las dos hojas](../../material/examenes/2p-2002.pdf#page=3).

El proceso principal consiste en la generación de un almacén resumen por cliente sobre el consumo mensual telefónico. Un Cliente puede tener varios teléfonos de los cuales es el único titular y debe recibir una única factura por el total de los consumos de los diferentes teléfonos que utiliza. El total de pulsos utilizados por cada teléfono se encuentra en el almacén Tot_Llamadas. Las tarifas son diferentes según la categoría acordada para cada teléfono y según las llamadas sean de tipo urbana, interurbana, nacionales o internacionales. Las mismas se encuentran en el almacén Tarifas. Cada número de teléfono tiene un descuento a aplicar sobre el costo de las llamadas urbanas. El mismo deberá ser tenido en cuenta al momento de calcular el valor de este tipo de llamadas. Por finales se debe calcular el valor del IVA teniendo en cuenta el porcentaje que se encuentra en el campo Por_Iva del Cliente. El almacén resumen por cliente a generar deberá contener los totales en pulsos consumidos, como así también el total en dinero a pagar por cada tipo de llamada y el valor del IVA.

| Almacén | Campos |
|:---|:---|
| Teléfono | @Nro, dirección, descuento, Cod_cli, Categoría |
| Cliente | @Cod_cli, nombre, domicilio, Por_Iva |
| Tarifa | @Categoría, urbana, interurbana, nacionales, internacionales |
| Tot_Llamada | @nro, @año, @mes, pul_urbanos, pul_interurbanos, pul_nacionales, pul_internacionales |
| Total | @Cod_cli, @año, @mes, Tpul_urbanos, Tpul_interurbanos, Tpul_nacionales, Tpul_internacionales, Val_urbanos, Val_interurbanos, Val_nacionales, Val_internacionales, Val_IVA |

Para llevar a cabo el proceso en primer lugar se pedirá el ingreso del año y mes de proceso por parte del usuario, a fin de procesar solo los Totales de llamadas del período solicitado. Se propone realizar un apareo con el almacén de Teléfonos ordenado por Cod_cli y el almacén de Clientes. Por cada registro apareado se busca el total de llamadas en el almacén Tot_Llamadas a fin de acumular los pulsos. Se busca la tarifa correspondiente en el almacén de Tarifas y se procede al cálculo en dinero. En el caso de las llamadas urbanas se tiene en cuenta el descuento correspondiente al teléfono procesado. Por finales se calcula el valor correspondiente al porcentaje de IVA del Cliente.

**Objetivo**: los mismos tres puntos del tema 1.

```
Generar resumen mensual
├─ Obtener período válido
├─ Obtener cliente con su teléfono        ← aferente: el apareo
├─ Calcular consumo del teléfono          ← transformación central
│  ├─ Buscar total de llamadas
│  ├─ Buscar tarifa
│  └─ Valorizar llamadas
├─ Acumular en el cliente
├─ Calcular IVA
└─ Grabar total                           ← eferente
```

**Modelado de datos: rutas** (MER, 20; tablas, 20). Diseñar un esquema MER que recoja la organización de las rutas de todo el país.

- Se sabe que las rutas se identifican por un número y un ámbito es decir si son Nacionales o Provinciales, tienen un nombre.
- Las rutas se encuentran divididas en tramos, un tramo siempre pertenece a una única ruta y no puede cambiar de ruta, de cada tramo se desea conocer el km en el que se inicia y el km en el que culmina, adicionalmente una descripción y una fecha de inauguración.
- Existen una serie de zonas en las que se agrupan los tramos, cada uno de los cuales no puede pertenecer a más de una zona.
- Un tramo puede pasar por varios municipios, siendo un dato de interés el km del tramo por el que entra en dicho municipio y el km por el que sale.

| Tabla propuesta | Campos |
|:---|:---|
| Ruta | @número, @ámbito, nombre |
| Zona | @codZona, nombre |
| Tramo | @idTramo, número, ámbito, codZona, kmInicio, kmFin, descripción, fechaInauguración |
| Municipio | @codMunicipio, nombre |
| TramoPorMunicipio | @idTramo, @codMunicipio, kmEntrada, kmSalida |

*Tramo* podría ser una entidad débil de *Ruta*. Como no cambia de ruta, alcanza con la clave foránea.

## De los que solo queda una parte

- **2002, otro tema.** Se conserva el diagrama de flujo de datos (imprimir auditoría, parte de caja, estadística de compra de monedas), pero no el enunciado.
- **«Modelo parcial» 2011.** Queda una resolución a mano y una consigna: «Realice el diseño impreso y el diagrama de Warnier del reporte "Clases Asistidas" que se muestra en el escenario». Los módulos eran ingresar y validar el número de socio, buscar sus clases, verificar que la fecha sea del mes anterior, contar días asistidos, acumular la deuda y armar la cabecera, las líneas y el pie. Si alguien tiene el escenario, falta.

*Fuentes: segundo parcial 2002 (temas 1 y 2), segundo parcial 2008 y primer parcial 2015, en fotos del material de otros años; «Modelo primer parcial de Diseño 2017» y una resolución de estudiantes; apunte «Diseño Estructurado de Sistemas» (cátedra, hasta 2023).*
