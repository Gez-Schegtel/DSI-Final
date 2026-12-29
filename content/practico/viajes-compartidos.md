---
title: "Final de febrero de 2022: viajes compartidos"
corto: "Viajes compartidos"
subtitle: "Finales prácticos"
---

> [!IMPORTANT] Qué se practica
> Un final con el formato clásico, del 15 de febrero de 2022: casos de uso, descripción, tres CRC, clases, secuencia y página web. Lo difícil es el dominio: el enunciado habla de **conductores y pasajeros** y tienta a hacer una herencia que está mal.
>
> El enunciado es literal. La solución es propia, con las convenciones de la cátedra: no es una corrección oficial.

## Enunciado

Original: [enunciado, en capturas del Moodle](../../material/examenes/final-2022-02-15-viajes.pdf).

La compartición de automóviles (o carpooling) es una práctica que permite a las personas realizar viajes en conjunto, la cual posee varias ventajas, por ej. reduce los costos del traslado, brinda la posibilidad de un transporte directo a aquellos que no poseen vehículo; a gran escala reduce el embotellamiento en horas pico y la emisión de CO2. Para que la carpooling sea viable es necesario contar con una plataforma tecnológica que permita conectar a los potenciales usuarios, es decir conductores y pasajeros.

La empresa AdaSW desea encarar un proyecto propio para satisfacer la demanda del mercado, y Ud. se encuentra en el equipo de desarrollo, las consideraciones son las siguientes:

- Cada persona que desee viajar deberá establecer si se ofrece como conductor, y por ende pone a disposición su propio vehículo o si simplemente será pasajero.
- Los conductores son los que tendrán un rol más activo en la plataforma ya que son quienes deberán publicar la disponibilidad de vacantes para un viaje.
- El enfoque será en viajes nacionales, de al menos 20km de distancia. Al momento de crear un viaje se especificará la ciudad de origen, la ciudad de destino, la fecha y hora de salida. Las vacantes disponibles inicialmente normalmente van entre 3 y 5 cómo máximo.
- El conductor además deberá especificar algunas restricciones, por ejemplo, si la publicación será visible para todos o solo para contactos directos o indirectos, así mismo si se permitirán mascotas o niños menores de 10 años (un menor nunca podrá viajar solo). Además de una descripción que permita conocer al pasajero las condiciones del viaje.
- Un punto muy importante es el prorrateo del costo, este se hará de acuerdo con la cantidad de personas en el vehículo, sólo está permitido pagar el combustible y los peajes, cualquier otro monto puede considerarse como una ganancia en el marco de una actividad ilícita. La plataforma no se involucra en esta parte, simplemente conecta a los interesados.
- Por su parte, los pasajeros podrán realizar búsquedas de los viajes de bajos ciertos criterios (cómo origen, destino, etc), y podrán enviar mensajes a los conductores para aclarar todas las dudas que surjan.
- Una vez satisfecho el pasajero confirmará su participación en el viaje y además indicará si llevará algún menor, especificando su nombre completo y DNI. Cada mayor debe confirmar por separado.
- Al final de cada viaje, todos los pasajeros podrán calificarse y agregar descripciones del viaje, aquellos con malas calificaciones podrían ser suspendidos por el administrador del sitio.
- Todas las personas que quieran utilizar el servicio deberán estar registradas, además de nombre, email y contraseña, se les pedirá fecha de nacimiento, DNI y teléfono.
- El sistema deberá ser accesible desde una PC y desde dispositivos móviles a través de una aplicación.
- El servicio no tendrá costo para los usuarios y se financiará a través de publicidad.

**Consigna.** Para el dominio planteado debe realizar:

1. Modelado de casos de uso:

   a. Modelar los casos de usos pertenecientes al dominio utilizando para ello un Diagrama de casos de uso. **(10)**

   b. Describir el caso de uso "Publicar viaje", incluyendo el camino estándar y al menos dos caminos alternativos significativos. **(14)**

2. Realización del caso de uso "Publicar viaje".

   a. Confeccionar 3 tarjetas CRC (excluir el CTRL y la UI). **(12)**

   b. Desarrollar el diagrama de clases UML y para cada clase identificada especificar sus atributos y operaciones. **(20)**

   c. Desarrollar el diagrama de secuencia UML para el camino estándar. **(28)**

3. Diseñe la interfaz web correspondiente a la publicación de un viaje. **(16)**

## Las trampas del enunciado

> [!WARNING] Lo que tienta a dibujar mal
> - **Conductor y pasajero son actores, pero no son clases.** Hoy manejo y mañana me llevan: es la misma persona con distinto **papel en cada viaje**. Con `Conductor` y `Pasajero` heredando de `Persona`, un objeto no puede cambiar de clase ni ser las dos cosas.
> - **El pago no entra.** «La plataforma no se involucra en esta parte»: ni entidad de pago, ni costo, ni prorrateo. Quien lo dibuja no leyó hasta el final.
> - **AdaSW no es la clase principal.** Es la empresa que desarrolla. La clase principal es la plataforma.
> - **Los menores y las calificaciones** son de *Confirmar participación* y de *Calificar*. Acá solo se dice si se aceptan menores.
> - **Dos reglas con número**: 20 km de mínimo y 5 vacantes de máximo. Tienen que estar en algún lado del diagrama.

## 1a. Diagrama de casos de uso

![Diagrama de casos de uso de los viajes compartidos](../../assets/diagramas/via-cu.svg)

**Decisiones**

- Como **actores**, *Conductor* y *Pasajero* sí van separados: un actor es un **rol**, y hacen cosas distintas.
- **Enviar mensaje** lo usan los dos: el pasajero pregunta y el conductor contesta.
- **Cada mayor confirma por separado**, así que *Confirmar participación* es de una persona por vez.
- *Administrar vehículos* responde a la pregunta de siempre: ¿de dónde sale el vehículo que elijo al publicar?
- *Administrar publicidad* es un supuesto: el enunciado dice que se financia así, pero no quién la carga.

## 1b. Descripción del caso de uso

**Descripción de caso de uso: «Publicar viaje»**

**Actor:** Conductor.

**Precondición:** está autenticado, no está suspendido y tiene un vehículo cargado.

**Poscondición:** el viaje queda publicado, con todas sus vacantes libres y visible para quienes eligió el conductor.

**Camino estándar**

1. El conductor indica que quiere publicar un viaje.
2. El sistema solicita la ciudad de origen, la de destino, la fecha y la hora de salida.
3. El conductor ingresa el trayecto.
4. El sistema verifica que haya al menos 20 km y que la fecha no haya pasado, y muestra los vehículos del conductor.
5. El conductor elige uno e indica cuántas vacantes ofrece.
6. El sistema verifica que entren en el vehículo y solicita las condiciones: quiénes lo pueden ver, si admite mascotas, si admite menores de 10 años y una descripción.
7. El conductor ingresa las condiciones.
8. El sistema muestra el resumen y pide que confirme.
9. El conductor confirma.
10. El sistema publica el viaje e informa su número.

**Caminos alternativos**

**4.a El trayecto tiene menos de 20 km**

1. El sistema informa la distancia y el mínimo permitido.
2. Ir a 2.

**6.a Ofrece más vacantes de las que entran**

1. El sistema informa cuántas personas puede llevar ese vehículo, y que el máximo es 5.
2. El conductor corrige la cantidad o cambia de vehículo.
3. Ir a 6.

**9.a Quiere cambiar algo**

1. El conductor indica qué quiere cambiar.
2. El sistema muestra esa parte con lo que había ingresado.
3. El conductor la corrige.
4. Ir a 8.

> [!TIP] Por qué estos y no otros
> Los dos primeros salen de una **regla del enunciado**. «No ingresó la fecha» es una validación y no aporta. «El conductor está suspendido» ya está en la precondición: el caso ni empieza.

## 2a. Tarjetas CRC

![Tarjetas CRC de Viaje, Vehiculo y Ciudad](../../assets/diagramas/via-crc.svg)

Son las tres que **trabajan** en este caso. `Persona` también sirve, pero acá casi no hace nada más que conocer sus datos.

## 2b. Diagrama de clases

![Clases que realizan «Publicar viaje»](../../assets/diagramas/via-clases.svg)

**Decisiones**

- **`Viaje` → `Persona` con el nombre «lo conduce»**: el papel está en la **relación**, no en una clase. Cuando se modele *Confirmar participación*, el pasajero va a llegar por otra relación con la misma `Persona`.
- **Dos relaciones con `Ciudad`**, una por extremo del viaje.
- **`Persona` consigo misma**: «contactos directos o indirectos» necesita saber quién conoce a quién. Los indirectos se obtienen recorriendo los contactos de los contactos.
- **`distanciaMinima` y `vacantesMaximas`** están en `PlataformaViajes`: son reglas del servicio.
- **`Visibilidad`** es una enumeración: tiene tres valores fijos. Mascotas y menores son `boolean`.
- No hay costo ni pago en ninguna clase.

## 2c. Diagrama de secuencia

![Secuencia del camino estándar de «Publicar viaje»](../../assets/diagramas/via-secuencia.svg)

**`ref` Registrar viaje** (paso 10)

![Registrar el viaje](../../assets/diagramas/via-ref-registrar.svg)

- **Cada regla la controla quien la conoce**: `PlataformaViajes` sabe el mínimo y le pregunta la distancia a la ciudad. Lo mismo con las vacantes y el vehículo.
- Los vehículos se le piden a la **persona**, no a la plataforma: son los suyos.
- El viaje se crea **recién al confirmar**.
- **Es un alta**, así que pasa por la clase principal.

> [!NOTE] Las siglas
> `LC`: lista de ciudades. `o`, `d`: ciudad de origen y de destino. `fh`: fecha y hora. `p`: persona. `LV`: lista de vehículos. `vac`: vacantes. `dr`: datos de las restricciones. `vj`: viaje. `LVj`: lista de viajes.

## 3. Página para publicar un viaje

El enunciado pide que ande en la computadora **y** en el celular, así que conviene mostrar las dos.

![Página para publicar un viaje, en versión web y móvil](../../assets/diagramas/via-pantalla.svg)

| N.º | Decisión | Por qué |
|:---:|:---|:---|
| 1 | Tres grupos con título, en el orden en que uno lo piensa: trayecto, vehículo, condiciones | Zonas definidas (rec. 3) y menos carga de memoria |
| 2 | La distancia aparece al elegir las ciudades | Se ve enseguida si llega a los 20 km: previene el error antes de enviar |
| 3 | Las vacantes son botones, y no hay más de las que entran | No se puede elegir una cantidad inválida (Shneiderman, regla 5) |
| 4 | «Quién lo puede ver» con opciones excluyentes; mascotas y menores, con casillas | El control dice si se elige **una** o **varias** |
| 5 | Una vista previa de cómo lo ve quien busca | Retroalimentación (Shneiderman, regla 3) y reconocer en vez de recordar |
| 6 | El aviso de los gastos, con la explicación a un clic | Es la regla más delicada del enunciado: sinceridad y confianza (rec. 11) |
| 7 | Un solo botón principal, que dice qué hace | Botones claros (rec. 1) |
| 8 | En el celular, una columna, controles más altos y el botón siempre visible | Se usa con el pulgar y la pantalla es chica |

Las condiciones quedan plegadas en el celular porque ya vienen con un valor habitual: quien no quiere cambiarlas, no las toca.

## Autocorrección

- [ ] No hice subclases `Conductor` y `Pasajero`
- [ ] No hay nada de pagos en ningún diagrama
- [ ] La clase principal es la plataforma, no AdaSW
- [ ] Los 20 km y las 5 vacantes están en alguna clase
- [ ] El viaje tiene dos relaciones con ciudad
- [ ] Mis alternativos salen de una regla del enunciado
- [ ] La página aclara qué gastos se comparten
- [ ] Mostré la versión para el celular

*Fuentes: final práctico del 15 de febrero de 2022, en capturas del Moodle; convenciones de la cátedra (2026); guía de usabilidad de la cátedra (guía 1, 2026); Larman c. 17 (Experto) y Rumbaugh (roles en una asociación).*
