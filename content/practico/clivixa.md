---
title: "Final de 2014: CLIVIXA, pagos a proveedores"
corto: "CLIVIXA, 2014"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> Un proceso con **dos personas** (una prepara, otra autoriza), un cálculo con **reglas** (las retenciones) y cuatro alternativos para enumerar. El enunciado es la transcripción de una foto del examen. En la hoja original había además un diagrama de casos de uso y una descripción **para corregir**, que no se conservaron. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/escenarios.pdf#page=8).

**Ejercicio 1.** El Lic. Nicolás Gutiérrez, actual Director de Asuntos Institucionales de la corporación CLIVIXA, nos convoca a una reunión de trabajo, telefónicamente nos anticipa que el objetivo de la misma es exponer un problema común a las empresas que componen el conglomerado, relacionado con la atención a sus proveedores.

La corporación maneja nueve compañías dedicadas a los rubros de energía, infraestructura y servicios, y cuentan con una gran cantidad de proveedores a nivel nacional e internacional. Durante la primera reunión mantenida con el Lic. Gutiérrez y dos subgerentes, se ha expresado que en la mayoría de estas empresas se presentan inconvenientes para la atención de los proveedores, especialmente en lo referido a los pagos, comprobantes e impuestos derivados. Para ayudar a mitigar estos problemas han decidido encarar una reingeniería de los procesos involucrados integrando la operatoria, y contemplando los siguientes aspectos:

- Las empresas de la corporación realizan compras de bienes o contratación de servicios a sus proveedores, por los cuales se emite una factura que debe ser abonada dentro de los plazos acordados.
- Los medios de pagos pueden ser efectivo, cheque o transferencia, pudiendo involucrar una o más facturas.
- Si la empresa (compradora) es agente de retención (de AFIP o ATP), al pago se le pueden aplicar varias retenciones (IVA, Ganancias, IIBB) de acuerdo con el monto, generando además los comprobantes correspondientes.
- El gerente administrativo de cada empresa suele ser el decisor en el proceso de pagos de facturas.
- Por cada pago percibido, el proveedor debe extender un recibo.

El sistema en cuestión deberá atender a los aspectos mencionados, considerando además que:

- El sitio web prestará servicio a todas las empresas y sus proveedores, por lo tanto se debe asegurar la privacidad comercial entre las partes involucradas, proveyendo un nivel de seguridad adecuado al perfil de cada persona.
- Será necesario contar con las prestaciones correspondientes para brindar al sistema la información relacionada con los proveedores y sus pagos, esta tarea suele estar vinculada a un auxiliar administrativo en cada empresa.
- Los proveedores, por su parte, podrán acceder a la información de pagos (pendientes y realizados) contando con la posibilidad de imprimir comprobantes en línea y hacer reclamos por irregularidades.
- La gerencia administrativa de la empresa tendrá acceso a diferentes reportes relacionados con pagos y autorizará los pagos.

Para el escenario planteado debe:

1. Corregir y completar el diagrama de casos de uso propuesto. **(10)**
2. Corregir y completar la descripción del CU «Programar pago a proveedor», enumere al menos 4 caminos alternativos y describa el más significativo. **(15)**
3. Realizar el caso de uso «Programar pago a proveedor»:

   a. Confeccionar 3 tarjetas CRC. **(10)**

   b. Desarrollar el diagrama de clases UML, especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(30)**

**Ejercicio 2.** Considere el procedimiento `Recortar`, el que recibe una cadena de texto como entrada y devuelve otra cadena de texto sin espacios a la izquierda, a la derecha o a ambos lados. Analice el procedimiento según la complejidad de la interfaz. Justifique cada alternativa. **(15)**

a) `Recortar(param, txtSalida)` donde `param` está compuesto por dos campos: `txtEntrada` y `estiloRecorte`.

b) `Recortar(param1, param2)` donde `param1` es el texto de entrada y `param2` es el texto de salida; en este caso `estiloRecorte` se toma de una variable de entorno común.

c) `Recortar(txtEntrada, estiloRecorte, txtSalida)`.

## La trampa del enunciado

> [!WARNING] Programar no es pagar, ni autorizar
> El auxiliar **programa**, el gerente **autoriza** y recién después se paga. Son tres momentos y dos personas. *Programar pago* termina cuando el pago queda registrado y **pendiente de autorización**. Si en la secuencia aparece el banco transfiriendo plata, te pasaste del caso de uso.

## 1. Diagrama de casos de uso

![Diagrama de casos de uso de CLIVIXA](../../assets/diagramas/cli-cu.svg)

- «Asegurar la privacidad» es un **requisito no funcional**: no va como caso de uso. Se cumple porque cada uno ve lo suyo después de *Autenticarse*.
- **AFIP** y **ATP** no son actores: el enunciado las nombra como origen de la regla, no como sistemas que contestan algo.

## 2. Descripción del caso de uso

**Descripción de caso de uso: «Programar pago a proveedor»**

**Actor:** Auxiliar administrativo.

**Precondición:** el auxiliar está autenticado en su empresa. Hay facturas cargadas.

**Poscondición:** el pago queda registrado como pendiente de autorización, con sus facturas y sus retenciones, y el gerente administrativo avisado.

**Camino estándar**

1. El auxiliar indica que quiere programar un pago.
2. El sistema muestra los proveedores a los que la empresa les debe.
3. El auxiliar elige un proveedor.
4. El sistema muestra las facturas pendientes de ese proveedor, con su importe y su vencimiento, y los medios de pago.
5. El auxiliar elige una o más facturas, el medio de pago y la fecha.
6. El sistema calcula las retenciones que corresponden y muestra el resumen con el total, las retenciones y el neto.
7. El auxiliar confirma.
8. El sistema registra el pago como pendiente de autorización, avisa al gerente administrativo e informa el número.

**Caminos alternativos**

- 2.a La empresa no tiene facturas pendientes.
- 5.a La fecha elegida es posterior al vencimiento de una factura.
- 5.b Se eligió transferencia y el proveedor no tiene una cuenta cargada.
- 6.a La empresa no es agente de retención.
- 7.a El auxiliar quiere cambiar las facturas elegidas.

**5.a La fecha elegida es posterior al vencimiento de una factura**

1. El sistema informa qué facturas se pagarían fuera de término.
2. El auxiliar cambia la fecha.
3. Ir a 6.

## 3a. Tarjetas CRC

![Tarjetas CRC de Pago, Factura y Empresa](../../assets/diagramas/cli-crc.svg)

## 3b. Diagrama de clases

![Clases que realizan «Programar pago a proveedor»](../../assets/diagramas/cli-clases.svg)

- `Pago` **0..1 — 1..\*** `Factura`: un pago puede cancelar varias facturas, y una factura pendiente todavía no tiene pago.
- `TipoRetencion` guarda la **regla** (alícuota y monto mínimo). `Retencion` guarda **lo que se descontó** en ese pago, con su comprobante.
- `9` y `3` son multiplicidades exactas que da el enunciado: las compañías y los medios de pago.
- `Recibo` es **0..1**: llega después de cobrar.

## 3c. Diagrama de secuencia

![Secuencia del camino estándar de «Programar pago a proveedor»](../../assets/diagramas/cli-secuencia.svg)

**`ref` Buscar proveedores con deuda**

![Buscar los proveedores a los que la empresa les debe](../../assets/diagramas/cli-ref-proveedores.svg)

**`ref` Buscar facturas pendientes**

![Buscar las facturas pendientes de un proveedor](../../assets/diagramas/cli-ref-facturas.svg)

**`ref` Calcular retenciones**

![Calcular las retenciones que corresponden](../../assets/diagramas/cli-ref-retenciones.svg)

**`ref` Registrar pago**

![Registrar el pago con sus facturas y sus retenciones](../../assets/diagramas/cli-ref-registrar.svg)

- `emp` es la empresa del auxiliar autenticado: así nadie ve los datos de otra compañía.
- Las dos búsquedas recorren las **mismas** facturas, y las hace `Empresa`, que es quien las tiene. Con poco tiempo, dibujá una y aclará que la otra es igual.
- El `opt` de afuera es «si es agente de retención»; el de adentro, «de acuerdo con el monto».

## Ejercicio 2: complejidad de la interfaz

> [!NOTE] Fuera del programa 2026
> Este tema es de diseño estructurado, que ya no figura en el programa. Queda porque el examen lo pedía. La teoría está en [diseño estructurado](../examenes/diseno-estructurado.md).

La complejidad depende de la **cantidad** de información, de su **accesibilidad** y de su **estructura**.

| Alternativa | Análisis |
|:---|:---|
| a) `Recortar(param, txtSalida)` | Son dos parámetros, pero **tres** datos. `param` es **indirecto** (hay que abrir el registro para saber qué lleva) y **oscuro** (el nombre no dice nada). El que llama tiene que armar un registro solo para esto |
| b) `Recortar(param1, param2)` | La **peor**. Parece la más simple, pero le falta un dato: `estiloRecorte` sale del **entorno común**. El resultado depende de algo que no se ve en la llamada, y cualquier módulo lo puede cambiar. Los nombres también son oscuros |
| c) `Recortar(txtEntrada, estiloRecorte, txtSalida)` | La **mejor**. Los tres datos son **directos**, **locales** y **obvios**: con leer la llamada se entiende qué entra, cómo se recorta y qué sale |

Tener menos parámetros no siempre es más simple: b) tiene dos y es la más difícil de entender.

## Autocorrección

- [ ] El pago queda pendiente de autorización
- [ ] Hay cuatro alternativos enumerados y uno descripto
- [ ] La regla de la retención está separada de la retención aplicada
- [ ] Un pago puede tener varias facturas
- [ ] La privacidad no aparece como caso de uso

*Fuentes: final de 2014, «Escenario 9» del documento «Escenarios - Diseño de Sistemas», de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
