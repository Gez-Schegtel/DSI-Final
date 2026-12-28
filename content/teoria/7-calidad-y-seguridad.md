---
title: "Calidad y seguridad del software"
subtitle: "Unidad 7"
---

> [!IMPORTANT] Lo que no podés no saber
> - Los **cinco enfoques** de calidad de Garvin y reconocerlos en una frase.
> - **Aseguramiento** (QA) mira el proceso; **control** (QC) mira el producto.
> - **Verificación**: ¿lo construimos bien? **Validación**: ¿construimos lo correcto?
> - **CIA**: confidencialidad, integridad y disponibilidad.
> - **Vulnerabilidad**, **ataque**, **amenaza** y **riesgo** no son lo mismo.
> - **STRIDE** y las cuatro categorías de tácticas: **detectar, resistir, reaccionar y recuperarse**.

## Calidad

> [!IMPORTANT] Definición (Pressman)
> Un **proceso de software eficaz**, aplicado de manera que crea un **producto útil** que da **valor medible** a quienes lo producen y a quienes lo usan.

Tiene tres partes: un proceso que evita el caos, un producto que hace lo que el usuario necesita y valor para las dos partes.

### Los cinco enfoques de Garvin

| Enfoque | La calidad es… | Frase típica |
|:---|:---|:---|
| **Trascendental** | Algo que se reconoce pero no se puede definir | «Se nota que es bueno» |
| **Usuario** | Cumplir las metas de quien lo usa | «Me sirve para lo que necesito» |
| **Fabricación** | Cumplir la especificación original | «Salió tal como estaba en el plano» |
| **Producto** | Características propias y medibles | «Un teléfono se evalúa por su resolución, batería y procesador» |
| **Valor** | Lo que alguien está dispuesto a pagar | «Vale lo que cuesta» |

> [!WARNING] Trampa
> El ejemplo del teléfono es de **producto**, no de fabricación. Fabricación compara contra una **especificación**; producto mide **atributos**.

*Fuentes: Pressman y Maxim c. 15; cuestionario 22 y simulación 5 (2026); Deni 7, p. 1.*

### Factores de calidad

**¿Qué mira cada persona?** El usuario ve factores **externos** (anda, es rápido, es fácil). Quien desarrolla ve criterios **internos** (es modular, es simple). Un **modelo de calidad** los conecta.

| Modelo | Factores |
|:---|:---|
| **McCall** (1977) | Corrección, confiabilidad, eficiencia, integridad, usabilidad, facilidad de mantenimiento, de prueba, flexibilidad, portabilidad, reusabilidad, interoperabilidad |
| **ISO 25010** (2011) | Adecuación funcional, eficiencia de desempeño, compatibilidad, usabilidad, confiabilidad, seguridad, mantenibilidad, portabilidad |

> [!TIP] Para no memorizar las dos listas
> Aprendé la **ISO 25010**: son ocho y es la norma. De McCall alcanza con saber que fue uno de los primeros y que separa factores **externos** de criterios **internos**.
>
> Las ocho son de la edición de **2011**, la que usa el libro de Bass. La de 2023 tiene nueve: suma la **protección** (*safety*), y a la usabilidad y la portabilidad les cambia el nombre.

*Fuentes: Pfleeger c. 1, fig. 1.5; Bass c. 14.*

### Cómo se logra

Con cuatro ingredientes: **métodos** de ingeniería, **gestión** del proyecto, **control** de calidad y **aseguramiento** de calidad.

También **influyen** la **gestión de proveedores** (exigir calidad en lo que se compra) y la **gestión de seguridad y riesgos** (que nadie altere el software y tener un plan de contingencia).

| | Aseguramiento (QA) | Control (QC) |
|:---|:---|:---|
| **Mira** | El **proceso** | El **producto** |
| **Busca** | Prevenir defectos | Encontrar defectos |
| **Ejemplos** | Estándares, auditorías, métricas, capacitación | Revisiones, inspecciones, pruebas |

El aseguramiento es una **actividad paraguas**: acompaña todo el proceso. No se hace al final.

**Costos de la calidad:**

- **Prevención**: planificación, capacitación, diseño de pruebas.
- **Evaluación**: revisiones, mediciones, pruebas.
- **Fallas internas**: retrabajo antes de entregar.
- **Fallas externas**: reclamos, devoluciones, soporte. Son las más caras.

Arreglar un defecto cuesta **más cuanto más tarde** se lo encuentra.

### Revisiones

Son un filtro que encuentra errores antes de que pasen a la etapa siguiente. Van desde una charla informal hasta la **revisión técnica formal**: una reunión planificada, con preparación previa y un informe. Se revisa el **producto**, no a la persona que lo hizo.

**Por qué rinden tanto:** el diseño introduce entre el **50 % y el 65 %** de los errores, y las revisiones formales detectan hasta el **75 %** de las fallas de diseño.

### Métricas

Se evalúa en forma **cualitativa** y **cuantitativa**. El cuestionario pide asociar cada objetivo con un atributo:

| Objetivo | Atributo |
|:---|:---|
| Calidad de los **requisitos** | **Trazabilidad**, ambigüedad, completitud |
| Calidad del **diseño** | **Complejidad de la interfaz**, integridad de la arquitectura |
| Calidad del **código** | **Reusabilidad**, mantenibilidad, complejidad |
| Efectividad del **control** | **Asignación de recursos**, eficacia de las revisiones |

La **eficiencia en la eliminación de defectos** (DRE) mide cuántos defectos se encontraron antes de entregar:

$$DRE = \frac{E}{E + D}$$

E son los errores hallados antes de la entrega y D los defectos hallados después. **Lo ideal es que se acerque a 1.**

> [!EXAMPLE] Ejemplo
> Se encontraron 45 errores antes de entregar y los usuarios encontraron 5 más. DRE = 45 / 50 = 0,9. El proceso dejó pasar uno de cada diez.

*Fuentes: Pressman y Maxim c. 15-17; cuestionario 22 (2026); Deni 7, p. 1-2.*

## Verificación, validación y pruebas

*En 2026 la cátedra solo publicó material de calidad (7.1) y de seguridad (7.4). Esta parte está en [los apuntes de Deni](../../material/deni/7-calidad-y-seguridad.pdf) y conviene saberla.*

- **Verificación**: ¿estamos construyendo **bien** el producto? Contra la especificación.
- **Validación**: ¿estamos construyendo el producto **correcto**? Contra lo que el cliente necesita.

### Sin ejecutar el programa

- **Inspección**: una revisión técnica formal del código o de un documento. Encuentra errores temprano, antes de que crezcan.
- **Análisis estático automatizado**: una herramienta lee el código y avisa posibles errores: variables sin usar, casos sin cubrir. **Complementa** a la revisión humana.
- **Métodos formales**: tratan al programa como un objeto **matemático** y **demuestran** que cumple su especificación. Son caros: se usan donde una falla es muy grave.

### Ejecutando: las pruebas

| Prueba | Mira | Técnicas |
|:---|:---|:---|
| **Caja blanca** | La **estructura** interna del código | Camino básico, condiciones, bucles |
| **Caja negra** | Lo que el sistema **hace**, sin mirar adentro | Partición de equivalencia, valores límite |

**¿Cuántos casos hacen falta en el camino básico?** Tantos como diga la **complejidad ciclomática**: la cantidad de decisiones más uno. Un método con dos `if` tiene complejidad 3, así que pide tres casos.

- **Unitarias** o de componentes: un módulo aislado. Usan **controladores** (*drivers*), que lo llaman, y **resguardos** (*stubs*), que reemplazan a lo que él llama.
- **De integración**: módulos juntos. **De sistema**: el sistema completo, con pruebas de recuperación, seguridad, estrés y rendimiento.
- **De regresión**: repetir pruebas para confirmar que un cambio no rompió nada. Conviene **automatizarlas**: son muchas y se repiten siempre.

**Las cuatro pruebas de sistema:**

| Prueba | Qué hace |
|:---|:---|
| **Recuperación** | Fuerza fallas y mira si el sistema se recupera |
| **Seguridad** | Intenta entrar sin permiso |
| **Estrés** | Exige más carga de la normal |
| **Rendimiento** | Mide tiempos con todo integrado |

> [!EXAMPLE] Valores límite
> Un campo acepta de 1 a 200 personas. Los casos que más encuentran errores son **0, 1, 200 y 201**. Con equivalencia alcanza un valor por grupo: por ejemplo -5, 50 y 500.

La prueba busca **encontrar errores**, no demostrar que no los hay. Una buena prueba tiene alta probabilidad de encontrar uno.

*Fuentes: Pressman y Maxim c. 19-20; Deni 7, p. 2-3. La relación con los casos de uso está en [Proceso Unificado](5.1-proceso-unificado.md).*

## Seguridad

### Por qué va junto con la calidad

El software de mala calidad es **más fácil de atacar**. Hay dos clases de problemas:

- **Errores** de implementación (*bugs*): por ejemplo, no validar lo que se escribe en un campo.
- **Fallas** de diseño (*flaws*): por ejemplo, confiar en un permiso que se controla solo en el navegador.

Los dos son problemas de **calidad** y los dos abren la puerta a un ataque. Por eso la seguridad **no se agrega al final**: se decide desde la arquitectura.

### Las propiedades CIA

- **Confidencialidad**: solo acceden quienes están autorizados.
- **Integridad**: los datos no se modifican sin autorización.
- **Disponibilidad**: el sistema está accesible para uso legítimo.

La **privacidad** es un tema cercano: decide **qué** datos personales se guardan y quién puede verlos.

### Los términos que se confunden

| Término | Qué es | En un sistema de turnos |
|:---|:---|:---|
| **Vulnerabilidad** | Una **debilidad** que se puede explotar | El formulario no valida lo que se escribe |
| **Amenaza** | Algo que **podría** causar daño | Alguien interesado en leer historias clínicas |
| **Ataque** | Un **intento** deliberado de explotar la debilidad | Se inyecta código en ese formulario |
| **Riesgo** | **Probabilidad** de que ocurra e **impacto** | Muy probable y muy grave: se corrige primero |

> [!WARNING] Trampa
> El riesgo **no** se mide solo por el impacto. Considera la **probabilidad y el impacto**.

### STRIDE

Clasifica amenazas. Cada letra ataca una propiedad:

| | Amenaza | Ejemplo | Propiedad que rompe |
|:---:|:---|:---|:---|
| **S** | *Spoofing*: suplantar | Entrar con la clave de otra persona | Autenticación |
| **T** | *Tampering*: manipular | Cambiar el monto de una factura | Integridad |
| **R** | *Repudiation*: repudiar | Negar haber hecho una transferencia | No repudio |
| **I** | *Information disclosure*: divulgar | Filtrar datos de clientes | Confidencialidad |
| **D** | *Denial of service*: denegar el servicio | Saturar el servidor | Disponibilidad |
| **E** | *Elevation of privilege*: elevar privilegios | Un usuario común usa funciones de administrador | Autorización |

> [!TIP] Suplantar o elevar privilegios
> **Suplantar** es hacerse pasar por **otra identidad**. **Elevar privilegios** es conseguir **permisos** que exceden los propios, aunque la identidad sea la verdadera.

### Escenario de seguridad

Bass describe los requisitos de seguridad con **seis partes**. Sirve porque «el sistema debe ser seguro» no se puede comprobar, y esto sí.

![Escenario de seguridad](../../assets/diagramas/seguridad-escenario.svg)

| Parte | Pregunta |
|:---|:---|
| **Fuente** | ¿Quién ataca? Persona o sistema, de adentro o de afuera |
| **Estímulo** | ¿Qué intenta? Ver, cambiar o borrar datos, o reducir la disponibilidad |
| **Artefacto** | ¿Qué parte ataca? Datos, servicios, componentes |
| **Entorno** | ¿En qué condiciones? En línea, tras un cortafuegos, con parte del sistema caída |
| **Respuesta** | ¿Qué hace el sistema? Protege, registra y avisa |
| **Medida** | ¿Cómo se comprueba? Tiempo de detección, de recuperación, datos afectados |

### Tácticas de seguridad

![Tácticas de seguridad](../../assets/diagramas/seguridad-tacticas.svg)

La comparación que hace Bass es con un edificio: hay cercos (**resistir**), credenciales y cámaras (**detectar**), puertas que se cierran solas (**reaccionar**) y copias guardadas afuera (**recuperarse**).

> [!TIP] Clasificar tácticas
> - Identificar accesos anómalos → **detectar**
> - Autenticar, autorizar, cifrar, validar entradas → **resistir**
> - **Revocar** una sesión comprometida → **reaccionar**
> - Restaurar desde una copia de seguridad → **recuperarse**

**Autenticar** es comprobar **quién** es. **Autorizar** es comprobar **qué** puede hacer. Primero una y después la otra.

> [!IMPORTANT] Negar por defecto
> Si no se puede comprobar el permiso, se **deniega** la operación, aunque la sesión sea válida. Volver a pedir la contraseña no resuelve nada: la identidad no estaba en duda.

*Fuentes: Bass c. 11; Microsoft, STRIDE; cuestionario 23 (2026); Deni 7, p. 3-4.*

### Probar la seguridad

Quien prueba **juega el papel del atacante**: busca contraseñas, intenta saturar el sistema, provoca errores para entrar mientras se recupera. Se prueban la autenticación, la autorización, el cifrado y los cortafuegos.

Un **caso de abuso** es un caso de uso al revés: describe lo que alguien **no** debería poder hacer.

> [!TIP] Hasta dónde proteger
> No existe la seguridad total. El objetivo es que **entrar cueste más** que el valor de lo que se obtiene.

*Fuente: Deni 7, p. 4.*

### OWASP Top 10:2025

Los riesgos más críticos en aplicaciones web, según OWASP:

| | Riesgo | En una línea |
|:---:|:---|:---|
| 1 | **Control de acceso roto** | Un usuario llega a datos o funciones que no le corresponden |
| 2 | **Configuración insegura** | Claves por defecto, servicios de más |
| 3 | **Fallas en la cadena de suministro** | Bibliotecas o herramientas de terceros comprometidas |
| 4 | **Fallas criptográficas** | Datos sensibles sin cifrar o mal cifrados |
| 5 | **Inyección** | Datos que se ejecutan como código, por ejemplo SQL |
| 6 | **Diseño inseguro** | El problema está en el diseño, no en el código |
| 7 | **Fallas de autenticación** | Contraseñas débiles, sesiones que no vencen |
| 8 | **Fallas de integridad de software o datos** | Actualizaciones sin verificar |
| 9 | **Fallas de registro y alertas** | El ataque ocurre y nadie se entera |
| 10 | **Mal manejo de condiciones excepcionales** | Un error deja el sistema abierto |

*Fuente: OWASP Top 10:2025, bibliografía 2026.*

## Trampas de examen

- «La calidad se logra probando mucho» → **falso**. Las pruebas la **revelan**; la calidad se construye.
- «Verificación y validación son sinónimos» → **falso**.
- «Autorizar es comprobar la identidad» → **falso**. Eso es **autenticar**.
- «Revocar un acceso es recuperarse» → **falso**. Es **reaccionar**.
- «La seguridad es responsabilidad de infraestructura» → **falso**. También es una decisión de **diseño**.
