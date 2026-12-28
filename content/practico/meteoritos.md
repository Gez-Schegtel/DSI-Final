---
title: "Modelo de final: Meteoritos"
corto: "Meteoritos"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este modelo
> Un objeto que pasa por **varias manos** hasta tener un resultado: es el mejor de la colección para practicar **máquina de estados**. El enunciado es literal, sin fecha. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado](../../material/examenes/escenarios.pdf#page=9).

**Ejercicio 1.** La Asociación Argentina de Astronomía desea implementar un sistema para el manejo de hallazgos de meteoritos en territorio argentino. En una reunión mantenida con el presidente de la entidad nos ha delineado las funcionalidades y características principales de dicho sistema:

- Disponibilidad web.
- Interfaz orientada a dispositivos móviles teniendo en cuenta las restricciones de carga y visualización.
- Cualquier persona puede reportar pero debe estar debidamente identificado.
- Los datos de fecha del hallazgo, coordenadas, foto, clasificación (al menos dos niveles), tamaño y peso son obligatorios.
- Solo aquellos hallazgos debidamente certificados por un especialista serán publicados en el sitio, por ello el reportador debe dejar fecha y hora para el contacto.
- El especialista hace un análisis inicial, si no puede tener un resultado concluyente, se puede derivar el aerolito al laboratorio de la asociación o a un laboratorio de alta complejidad para su estudio.
- Tanto el reportador como el personal de la entidad pueden realizar el seguimiento del análisis en las diferentes etapas.

Nota: El laboratorio de la Asociación puede sugerir también la derivación del aerolito a un laboratorio de alta complejidad. Al finalizar los análisis el meteorito es devuelto al reportador.

1. Modelado de casos de uso:

   a. Modelar los casos de uso encontrados utilizando para ello un Diagrama de Casos de Uso.

   b. Describir el caso de uso «Reportar Meteorito», incluyendo el camino estándar y al menos dos caminos alternativos significativos.

2. Realización del caso de uso «Reportar Meteorito»:

   a. Para cada clase identificada:

      i. Confeccionar la tarjeta CRC.

      ii. Especificar sus atributos y operaciones.

   b. Desarrollar el Diagrama de Clases de UML.

   c. Desarrollar el Diagrama de Secuencia de UML, para el camino estándar.

**Ejercicio 2.** Modele el ciclo de vida para el objeto «Meteorito». **(25)**

## La trampa del enunciado

> [!WARNING] La lista mezcla funciones con cómo tiene que ser el sistema
> «Disponibilidad web» e «interfaz orientada a dispositivos móviles» son **requisitos no funcionales**: no son casos de uso. Tampoco lo es «identificarse» adentro de *Reportar*: es una **precondición**, y el caso de uso aparte es *Autenticarse*.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Meteoritos](../../assets/diagramas/met-cu.svg)

- *Derivar meteorito* lo comparten el **especialista** y el **laboratorio**: lo dice la nota.
- *Consultar seguimiento* también lo comparten dos actores: hacen exactamente lo mismo.
- «Publicar» no es un caso de uso: el sistema lo hace **solo** cuando se certifica.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Reportar Meteorito»**

**Actor:** Reportador.

**Precondición:** el reportador está autenticado.

**Poscondición:** el hallazgo queda registrado, con todos los datos obligatorios y una fecha de contacto.

**Camino estándar**

1. El reportador indica que quiere reportar un meteorito.
2. El sistema muestra las clasificaciones y solicita la fecha del hallazgo, las coordenadas, la foto, el tamaño y el peso.
3. El reportador ingresa los datos y elige los dos niveles de clasificación.
4. El sistema verifica que los datos estén completos y que el lugar esté en territorio argentino, y solicita una fecha y una hora para el contacto.
5. El reportador ingresa la fecha y la hora.
6. El sistema muestra el resumen.
7. El reportador confirma.
8. El sistema registra el hallazgo e informa el número para seguirlo.

**Caminos alternativos**

**4.a Falta un dato obligatorio**

1. El sistema informa qué dato falta y conserva los demás.
2. El reportador lo completa.
3. Ir a 4.

**4.b Las coordenadas están fuera del territorio argentino**

1. El sistema informa que solo recibe hallazgos en la Argentina.
2. El reportador corrige las coordenadas.
3. Ir a 4.

## 2a. Tarjetas CRC

![Tarjetas CRC de Meteorito, Clasificacion y Persona](../../assets/diagramas/met-crc.svg)

Acá piden la tarjeta de **cada** clase. Las que faltan son cortas: `Analisis` (conocer su fecha, su resultado y si es concluyente) y `Laboratorio` (conocer su nombre y si es de alta complejidad).

## 2b. Diagrama de clases

![Clases que realizan «Reportar Meteorito»](../../assets/diagramas/met-clases.svg)

- `Clasificacion` se asocia **consigo misma**: cada nivel contiene a los de abajo. Con dos clases (`Nivel1` y `Nivel2`) no se podría agregar un tercero, y el enunciado dice «**al menos** dos».
- `Analisis` puede haber hasta tres: el inicial, el del laboratorio propio y el de alta complejidad. Por eso es una lista, no un atributo.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Reportar Meteorito»](../../assets/diagramas/met-secuencia.svg)

**`ref` Registrar meteorito**

![Registrar el meteorito](../../assets/diagramas/met-ref-registrar.svg)

- `datos` agrupa la fecha, las coordenadas, la foto, el tamaño y el peso. Escribilo en una nota al margen.
- `rep` es la persona autenticada.

## Ejercicio 2: ciclo de vida del Meteorito

![Máquina de estados del objeto «Meteorito»](../../assets/diagramas/met-estados.svg)

| Decisión | Por qué |
|:---|:---|
| «En análisis» es un estado **compuesto** | *Certificar* y *descartar* pueden pasar en cualquiera de los tres lugares. Con una flecha desde el borde alcanza |
| `[no concluyente]` es una **guarda** | Se deriva solo si el análisis no alcanzó |
| `/ publicar en el sitio` es el **efecto** | Ocurre al certificar, no es otro estado |
| Los dos finales pasan por «Devuelto» | «Al finalizar los análisis el meteorito es devuelto al reportador», sea cual sea el resultado |

## Autocorrección

- [ ] Los requisitos no funcionales no aparecen como casos de uso
- [ ] La clasificación admite más de dos niveles
- [ ] El laboratorio propio puede derivar al de alta complejidad
- [ ] Todos los caminos de la máquina llegan al estado final
- [ ] Los estados son situaciones, no acciones

*Fuentes: «Escenario 10» del documento «Escenarios - Diseño de Sistemas», de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
