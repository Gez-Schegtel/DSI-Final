---
title: "Final de 2015: Sonrisa Feliz"
corto: "Sonrisa Feliz, 2015"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué agrega este final
> Dos cosas parecidas que se guardan distinto (trabajos **en un diente** y trabajos **generales**): es el caso para mostrar **herencia bien usada**. También pide un **informe impreso con su Warnier**. El enunciado y los puntos son los de la hoja del examen. El año se lee mal en la foto (2015 o 2016) y la carpeta lo llama «Final 2016». La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [enunciado y una resolución de estudiantes](../../material/examenes/final-sonrisa-feliz.pdf).

La clínica «Sonrisa Feliz» requiere llevar un registro del tratamiento que realizan a los pacientes que asisten a su clínica. Un paciente puede solicitar turno por teléfono o personalmente. En cualquiera de los casos se deberá indicar nombre y apellido, DNI y odontólogo con el que se atenderá. Al concurrir al turno la secretaria deberá completar los datos del paciente, en caso de que sea la primera vez que asista: fecha de nacimiento, dirección, obra social y número de afiliado. La consulta de los pacientes en algunos casos se autoriza online.

El odontólogo que atiende la consulta deberá completar el odontograma inicial con los trabajos a realizar. Para realizar esto, deberá mostrarse una imagen del odontograma con cada uno de los dientes y sus posiciones. Una vez que se selecciona el diente y su posición deberá seleccionarse el trabajo a realizar: caries, superficie sellada, corona adaptada, amalgama, endodoncia, resina, etc. Al seleccionar el trabajo a realizar deberá mostrarse el monto del trabajo. Puede realizarse trabajos adicionales tales como flúor o limpieza en donde no se indica diente por diente sino en general. Para estos casos deberá indicarse la cantidad de veces que debe realizarse (una vez, dos veces, cada vez que vaya a consulta, etc). En caso de que el paciente sea mujer deben agregarse los siguientes datos: si está embarazada, de cuántos meses, si toma algún medicamento, si tiene presión alta. Una vez finalizada esta operatoria deberá imprimirse una copia del odontograma para la autorización correspondiente. En las posteriores consultas se deberá ir actualizando el odontograma con los trabajos realizados.

La secretaria mensualmente deberá generar los informes de los trabajos realizados, en la cual deberá seleccionar el odontólogo y el informe deberá estar discriminado por obra social, indicando la fecha de la primera consulta, de cada trabajo realizado el monto; mostrando total por obra social y monto total del odontólogo. Este informe debe ser entregado al Colegio de Odontólogos para el cobro de los profesionales. El director de la clínica requiere mensualmente informes sobre la cantidad de pacientes nuevos y montos de los trabajos realizados por odontólogo.

**Consigna.** Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de uso pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso «Agregar odontograma inicial», incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso «Agregar odontograma inicial»:

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(28)**

**Ejercicio 2.** Realizar el layout y diagrama de Warnier del informe que se debe entregar al Colegio de Odontólogos mensualmente. **(16)**

## La trampa del enunciado

> [!WARNING] El flúor no tiene diente
> Si ponés `diente` y `cara` en el ítem del odontograma, para el flúor quedan vacíos. Y si ponés `cantidadDeVeces`, sobra en la amalgama. Son **dos tipos de ítem** con algo en común (fecha, monto y trabajo) y algo propio. Ahí la herencia se justifica: cada subclase **agrega** un dato.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de Sonrisa Feliz](../../assets/diagramas/son-cu.svg)

- El **paciente** no es actor: pide el turno por teléfono o en persona, y quien usa el sistema es la **secretaria**.
- La **obra social** sí: «se autoriza online» es una interacción con otro sistema.
- *Agregar odontograma inicial* y *Actualizar odontograma* son dos casos de uso. Empiezan distinto: el primero, de cero.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Agregar odontograma inicial»**

**Actor:** Odontólogo.

**Precondición:** el odontólogo está autenticado. El paciente tiene turno y sus datos completos.

**Poscondición:** el paciente tiene su odontograma con los trabajos a realizar, y hay una copia impresa para autorizar.

**Camino estándar**

1. El odontólogo indica que quiere agregar un odontograma.
2. El sistema muestra sus pacientes del día que todavía no lo tienen.
3. El odontólogo elige al paciente.
4. El sistema muestra los datos del paciente, los dientes con sus posiciones y los trabajos disponibles.
5. El odontólogo elige un diente, una posición y un trabajo.
6. El sistema muestra el monto del trabajo y el total acumulado. *(Los pasos 5 y 6 se repiten por cada trabajo.)*
7. El odontólogo indica que terminó con los dientes.
8. El sistema muestra los trabajos generales.
9. El odontólogo elige los trabajos generales y la cantidad de veces de cada uno.
10. El sistema muestra el odontograma completo con el total.
11. El odontólogo confirma.
12. El sistema registra el odontograma e imprime la copia para la autorización.

**Caminos alternativos**

**4.a La paciente es mujer**

1. El sistema solicita si está embarazada y de cuántos meses, si toma algún medicamento y si tiene presión alta.
2. El odontólogo ingresa los datos.
3. Ir a 5.

**9.a El paciente no necesita trabajos generales**

1. El odontólogo indica que no corresponde ninguno.
2. Ir a 10.

## 2a. Tarjetas CRC

![Tarjetas CRC de Odontograma, Paciente y Trabajo](../../assets/diagramas/son-crc.svg)

## 2b. Diagrama de clases

![Clases que realizan «Agregar odontograma inicial»](../../assets/diagramas/son-clases.svg)

- `Item` es **abstracta**: no existe un ítem que no sea dental ni general.
- `DatosMujer` está aparte con **0..1**: esos cuatro datos solo se le piden a las pacientes mujeres. Una subclase `PacienteMujer` también estaría bien, porque **agrega** atributos. Una subclase «embarazada», no: es algo que empieza y termina.
- `monto` se copia en el ítem aunque `Trabajo` ya tenga precio. Si mañana cambia el precio, lo que se cobró no cambia.
- `realizado` permite que el mismo odontograma sirva para las consultas siguientes.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Agregar odontograma inicial»](../../assets/diagramas/son-secuencia.svg)

**`ref` Buscar pacientes del día sin odontograma**

![Buscar los pacientes del día que todavía no tienen odontograma](../../assets/diagramas/son-ref-pacientes.svg)

**`ref` Registrar odontograma**

![Registrar el odontograma con sus ítems](../../assets/diagramas/son-ref-registrar.svg)

- El monto se le pide al **Trabajo** cada vez que se elige uno: es lo que dice el enunciado.
- *Buscar pacientes del día* es un filtro: recorre los turnos del odontólogo y deja a quienes no tienen odontograma. `od` es el odontólogo autenticado.
- `LD` junta los trabajos en los dientes y los generales. Nada se guarda hasta que el odontólogo confirma.
- Imprimir lo hace el propio **Odontograma**, que tiene todo lo que hay que imprimir.

## Ejercicio 2: informe para el Colegio de Odontólogos

![Diseño impreso del informe para el Colegio de Odontólogos](../../assets/diagramas/son-papel.svg)

![Warnier del informe para el Colegio de Odontólogos](../../assets/diagramas/son-warnier.svg)

- La **obra social** es el corte de control: lleva encabezado y total.
- El **odontólogo** va en la cabecera: el informe es de uno solo, el que se eligió. Su total es el total general.
- El layout y el Warnier tienen que decir **lo mismo**: cada dato del papel es una hoja del diagrama.

## Extra: la pantalla del odontograma

Este examen no la pide, pero otros sí («diseñe las pantallas involucradas»).

![Pantalla para cargar el odontograma](../../assets/diagramas/son-pantalla.svg)

| Decisión | Por qué |
|:---|:---|
| Los dientes van en dos filas, con su número | Es como los mira un odontólogo: usa el modelo que ya conoce |
| Primero el diente y la cara, después el trabajo | Sigue el orden del enunciado y de la consulta |
| El monto aparece **antes** de agregar | Lo pide el enunciado y evita correcciones |
| La tabla de abajo tiene *Quitar* en cada fila | Se puede deshacer sin empezar de nuevo |
| Obra social siempre a la vista | De ahí depende la autorización |

## Autocorrección

- [ ] El paciente no figura como actor
- [ ] Los trabajos generales no tienen diente
- [ ] El monto se muestra al elegir cada trabajo
- [ ] El odontograma se imprime al final
- [ ] El informe tiene total por obra social y total del odontólogo
- [ ] La herencia tiene subclases que agregan algo

*Fuentes: foto del examen («Escenario 11» del documento «Escenarios - Diseño de Sistemas») y transcripción de la carpeta «Final 2016», de la carpeta «Material para final» que comparten los estudiantes; convenciones de la cátedra (guías 3 y 4, 2026).*
