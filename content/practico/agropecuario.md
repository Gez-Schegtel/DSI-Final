---
title: "Final de agosto de 2022: Agropecuario+"
corto: "Agropecuario+, ago. 2022"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> **Tres empresas** distintas que usan el mismo sistema y una **búsqueda con varios filtros** que hay que recorrer objeto por objeto. El enunciado es literal, con sus puntos. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/final-agropecuario.pdf) y [una resolución de estudiantes](../../material/examenes/final-agropecuario.pdf#page=2).

Desde la empresa Agropecuario+ se requiere realizar un sistema que permita realizar el seguimiento completo de las cargas realizadas en sus diferentes campos adheridos a la empresa. Esta aplicación relaciona las empresas agropecuarias, de faenado y empresas de transporte. Cada una de las empresas adheridas deberá registrarse en el sistema, consignando los datos que lo identifican y que pueden ser validados a través de la AFIP. Por el lado de las empresas de transporte podrán agregar los camiones con los cuales cuenta para realizar los traslados. Deberá indicar características de los camiones, como por ejemplo si son simples o dobles, cantidad de animales que pueda cargar, patente, datos del conductor, provincias a las que puede realizar el transporte, entre otros.

Las empresas agropecuarias podrán realizar las búsquedas de los transportes disponibles para realizar el envío con criterios tales como: cantidad que desea enviar, el lugar de destino, etc. Una vez seleccionada la empresa de transporte y acordado el traslado, esto incluye el día y la hora en la que se va a realizar la carga, se informa a la empresa de destino los datos del traslado. La empresa de origen deberá informar, también desde la aplicación la cantidad de animales efectivamente cargados y alguna observación si fuera necesario. Es importante en este punto, tener cargada la información de los permisos para movilizar animales tales como la guía de traslado que se obtiene a través de la ATP.

Realizada la carga, las empresas involucradas (empresa de origen, de destino y de transporte) en la operación podrán realizar el seguimiento del transporte hasta su llegada a destino.

Cuando la carga llega a su destino, la empresa que recibe debe informar los animales que recibió, el estado de estos, y cualquier otra observación que crea necesaria.

El camionero que realiza el traslado podrá incorporar cualquier novedad que surja en el camino, situaciones tales como retraso por corte de ruta, problemas con la documentación a presentar, entre otras.

**Consigna.** Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de uso pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso «Contratar empresa de traslado», incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso «Contratar empresa de traslado»:

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(28)**

3. Diseñe las pantallas involucradas en la contratación de la empresa de traslado. **(16)**

## La trampa del enunciado

> [!WARNING] Se elige una empresa, pero lo que viaja es un camión
> El caso de uso se llama «Contratar **empresa**», pero la capacidad y las provincias son del **camión**. Si buscás empresas, no podés contestar «¿lleva 40 animales a Santa Fe?». La búsqueda devuelve **camiones**, y cada uno dice de qué empresa es.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Agropecuario+](../../assets/diagramas/agro-cu.svg)

- Las tres empresas son **actores distintos** porque hacen cosas distintas. *Realizar seguimiento* lo comparten las tres.
- **AFIP** y **ATP** son sistemas externos: validan los datos y dan la guía.
- **Camionero** es un actor aparte: carga las novedades desde el camino.
- Una solución que circuló entre estudiantes separa *Validar empresa* con `«include»` desde *Registrar empresa*. También se acepta: es un paso obligatorio.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Contratar empresa de traslado»**

**Actor:** Empresa agropecuaria.

**Precondición:** la empresa está autenticada. Hay empresas de transporte con camiones cargados.

**Poscondición:** el traslado queda registrado, con el camión comprometido para esa fecha y la empresa de destino avisada.

**Camino estándar**

1. La empresa agropecuaria indica que quiere contratar un traslado.
2. El sistema solicita la cantidad de animales, la empresa de destino y el día y la hora de la carga.
3. La empresa ingresa esos datos.
4. El sistema busca los camiones que pueden llevar esa cantidad a la provincia de destino y están libres en esa fecha, y los muestra con su empresa de transporte.
5. La empresa elige un camión.
6. El sistema muestra el resumen del traslado.
7. La empresa confirma.
8. El sistema registra el traslado, informa los datos a la empresa de destino y muestra el número de traslado.

**Caminos alternativos**

**4.a No hay camiones que cumplan todas las condiciones**

1. El sistema informa que no encontró camiones y sugiere cambiar la fecha o dividir la carga.
2. La empresa cambia los datos.
3. Ir a 4.

**7.a Otra empresa contrató el camión mientras se revisaba el resumen**

1. El sistema informa que el camión ya no está disponible para esa fecha.
2. Ir a 4.

## 2a. Tarjetas CRC

![Tarjetas CRC de Camion, EmpresaTransporte y Traslado](../../assets/diagramas/agro-crc.svg)

## 2b. Diagrama de clases

![Clases que realizan «Contratar empresa de traslado»](../../assets/diagramas/agro-clases.svg)

- `Traslado` tiene **dos** asociaciones con `Empresa`, y por eso llevan nombre: *origen* y *destino*.
- `EmpresaTransporte` **hereda** de `Empresa` porque agrega algo propio: los camiones. La agropecuaria y la de faena no agregan nada, así que quedan como un valor de `tipo`. Una subclase vacía es lo que la cátedra marca como «¿por qué hace herencia?».
- `Provincia` es una clase: la comparten muchos camiones y muchas empresas.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Contratar empresa de traslado»](../../assets/diagramas/agro-secuencia.svg)

**`ref` Buscar camiones disponibles**

![Buscar los camiones que cumplen las condiciones](../../assets/diagramas/agro-ref-buscar.svg)

**`ref` Registrar traslado**

![Registrar el traslado](../../assets/diagramas/agro-ref-registrar.svg)

- La búsqueda tiene **dos `loop`**, uno adentro del otro: por empresa y por camión.
- Cada pregunta se la hace a quien sabe: el **camión** conoce su capacidad, sus provincias y sus traslados.
- `ori` es la empresa autenticada; no se le pide.
- El aviso sale por una **pasarela de correo**: es un sistema externo.
- Siglas: `LD` empresas de destino, `LC` camiones que cumplen.

## 3. Pantallas

![Pantalla para elegir el camión](../../assets/diagramas/agro-pantalla.svg)

| Decisión | Por qué |
|:---|:---|
| Los datos de la búsqueda quedan arriba, con *Cambiar* | No hay que volver atrás para acordarse de qué se pidió |
| Se muestran solo los camiones que **sirven** | Previene elegir uno que no puede hacer el viaje |
| Una tabla con la capacidad a la vista | Permite comparar, que es lo que se hace en este paso |
| Botones de opción | Se elige **uno** |
| «Paso 2 de 3» | Dice dónde está y cuánto falta |

Faltan la del **paso 1**, el formulario con cantidad, destino (lista), día y hora, y la del **paso 3**, el resumen con *Contratar traslado*. Después, una de confirmación con el número.

## Autocorrección

- [ ] AFIP y ATP están afuera del sistema
- [ ] La capacidad y las provincias son del camión
- [ ] `Traslado` conoce el origen, el destino y el camión
- [ ] La secuencia filtra con `loop`
- [ ] Se avisa a la empresa de destino
- [ ] Hay una pantalla por cada interacción de la descripción

*Fuentes: examen final práctico de agosto de 2022 («FINAL2022»), de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
