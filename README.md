# Final de Diseño de Sistemas de Información

[![Sitio](../../actions/workflows/sitio.yml/badge.svg)](../../actions/workflows/sitio.yml)

Todo para preparar el final de DSI (UTN FRRe, programa 2026) en un solo lugar. Lo hicimos estudiantes, para estudiantes.

**Entrar al sitio: [gez-schegtel.github.io/DSI-Final](https://gez-schegtel.github.io/DSI-Final/)**. Anda en la computadora y en el celular, no pide cuenta y se acuerda de por dónde vas.

## Qué hay

| | |
|:---|:---|
| **Un plan** de 16 bloques | Primero lo que más se pregunta. Cada bloque dice qué leer, qué decir en voz alta y qué practicar |
| **Teoría** de las siete unidades | Cada una empieza con «Lo que no podés no saber» |
| **49 preguntas del oral** | Con reloj, respuesta modelo, dibujo y las repreguntas que hacen |
| **12 finales y 12 parciales prácticos** | Enunciado y solución completa, tapada hasta que la pidas. Varios, con las correcciones reales |
| **Las guías de trabajos prácticos** | Las de 2026 y las de años anteriores, ejercicio por ejercicio, con la resolución tapada |
| **El material original de 2026** | Guías, consignas, diapositivas y resoluciones de la cátedra, en PDF, y qué leer para cada clase |
| **Los apuntes de Deni** | Aprobó este final en el verano de 2026. Están completos, y cada cita de la teoría abre la hoja exacta |
| **Los exámenes originales** | Los enunciados como se tomaron, entregas corregidas por la cátedra, cuadernos y apuntes de otros años |
| **41 clases grabadas** | Por tema y con el minuto exacto |
| **23 exámenes de teoría** | Con las preguntas tal como se tomaron, para rendirlos con reloj y con el puntaje de Moodle, o bajarlos y hacerlos en papel |
| **536 preguntas y 316 tarjetas** | Explicadas, y dicen en qué examen salieron |

## Encontré un error, o tengo un examen que falta

Al pie de cada página del sitio hay dos enlaces: **Corregir esta página** abre el archivo para editarlo acá mismo, y **Avisar de un error** abre un *issue*. Con cualquiera de los dos alcanza.

Al proponer un cambio se controla solo que no quede nada roto: un enlace, un diagrama que falta, una pregunta sin respuesta correcta o un examen al que le falta un número. Cuando se acepta, el sitio y los PDF se actualizan en unos minutos.

| Si querés cambiar… | Está en |
|:---|:---|
| La teoría, un práctico resuelto o cualquier página | `content/` |
| Una pregunta del oral | `oral/`, un archivo por unidad |
| Una pregunta de opción múltiple | `preguntas/`, un archivo por unidad |
| Una tarjeta | `tarjetas/` |
| La lista de exámenes | `site/examenes.yaml` |
| Qué entra en cada bloque | `site/plan.yaml` |
| Un diagrama | `assets/diagramas/`; en `src/`, de dónde sale cada uno |
| Un archivo original de la cátedra | `material/2026` o `material/anteriores`, y se enlaza desde `content/material-original.md` |
| Un examen, una entrega o un apunte de estudiantes | `material/`, en su carpeta, y se enlaza desde `content/originales.md`. Antes de subirlo, tapá los nombres |

Una pregunta de opción múltiple es esto. `examen` dice en cuáles salió y con qué número; si no salió en ninguno, no va.

```markdown
## [6.1-29] ¿Cuál de las siguientes NO es una propiedad de los Patrones de Diseño?
tipo: unica
examen: t2-2021#10
fuente: Cátedra, segundo parcial 2021
- [ ] Ayudan a documentar la arquitectura del software
- [x] Proveen una solución exacta
- [ ] Proveen un vocabulario común
> Dan una solución **general** que hay que adaptar cada vez.
```

Los tipos son cuatro: `unica`, `multiple`, `vf` y `emparejar`. Si en Moodle era con casillas, va `multiple` aunque la correcta sea una sola, porque Moodle no lo avisa. En las de emparejar, las opciones se escriben así; la que no tiene nada adelante es una que sobra:

```markdown
- Arquitecto => Analizar la arquitectura
- Ingeniero de componentes => Analizar una clase
- => Definir el límite del sistema
```

Si salió en un examen, copiala **literal** y en el mismo orden. Si falta un dibujo, volvé a hacerlo y decilo en `fuente`.

**Para sumar un examen de teoría**, agregalo a `site/examenes.yaml` y poné su nombre en la línea `examen` de cada pregunta. **Para sumar un práctico**, creá la página en `content/practico/` con las secciones «Enunciado» y la solución, y agregala a `site/examenes.yaml` y a la lista `ORDEN` de `tools/construir.py`.

**Para sumar un ejercicio de guía**, agregalo a la página de `content/guias/` que corresponda: un título que empiece con `##`, el enunciado, y la solución abajo de `### Resolución`. Esa parte queda tapada en el sitio y al final en el PDF.

Si subís un examen corregido, sacale antes los nombres.

## Armarlo en tu computadora

No hace falta para estudiar. Sirve para ver un cambio antes de proponerlo.

```sh
tools/construir.py            # controla todo y arma build/index.html, que se abre con doble clic
tools/construir.py --control  # solo controla
tools/construir.py --un-archivo -o copia.html  # una copia suelta: los PDF de material/ los abre del sitio
tools/pdf.py                  # los PDF que cambiaron, en build/pdf/
tools/pdf.py teoria/3.3 oral  # solo algunos
tools/diagramas.sh            # vuelve a dibujar los diagramas; necesita PlantUML
```

En Ubuntu 26.04, para el sitio:

```sh
sudo apt install pandoc python3-yaml python3-bs4
```

Para los PDF hacen falta, además, los paquetes de LaTeX que instala [`sitio.yml`](.github/workflows/sitio.yml).

## Levantar una copia

En **Settings → Pages → Source** elegí **GitHub Actions**. Desde ahí, cada cambio en `main` actualiza el sitio.

## De dónde sale

Del material de la cátedra, de los apuntes de una estudiante que aprobó este final, de la bibliografía del programa y de los exámenes que se fueron pasando los estudiantes. [Sobre este sitio](content/sobre-este-sitio.md) cuenta qué se usó para qué y cuánto podés confiar.

Los enunciados y los apuntes citados son de sus autores. La tipografía Archivo tiene licencia [OFL](site/fuentes/OFL.txt), y el conversor a PDF de `toolchain/`, [GPL 3.0 o posterior](toolchain/COPYING).
