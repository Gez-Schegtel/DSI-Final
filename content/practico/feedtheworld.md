---
title: "Primer parcial 2022: FeedTheWorld"
corto: "1.º de 2022: FeedTheWorld"
subtitle: "Parciales prácticos"
---

> [!IMPORTANT] Qué se practica
> Un diagrama de clases donde **faltan datos a propósito**, una consulta con filtro y pantallas para el **celular**. El enunciado es literal. La solución es propia, no la corrigió la cátedra.

## Enunciado

Original: [foto del enunciado](../../material/examenes/1p-2022-feedtheworld.pdf). De estudiantes: [clases](../../material/examenes/1p-2022-feedtheworld.pdf#page=2), [secuencia](../../material/examenes/1p-2022-feedtheworld.pdf#page=3), [pantallas](../../material/examenes/1p-2022-feedtheworld.pdf#page=4) y [otra resolución](../../material/examenes/1p-2022-feedtheworld.pdf#page=5).

FeedTheWorld es una empresa emergente cuya misión es reducir el desperdicio de comida en el mundo, esta idea surgió cuando sus dos socios descubrieron la cantidad de comida que era desechada al final del día y que aún estaba en condiciones de ser consumida. Ya han preparado su plan de negocios, pero necesitan una plataforma tecnológica que les ayude a cumplir sus objetivos. Para ello quieren desarrollar una aplicación tanto para Google Play como para el Apple Store, que les permita conectar a los consumidores y los negocios con exceso de mercadería.

Los consumidores se inscriben en la aplicación indicando datos de contacto más comunes, con la única restricción de ser mayor de edad. Los negocios pueden inscribirse indicando su nombre, CUIT, una breve descripción, rubro (restaurant, comida rápida, pastelería, supermercado, frutería, etc.), y su ubicación.

Cada vez que el consumidor desea comprar algo, puede ver las ofertas que están disponibles en su ciudad, estas son de muy corta duración y generalmente tienen muy pocas unidades. Las ofertas están agrupadas por rubros y pueden ser de un producto específico o pack sorpresas, de los que se hacen una breve descripción para que el consumidor sepa su contenido aproximado. Idealmente el consumidor podrá ver un mapa donde encontrará los comercios más cercanos de acuerdo con su posición, pudiendo acceder a cada uno de ellos para ver las ofertas disponibles.

Al momento de efectivizar una compra, se puede pagar únicamente con Mercado Pago, el cliente se dirige al comercio, muestra la compra en su dispositivo móvil y le entregan la mercadería. Por su parte el comercio puede a diario colocar los productos que tiene a la venta y la cantidad de los mismos.

**Consigna**

1. Desarrollar el diagrama de clases completo para el escenario planteado. Tenga en cuenta que muchos datos no fueron mencionados explícitamente, por lo que deberá reflexionar cuáles serían los más adecuados para satisfacer las necesidades de los usuarios. **(35)**
2. Realizar el diagrama de interacción que permita devolver los comercios en un rubro determinado, considere el mensaje inicial `ObtenerComerciosPorRubro(string rubro)`. **(35)**
3. Plantee el diagrama de casos de uso completo. **(15)**
4. Realice las pantallas necesarias para que un consumidor pueda realizar una compra. **(15)**

## La trampa del enunciado

> [!WARNING] «Muy corta duración» y «muy pocas unidades» son atributos
> El enunciado no dice «la oferta tiene fecha de fin y stock», pero lo describe. Sin `desde`, `hasta` y `unidades`, no se puede saber qué ofertas están **disponibles**, que es lo primero que ve el consumidor.

## 1. Diagrama de clases

![Diagrama de clases de FeedTheWorld](../../assets/diagramas/feed-clases.svg)

**Datos que hubo que pensar**

- `codigoRetiro` y `retirada` en `Compra`: «muestra la compra en su dispositivo y le entregan la mercadería». Sin eso, se podría retirar dos veces.
- `latitud` y `longitud` en `Negocio`: para el mapa.
- `precioOriginal` en `Oferta`: es lo que hace atractiva la oferta.
- `precio` también en `LineaCompra`: si la oferta cambia, la compra no.
- `Rubro` y `Ciudad` son clases: agrupan y se eligen de una lista.
- **Mercado Pago** no es una clase entidad. Es un sistema externo; adentro queda el `Pago`, con el número de transacción.

## 2. Diagrama de interacción

![Interacción ObtenerComerciosPorRubro](../../assets/diagramas/feed-secuencia.svg)

- `Negocio` conoce su `Rubro`, pero no al revés: por eso hay que **recorrer** los negocios.
- El parámetro es un texto, así que se compara con el **nombre** del rubro.
- `LR` se crea antes del `loop`. Si se crea adentro, cada vuelta borra lo anterior.

## 3. Diagrama de casos de uso

![Diagrama de casos de uso de FeedTheWorld](../../assets/diagramas/feed-cu.svg)

- **Registrarse** y **Autenticarse** los inicia el Internauta.
- **Mercado Pago** participa en *Comprar oferta*: es la «entidad financiera» que la cátedra pide siempre.
- *Registrar entrega* lo hace el negocio cuando el cliente muestra el código.

## 4. Pantallas

![Pantallas para comprar una oferta desde el celular](../../assets/diagramas/feed-pantallas.svg)

- Son para **teléfono**: una columna y un solo botón principal por pantalla.
- La oferta dice cuántas **quedan** y hasta qué **hora**: es la información que hace decidir.
- El botón dice **qué hace y cuánto cuesta**.
- La última pantalla se abre en el mostrador: el código va grande.

## Autocorrección

- [ ] La oferta tiene vigencia y unidades
- [ ] La compra se puede marcar como retirada
- [ ] La lista de resultados se crea antes del `loop`
- [ ] Mercado Pago está afuera del sistema
- [ ] Las pantallas son para el celular

*Fuentes: primer parcial práctico 2022; convenciones de la cátedra (2026).*
