---
title: "SquatGym: los casos de uso que esperaba la cátedra"
corto: "SquatGym"
subtitle: "Práctico"
---

> [!IMPORTANT] Por qué mirarlo
> Es el único sistema completo del que la cátedra dio **su propia lista de casos de uso**: la repartió en 2026 para orientar el trabajo integrador. Sirve para ver **cómo los nombra** y **de qué tamaño** son. El diagrama y todo lo demás son propios.

Los originales, en PDF: [primera consigna](../../material/2026/tpi-1-consigna.pdf), [segunda consigna](../../material/2026/tpi-2-consigna.pdf) y [casos de uso por equipo](../../material/2026/tpi-lista-de-casos-de-uso.pdf).

## Enunciado

SquatGym es una cadena de gimnasios que hoy se maneja con planillas. Quiere un sistema web, con la misma información para todas las sucursales:

- **Alumnos y clases.** Inscripción con declaración jurada de salud, asistencia por clase y por sede, y acceso según el plan contratado. Un alumno puede ir a cualquier sede.
- **Pagos y cobranzas.** En efectivo, transferencia, QR o tarjeta, con recibo electrónico, promociones y planes familiares. El primer mes se cobra en proporción a la fecha de alta. Avisa los vencimientos y bloquea el ingreso cuando la deuda pasa de 15 a 20 días.
- **Personal.** Horarios y asistencia de los profesores, reemplazos y horas trabajadas.
- **Kiosco.** Ventas diarias y stock por sede, con alertas de faltantes.
- **Roles.** Administrador (toda la cadena), encargado (su sede), secretaria, profesor y alumno. Todo lo importante queda registrado para auditoría.

**Se pide** (consigna del trabajo integrador 2, 2026):

1. Diagrama de casos de uso de **dos actores**. A cada grupo le tocó un par: acá, secretaria y profesor.
2. Realización del caso de uso **de mayor complejidad**: descripción con dos alternativos significativos y las de sus `«include»` y `«extend»`, **todas** las tarjetas CRC, diagrama de clases completo y diagrama de secuencia.
3. Arquitectura: cuál se adecua mejor y **dos vistas**.
4. Patrones: si alguno sirve para ese caso de uso, con los cambios y la **justificación**.

## 1. Casos de uso

### La lista de la cátedra

Los nombres son los de la cátedra. Los ordenamos por actor, que es como se dibujan.

| Actor | Casos de uso |
|:---|:---|
| **Secretaria** | Registrar inscripción de alumno, Consultar estado de cuenta, Registrar pago de cuota, Aplicar descuento o promoción, Gestionar asistencia de alumnos, Verificar habilitación de alumno, Verificar disponibilidad de turno, Enviar notificación a alumnos, Registrar asistencia de profesor, Gestionar reemplazo docente, Registrar novedad interna, Registrar venta del kiosco, Consultar stock actual, Consultar alumnos con deuda, Gestionar reclamo de pago, Enviar recordatorio masivo de vencimientos |
| **Encargado** | Consultar inscripciones por sede, Consultar asistencia de profesores, Confirmar o modificar asistencia de profesor, Registrar novedad interna, Consultar historial de novedades, Actualizar cronograma de clases, Generar pedido de reposición, Consultar ventas diarias por sede, Consultar alumnos con deuda |
| **Administrador** | Gestionar alta, baja y modificación de alumno, Crear usuario con rol, Modificar usuario, Dar de baja usuario, Asignar permisos por rol, Auditar actividad de usuarios, Definir reglas de acceso automáticas, Configurar promociones y precios, Generar reporte de cobranzas |
| **Profesor** | Registrar asistencia en clase, Consultar clases asignadas, Confirmar o rechazar reemplazo, Registrar observaciones de jornada, Consultar horas trabajadas |
| **Alumno** | Completar declaración jurada de salud, Consultar estado de cuenta, Realizar pago desde el sistema, Consultar historial de asistencia, Consultar cronograma y plan contratado |
| **«Sistema»** | Enviar alerta de vencimiento de cuota, Marcar alumno como deudor, Aplicar restricción de acceso por mora, Rehabilitar acceso tras pago, Notificar cambio o cancelación de clase, Detectar superposición de clases, Recibir alerta de stock bajo, Actualizar stock tras venta, Emitir recibo digital, Calcular cobro prorrateado |

**Qué se aprende de esta lista**

- **El nombre es un verbo en infinitivo y algo del negocio.** Nunca «pantalla de pagos» ni «cargar formulario».
- **El tamaño es un objetivo completo de alguien.** *Registrar pago de cuota* sí; «ingresar el monto» es un paso.
- ***Consultar* está siempre.** Por cada cosa que alguien registra, hay alguien que la consulta. Es lo que más se olvida.
- **«Gestionar» junta** alta, baja y modificación. Vale en el diagrama; en las tarjetas CRC tenés que abrirlo.

> [!WARNING] En el diagrama, «Sistema» no es un actor
> La tabla lo pone como quien inicia, pero el sistema es **la caja**. Antes de dibujar, repartí esos casos:
>
> | Cuándo pasa | Cómo se dibuja | Ejemplo |
> |:---|:---|:---|
> | En una **fecha** | Lo inicia el actor **Tiempo** | Enviar alerta de vencimiento |
> | **Siempre**, dentro de otro caso | `«include»`, o un paso de la descripción | Emitir recibo digital |
> | Lo resuelve **alguien de afuera** | Un actor secundario | El servicio de pago |

### El diagrama de secretaria y profesor

![Casos de uso de la secretaria y del profesor de SquatGym](../../assets/diagramas/ext-squatgym-cu.svg)

- **`«include»`**: no hay pago sin recibo, ni asistencia sin comprobar que el alumno esté habilitado.
- **`«extend»`**: la promoción se aplica **a veces**. La flecha sale del que extiende y lleva la condición.
- *Consultar cronograma* es de los dos: **un** óvalo y dos líneas, no dos óvalos.

## 2. El de mayor complejidad

*Registrar pago de cuota*: tiene un `«include»`, un `«extend»`, y cambia el estado de otra cosa, el acceso del alumno.

**Actor:** Secretaria. **Precondición:** la secretaria está autenticada y el alumno, inscripto. **Poscondición:** el pago y su recibo quedan registrados, y el alumno queda habilitado.

1. La secretaria indica que quiere registrar un pago.
2. El sistema solicita el DNI del alumno.
3. La secretaria lo ingresa.
4. El sistema muestra los datos del alumno, sus cuotas pendientes y los medios de pago.
5. La secretaria elige las cuotas y el medio de pago.
6. El sistema muestra el total. **Punto de extensión:** promoción.
7. La secretaria confirma.
8. El sistema registra el pago, emite el recibo e informa que el alumno puede ingresar.

**Alternativos significativos**

- **4.a El alumno no tiene cuotas pendientes.** El sistema lo informa y muestra hasta cuándo tiene pago. La secretaria puede adelantar la próxima (sigue en 5) o terminar.
- **8.a El medio de pago rechaza la operación.** El sistema informa el motivo y no registra nada. La secretaria elige otro medio: vuelve a 5.

**Clases:** `SquatGym`, `Alumno`, `Plan`, `Cuota`, `Pago` (abstracta, con una subclase por medio), `Recibo` y `Promocion`. El `Pago` tiene **una o más** cuotas y **un** recibo.

## 3. Arquitectura

| Decisión | Qué contestar |
|:---|:---|
| **Estilo** | **Cliente-servidor en capas**: presentación, lógica y datos. Un navegador en cualquier dispositivo y **una sola base** para todas las sedes |
| **Atributos de calidad** que lo justifican | Modificabilidad (sedes y servicios nuevos), seguridad (acceso según el rol), disponibilidad (tolerar cortes de conexión) |
| **Por qué no microservicios** | Es un equipo chico y un solo negocio. Se paga la complejidad sin aprovechar la escala |
| **Vista 1: módulos** | Las capas, y dentro de la lógica un módulo por área: alumnos, pagos, personal, kiosco |
| **Vista 2: asignación** | Nodos y artefactos: navegador, servidor de aplicación, servidor de base de datos y servicio de pago externo |

Las vistas están dibujadas paso a paso en el [caso del restaurante](arquitectura-restaurante.md).

## 4. Patrones

| Necesidad | Patrón | La frase para justificarlo |
|:---|:---|:---|
| Cupón, plan familiar y promoción calculan distinto el descuento | **Strategy** | «Cada forma de calcular es una clase con la misma interfaz. Se agrega una promoción nueva sin tocar el pago» |
| Al día, en gracia, deudor, bloqueado: el alumno responde distinto a *ingresar* | **State** | «El comportamiento depende del estado, y los `if` se repetirían en cada operación» |
| Se cancela una clase y hay que avisar a alumnos, profesor y encargado | **Observer** | «Uno cambia y varios se enteran, sin que la clase conozca a cada uno» |

> [!TIP] Uno solo, bien justificado
> La consigna pide analizar **la posibilidad** de usar un patrón. Conviene uno que resuelva algo del caso de uso elegido, con el antes y el después. Para *Registrar pago de cuota*, **Strategy**. Sumar patrones porque sí resta.

*Fuentes: «TPI – Consigna 2026», «TPI 2 – Consigna 2026» y «Definiciones Consigna TPI» (cátedra), de donde sale la lista de casos de uso; el escenario está resumido del trabajo de Análisis de Sistemas que se entregó como base. El diagrama, la descripción, la arquitectura y los patrones son propios.*
