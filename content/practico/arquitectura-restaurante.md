---
title: "Caso resuelto: arquitectura del restaurante"
corto: "Arquitectura de un restaurante"
subtitle: "Práctico"
---

> [!IMPORTANT] Para qué sirve este caso
> En el TPI 2026 la cátedra pide **elegir una arquitectura y mostrar dos vistas**. En el oral ya preguntaron «cómo se representa una arquitectura» y «qué vistas hay». Este ejercicio te da el ejemplo para contestar. La resolución es **propia**; la cátedra no publicó la suya.

## Enunciado

Un restaurante quiere desarrollar un sistema en línea para gestionar reservas de mesas y pedidos anticipados de comida. Los clientes deben poder:

- Ver disponibilidad de mesas.
- Reservar una mesa en un horario específico.
- Hacer pedidos de comida anticipados.
- Recibir confirmaciones y notificaciones.

Para garantizar escalabilidad y mantenimiento eficiente, se decide utilizar una arquitectura de microservicios.

Desarrolle la vista de componentes y conectores, la vista de módulos y la vista de asignación.

## Primero, dividir por capacidad de negocio

Un microservicio no es «uno por tabla» ni «uno por pantalla». Es una **capacidad del negocio** que un equipo puede desarrollar y desplegar **sola**.

| Servicio | De qué se ocupa | Qué datos son suyos |
|:---|:---|:---|
| **reservas** | Mesas, horarios, disponibilidad | Mesas, reservas |
| **pedidos** | Pedidos anticipados y su estado | Pedidos |
| **menú** | Platos, precios, qué hay hoy | Platos |
| **clientes** | Registro, ingreso, contacto | Clientes |
| **notificaciones** | Confirmaciones y recordatorios | Ninguno del negocio |

## Vista de componentes y conectores

**Responde:** ¿qué hay **en ejecución** y cómo se comunica?

![Vista de componentes y conectores del restaurante](../../assets/diagramas/rest-cyc.svg)

**Decisiones**

- El **API Gateway** es la única puerta de entrada: autentica y dirige cada pedido.
- Cada servicio tiene **su propia base**. Nadie lee la base de otro: se le pregunta.
- Hay **dos tipos de conector**. REST cuando el cliente necesita la respuesta **ya** (¿hay mesa?). Eventos cuando no (mandar el correo).
- *Reservas* **no conoce** a *notificaciones*. Publica `ReservaConfirmada` y sigue. Si el correo está caído, la reserva se hace igual.

> [!TIP] Para razonar sobre…
> **Rendimiento** y **disponibilidad**: ¿qué pasa si un servicio se cae?, ¿dónde se forma el cuello de botella?

## Vista de módulos

**Responde:** ¿qué **código** hay que construir y quién depende de quién?

![Vista de módulos del restaurante](../../assets/diagramas/rest-modulos.svg)

**Decisiones**

- La flecha punteada significa **«usa»**: si cambia el de la punta, puede romperse el de la cola.
- Ningún servicio usa el código de otro. Lo único compartido es **eventos**: el formato de los mensajes.
- Adentro de cada servicio hay **capas**. El **dominio** no depende de nada: la infraestructura implementa sus interfaces. Es **inversión de dependencias** ([SOLID](../teoria/3.3-solid-y-grasp.md)).

> [!TIP] Para razonar sobre…
> **Modificabilidad**: si cambio el proveedor de correo, ¿cuántos módulos toco? Uno.

## Vista de asignación

**Responde:** ¿**dónde** corre cada cosa y **quién** la hace?

![Vista de asignación del restaurante, como despliegue](../../assets/diagramas/rest-asignacion.svg)

**Decisiones**

- *Reservas* y *pedidos* llevan más copias (**×3**) porque concentran la demanda del fin de semana. Eso es **escalar por partes**: en un monolito habría que copiar todo.
- Un solo servidor de bases con **cuatro esquemas separados** alcanza para un restaurante. Siguen siendo bases independientes desde el punto de vista lógico.

**La asignación de trabajo también es parte de esta vista:**

| Equipo | Módulos |
|:---|:---|
| Salón | reservas |
| Cocina | menú, pedidos |
| Plataforma | gateway, clientes, notificaciones |

## Las tres vistas, comparadas

| | Módulos | Componentes y conectores | Asignación |
|:---|:---|:---|:---|
| **Un elemento es** | Una unidad de **código** | Algo **en ejecución** | Software **puesto en** otra cosa |
| **La línea significa** | «usa», «es parte de» | Una comunicación | «corre en», «lo hace» |
| **«reservas» aparece** | **Una** vez | Una por instancia en ejecución | Con su nodo y su equipo |

> [!WARNING] El error más común
> Dibujar el mismo diagrama tres veces con otro título. Prueba rápida: si en la vista de módulos hay una **base de datos** o un **servidor**, te equivocaste de vista.

## ¿Eran necesarios los microservicios?

Si te lo preguntan en el oral, mostrá criterio:

- **A favor:** la demanda es despareja (se escala solo lo necesario) y se despliega un servicio sin detener el resto.
- **En contra:** para **un** restaurante es mucha complejidad: red, datos repartidos, consistencia **eventual**, más cosas para monitorear.
- **Respuesta honesta:** «el enunciado lo fija por escalabilidad y mantenimiento. Si fuera un solo local, empezaría con un **monolito modular** con estos mismos módulos y separaría servicios cuando haga falta.»

*Fuentes: «Ejercicio 1: Restaurante – Arquitectura» (cátedra, 2026); consigna del TPI 2 (2026); Bass c. 1 y 3 (estructuras y vistas); Lewis y Fowler,* Microservices *(2014); teoría en [4.1](../teoria/4.1-arquitectura-de-software.md) y [4.2](../teoria/4.2-arquitecturas-distribuidas.md).*
