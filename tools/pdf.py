#!/usr/bin/env python3
"""Arma los PDF para imprimir en build/pdf/, con el conversor de toolchain/.

Son uno por página de content/, más los que salen de lo mismo que el sitio:
    examenes/teorico-….pdf  cada examen de teoría, con la clave en otra hoja
    oral.pdf                todas las preguntas orales, con respuesta modelo y repreguntas
    repaso.pdf              los recuadros «Lo que no podés no saber» y qué no puede faltar en cada respuesta

Uso:
    tools/pdf.py                     los que cambiaron desde la última vez
    tools/pdf.py --todos             todos, aunque no hayan cambiado
    tools/pdf.py oral teoria/3.3     los que empiezan así, hayan cambiado o no
    tools/pdf.py --pendientes        solo dice cuántos cambiaron
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import string
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONTENIDO, ORAL, PREGUNTAS, SALIDA = RAIZ / "content", RAIZ / "oral", RAIZ / "preguntas", RAIZ / "build" / "pdf"
HUELLAS = SALIDA / ".huellas.json"  # de qué salió cada PDF, para no rehacer los que no cambiaron
CONVERSOR = RAIZ / "toolchain" / "bin" / "md2pdf"
ANCHO = 92  # letras que entran en un renglón de la hoja
ANCHO_HOJA, ALTO_HOJA = 470, 700  # en puntos, con un poco de aire
# Como el \needspace del conversor, pero exacto: ese a veces corta la hoja antes de tiempo.
JUNTAR = r"""```{=latex}
\makeatletter
\def\juntar#1{\par\penalty-100\begingroup\setlength\dimen@{#1}\dimen@ii\pagegoal\advance\dimen@ii-\pagetotal
  \ifdim\dimen@>\dimen@ii\ifdim\dimen@ii>\z@\vfil\fi\break\fi\endgroup}
\makeatother
```
"""


def cabecera(texto: str) -> tuple[dict, str]:
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    return (yaml.safe_load(m[1]), texto[m.end():]) if m else ({}, texto)


def medidas(svg: Path) -> tuple[float, float]:
    """Ancho y alto que ocupa un diagrama en la hoja, en puntos."""
    _, _, w, h = map(float, re.search(r'viewBox="([\d.\- ]+)"', svg.read_text(encoding="utf-8"))[1].split())
    escala = min(.75, ANCHO_HOJA / w)
    return w * escala, h * escala


def visible(celda: str) -> str:
    return re.sub(r"\[([^\]]*)\]\([^)]*\)|[*`\\]", lambda m: m[1] or "", celda).strip()


def repartir(filas: list[str]) -> list[str]:
    """Reparte el ancho de una tabla según lo que tiene cada columna; pandoc lo lee en los guiones."""
    pre = re.match(r"(> )?", filas[0])[0]
    celdas = [re.split(r"(?<!\\)\|", f.removeprefix(pre).strip().strip("|")) for f in filas]
    marcas = [c.strip() for c in celdas[1]]
    textos = [[visible(c) for c in f] for i, f in enumerate(celdas) if i != 1]
    anchos = []
    for k in range(len(marcas)):
        columna = [f[k] for f in textos if k < len(f)]
        palabra = max((len(p) for t in columna for p in re.split(r"[\s/]+", t)), default=3)
        media = (sum(len(t) ** 2 for t in columna) / max(1, len(columna))) ** .5
        minimo = palabra * 1.1 + 3  # la palabra más larga, en negrita, y el margen de la celda
        anchos.append((minimo, max(0, media - minimo)))
    sobra, falta = max(0, ANCHO - sum(m for m, _ in anchos)), sum(f for _, f in anchos)
    finales = [m + (sobra * f / falta if falta else sobra / len(anchos)) for m, f in anchos]
    guiones = [(":" if m.startswith(":") else "-") + "-" * max(2, round(a)) + (":" if m.endswith(":") else "-") for m, a in zip(marcas, finales)]
    return [filas[0], f"{pre}|{'|'.join(guiones)}|", *filas[2:]]


def preparar(md: str, carpeta: Path) -> str:
    """Una nota pensada para la pantalla, adaptada a la hoja."""
    sal, tabla, codigo = [], [], False

    def cerrar_tabla() -> None:
        sal.extend(repartir(tabla) if len(tabla) > 2 else tabla)
        tabla.clear()

    def enlace(m: re.Match) -> str:
        return m[0] if m[2].startswith("http") else m[1]  # en papel, un enlace a otra nota no lleva a ningún lado

    def imagen(m: re.Match) -> str:
        return f"![{m[1]}](<{(carpeta / m[2]).resolve()}>)"

    for linea in md.split("\n"):
        if linea.startswith("```"):
            codigo = not codigo
        if codigo or linea.startswith("```"):
            cerrar_tabla()
            sal.append(linea)
            continue
        linea = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", imagen, linea)
        linea = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", enlace, linea)
        linea = re.sub(r"^#(#+ )", r"\1", linea)
        if re.match(r"(> )?\|", linea):
            tabla.append(linea)
        else:
            cerrar_tabla()
            sal.append(linea)
    cerrar_tabla()
    return acompanar("\n".join(sal))


def acompanar(md: str) -> str:
    """Que un título o un rótulo no quede al pie de una hoja y lo que sigue en la otra. Achica el dibujo que no entra."""
    partes, codigo, saltos = re.split(r"(\n{2,})", md), False, {}  # bloque, separación, bloque…
    tipo = dict.fromkeys(range(-4, len(partes) + 1, 2), "")
    for i in range(0, len(partes), 2):
        bloque = partes[i]
        dentro, codigo = codigo, codigo ^ bool(bloque.count("```") % 2)
        if dentro:
            continue
        tipo[i] = ("título" if bloque.startswith("#") else "rótulo" if re.match(r"\*\*[^*]+\*\*[^*]{0,40}$|[^>|].{0,120}:$", bloque) else
                   "frase" if re.match(r"(?!\*Fuente)[\w¿«*`(].{0,120}$", bloque) else
                   "párrafo" if re.match(r"(?!\*Fuente)[\w¿«*`(].{0,420}$", bloque) else "")
        dibujos = [] if bloque.startswith(">") else re.findall(r"!\[[^\]]*\]\(<([^>]+)>\)", bloque)
        tabla = bloque.startswith("|")
        if tipo[i] in ("título", "rótulo") or not (dibujos or tabla or tipo[i - 2] == "rótulo"):
            continue
        arriba, j = 0, i
        while True:  # hasta dónde llega lo que tiene que ir junto
            previo = tipo[j - 2]
            if not (previo == "título" or tipo[j] != "título" and (previo == "rótulo" or previo == "frase" and (j == i or tipo[j - 4] == "título")
                                                                    or previo == "párrafo" and j == i and dibujos)):
                break
            j -= 2
            arriba += {"título": 45, "párrafo": 15 + len(partes[j]) // 6}.get(previo, 30)
        alto = 110 if tabla else 45
        if dibujos:
            tamanos = [medidas(Path(d)) for d in dibujos]
            pies, total = 45 * len(dibujos), sum(h for _, h in tamanos)
            escala = min(1, (ALTO_HOJA - arriba - pies) / total)
            if escala < 1:
                for d, (w, _) in zip(dibujos, tamanos):
                    partes[i] = partes[i].replace(f"](<{d}>)", f"](<{d}>){{width={w * escala / 28.45:.2f}cm}}")
            alto = total * escala + pies
        if j < i:
            saltos[j] = max(saltos.get(j, 0), arriba + alto)
    return "".join((f"\\juntar{{{saltos[i]:.0f}pt}}\n\n" if i in saltos else "") + x for i, x in enumerate(partes))


def al_final(md: str) -> str:
    """En las guías, las resoluciones van juntas después de las consignas, para no verlas antes de intentar."""
    md, _, fuentes = md.rstrip().rpartition("\n\n*Fuentes")
    consignas, resueltos = [], []
    for parte in re.split(r"(?m)^(?=## )", md):
        antes, hay, resuelto = parte.partition("\n### Resolución")
        consignas.append(antes.rstrip())
        if hay:  # los subtítulos de adentro suben un nivel, porque el ejercicio pasa a ser el título
            titulo, _, cuerpo = parte.partition("\n")[0], "", resuelto.partition("\n")[2]
            resueltos.append(f"{titulo}: resolución\n" + re.sub(r"(?m)^#### ", "### ", cuerpo.rstrip()))
    return "\n\n".join([*consignas, "\\newpage", *resueltos, f"*Fuentes{fuentes}"]) + "\n"


def nota(ruta: Path) -> str:
    meta, md = cabecera(ruta.read_text(encoding="utf-8"))
    rel = ruta.relative_to(CONTENIDO).as_posix()
    if rel.startswith("guias/"):
        md = al_final(md)
    md = preparar(md, ruta.parent)
    if rel.startswith("practico/") and "\n# Enunciado" in md:  # la solución empieza en otra hoja
        antes, _, resto = md.partition("\n# Enunciado")
        enunciado, _, solucion = resto.partition("\n# ")
        md = f"{antes}\n# Enunciado{enunciado}\n\n\\newpage\n\n# {solucion}"
    return armar(meta["title"], meta.get("subtitle", ""), md, indice=rel.startswith("teoria/"))


def armar(titulo: str, bajada: str, md: str, indice: bool, niveles: int = 1) -> str:
    datos = {"title": titulo, "subtitle": bajada, "ancho-imagenes": "100%"}
    if indice:
        datos |= {"toc": True, "toc-depth": niveles}
    return f"---\n{yaml.safe_dump(datos, allow_unicode=True, sort_keys=False)}---\n\n{JUNTAR}\n{md.strip()}\n"


def orales() -> list[dict]:
    """Las preguntas de oral/, con sus partes en Markdown."""
    todas = []
    for ruta in sorted(ORAL.glob("*.md")):
        meta, md = cabecera(ruta.read_text(encoding="utf-8"))
        for trozo in re.split(r"^## ", md, flags=re.M)[1:]:
            pregunta, _, resto = trozo.partition("\n")
            datos, *partes = re.split(r"^### ", resto, flags=re.M)
            campos = dict(re.findall(r"^(\w+): *(.+)$", datos, re.M))
            todas.append({"unidad": f"{meta['unidad']} {meta['titulo']}", "pregunta": pregunta.strip(), **campos,
                          "partes": {t.strip(): c.strip() for t, _, c in (p.partition("\n") for p in partes)}})
    return todas


def cuadernillo_oral() -> str:
    md, unidad = [], ""
    for o in orales():
        if o["unidad"] != unidad:
            unidad = o["unidad"]
            md.append(f"## {unidad}\n")
        muy = "Es de las más preguntadas. " if o["frecuencia"] == "alta" else ""
        md.append(f"### {o['pregunta']}\n\n*{muy}Apuntá a {o['minutos']} minutos.*\n")
        md += [f"**{titulo}**\n\n" + re.sub(r"(?<=\S)\n(?=!\[)", "\n\n", cuerpo) + "\n" for titulo, cuerpo in o["partes"].items()]
    intro = "> [!TIP] Cómo usarlo\n> Tapá la hoja, leé solo la pregunta y contestala **en voz alta**, con papel para dibujar. Recién después, compará.\n\n"
    return armar("Cuadernillo del oral", "Todas las preguntas, con respuesta modelo, repreguntas y errores",
                 intro + preparar("\n".join(md), ORAL), indice=True, niveles=2)


def repaso() -> str:
    md = ["> [!TIP] Para la última semana\n> Primero, los recuadros de cada unidad. Después, las preguntas que más salen: si te falta un punto de alguna, esa es la que hay que repasar.\n",
          "## Lo que no podés no saber\n"]
    for ruta in sorted((CONTENIDO / "teoria").glob("*.md")):
        meta, texto = cabecera(ruta.read_text(encoding="utf-8"))
        m = re.search(r"^> \[!IMPORTANT\] Lo que no podés no saber\n((?:>.*\n)+)", texto, re.M)
        if not m:
            sys.exit(f"{ruta.name}: no encuentro el recuadro «Lo que no podés no saber»")
        numero = re.match(r"[\d.]+\d|\d", ruta.name)[0]
        md += [f"### {numero} {meta['title']}\n", re.sub(r"^> ?", "", m[1], flags=re.M)]
    md.append("## Lo que más se pregunta, y qué no puede faltar\n")
    for o in orales():
        if o["frecuencia"] == "alta":
            md += [f"### {o['pregunta']}\n", re.sub(r"^- ", "- [ ] ", o["partes"]["Lo que no puede faltar"], flags=re.M) + "\n"]
    return armar("Repaso", "Lo mínimo de cada unidad y de cada pregunta", preparar("\n".join(md), CONTENIDO / "teoria"), indice=False)


CLAVE_DE = {"oficial": "La clave es de la cátedra", "estudiantes": "Las respuestas son de estudiantes, revisadas", "propia": "Las respuestas son propias"}
AL_FINAL = re.compile(r"(ambas|ambos|ambas cosas|las dos cosas|todas|todas las anteriores|ninguna|ninguna es correcta|ninguna de las (dos|anteriores))$", re.I)


def preguntas() -> dict[str, dict]:
    """Las de preguntas/, con las opciones mezcladas siempre igual: en el archivo la correcta suele ir primera."""
    todas = {}
    for ruta in sorted(PREGUNTAS.glob("*.md")):
        meta, md = cabecera(ruta.read_text(encoding="utf-8"))
        for trozo in re.split(r"^## ", md, flags=re.M)[1:]:
            qid, texto = re.match(r"\[([\w.]+-\d+)\] (.+)\n", trozo).groups()
            cuerpo = trozo.split("\n", 1)[1]
            campos = dict(re.findall(r"^(tipo|examen|fuente): (.+)$", cuerpo, re.M))
            opciones = [(o, x == "x") for x, o in re.findall(r"^- \[([ x])\] (.+)$", cuerpo, re.M)]
            parejas = re.findall(r"^- (?:(.+) )?=> (.+)$", cuerpo, re.M)
            if parejas:
                opciones = [(b, True) for b in dict.fromkeys(b for _, b in parejas)]
            if campos["tipo"] != "vf" and not all(o.isdigit() for o, _ in opciones):  # las que son números señalan partes de una figura
                fijas = [o for o in opciones if AL_FINAL.match(o[0])]
                opciones = [o for o in opciones if o not in fijas]
                random.Random(qid).shuffle(opciones)
                opciones += fijas
            todas[qid] = {"texto": texto, "tipo": campos["tipo"], "opciones": opciones, "fuera": bool(meta.get("fuera")),
                          "parejas": [(a, b) for a, b in parejas if a],
                          "examen": [e.strip().split("#") for e in campos.get("examen", "").split(",") if e.strip()],
                          "explica": " ".join(re.findall(r"^> ?(.+)$", cuerpo, re.M)),
                          "extra": re.sub(r"^(tipo|examen|fuente): .+$|^- \[[ x]\] .+$|^- .*=> .+$|^>.*$", "", cuerpo, flags=re.M).strip()}
    return todas


def teorico(e: dict, todas: dict[str, dict]) -> str:
    """Un examen de teoría para rendir en papel."""
    suyas = sorted(((int(re.match(r"\d+", n)[0]), n, q) for q in todas.values() for x, n in q["examen"] if x == e["id"]), key=lambda t: t[:2])
    md, clave = [], []
    for _, n, q in suyas:
        vf, fuera = q["tipo"] == "vf", " *(Fuera del programa 2026)*" if q["fuera"] else ""
        letras = string.ascii_lowercase[:len(q["opciones"])]
        # lo que ocupa, a ojo: 15 puntos por renglón, y 7 más entre una opción y la siguiente
        dibujos = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", q["extra"])
        textos = [q["texto"], *([] if vf else [o for o, _ in q["opciones"] + q["parejas"]]), *(l for l in q["extra"].split("\n") if "](" not in l)]
        alto = 15 * sum(1 + len(t) // 84 for t in textos) + (0 if vf or q["parejas"] else 7 * len(q["opciones"])) + 20 + sum(medidas(PREGUNTAS / d)[1] + 20 for d in dibujos)
        md += [f"\\juntar{{{min(alto, ALTO_HOJA - 20):.0f}pt}}", f"**{n}.** {q['texto']}{'\u00a0\u00a0 **V\u00a0/\u00a0F**' if vf else ''}{fuera}"]
        if q["extra"]:  # sin epígrafe: el texto que describe el dibujo a veces sopla la respuesta
            md.append(re.sub(r"!\[[^\]]*\]", "![]", q["extra"]))
        if q["parejas"]:  # los elementos con números y un renglón para la letra; un elemento que ya es un número no lo repite
            md.append("\n".join(f"\\_\\_\\_\\_ **{i}.**{'' if a == str(i) else ' ' + a}" for i, (a, _) in enumerate(q["parejas"], 1)))
            md.append("\n".join(f"**{a}.** {o}" for a, (o, _) in zip(letras, q["opciones"])))
        elif not vf:
            md.append("\n".join(f"- [ ] **{a}.** {o}" for a, (o, _) in zip(letras, q["opciones"])))
        de = dict(zip((o for o, _ in q["opciones"]), letras))
        bien = ("V" if q["opciones"][0][1] else "F") if vf else ", ".join(f"{i} {de[b]}" for i, (_, b) in enumerate(q["parejas"], 1)) or \
            ", ".join(a for a, (_, si) in zip(letras, q["opciones"]) if si)
        clave.append(f"**{n}.** **{bien}.** {q['explica']}")
    minutos = f" en {e['minutos']} minutos" if e.get("minutos") else ""
    cuando = "" if str(e["cuando"]).lower() in e["titulo"].lower() else f"{e['cuando']}. "
    emparejar = " En las de emparejar, escribí en cada línea la letra que va." if any(q["parejas"] for _, _, q in suyas) else ""
    intro = f"> [!TIP] {len(suyas)} preguntas{minutos}\n> {e['nota']} {CLAVE_DE[e['clave']]}, y está todo al final, en otra hoja. En las de varias opciones puede haber más de una correcta, y las marcas de más restan.{emparejar}\n"
    cuerpo = "\n\n".join([intro, *md, "\\newpage", "## Respuestas", *clave])
    return armar(e["titulo"], f"{cuando}Examen de teoría", preparar(cuerpo, PREGUNTAS), indice=False)


# Lo que le da forma al PDF. El resto de toolchain/ es para otros formatos.
CONVERSOR_ES = b"".join(p.read_bytes() for p in [CONVERSOR, *sorted((RAIZ / "toolchain" / "pandoc").rglob("*"))] if p.is_file() and "epub" not in p.name)


def huella(md: str) -> str:
    """Cambia si cambia el texto, un diagrama de los que usa o el conversor."""
    h = hashlib.sha256(CONVERSOR_ES)
    h.update(md.replace(str(RAIZ), "").encode())
    for d in sorted(set(re.findall(r"\]\(<([^>]+)>\)", md))):
        h.update(Path(d).read_bytes())
    return h.hexdigest()


def convertir(nombre: str, md: str, borradores: Path) -> tuple[str, bool, str]:
    destino = SALIDA / f"{nombre}.pdf"
    destino.parent.mkdir(parents=True, exist_ok=True)
    borrador = borradores / f"{nombre.replace('/', '__')}.md"
    borrador.write_text(md, encoding="utf-8")
    r = subprocess.run([CONVERSOR, "-y", "-o", destino, borrador], capture_output=True, text=True, cwd=RAIZ)
    avisos = [x.strip() for x in (r.stdout + r.stderr).splitlines() if re.search("AVISO\\]|CRÍTICO\\]|❌|No encontré", x)]
    if r.returncode:
        avisos.append((r.stderr or r.stdout)[-1500:])
    return nombre, r.returncode == 0, "\n".join(f"    {a}" for a in avisos)


def main() -> None:
    opciones, pedidos = {a for a in sys.argv[1:] if a.startswith("--")}, [a for a in sys.argv[1:] if not a.startswith("--")]
    if opciones - {"--todos", "--pendientes"}:
        sys.exit(__doc__)
    todas = preguntas()
    fuentes = {ruta.relative_to(CONTENIDO).with_suffix("").as_posix(): nota(ruta) for ruta in sorted(CONTENIDO.rglob("*.md"))}
    fuentes |= {f"examenes/teorico-{e['id']}": teorico(e, todas) for e in yaml.safe_load((RAIZ / "site" / "examenes.yaml").read_text(encoding="utf-8"))["teoricos"]}
    fuentes |= {"oral": cuadernillo_oral(), "repaso": repaso()}
    ahora = {n: huella(md) for n, md in fuentes.items()}
    antes = json.loads(HUELLAS.read_text(encoding="utf-8")) if HUELLAS.exists() else {}
    if pedidos:
        hacer = [n for n in fuentes if any(n.startswith(p.removeprefix("content/").removesuffix(".md")) for p in pedidos)]
        if not hacer:
            sys.exit("Ninguno empieza así.")
    else:
        hacer = [n for n in fuentes if "--todos" in opciones or antes.get(n) != ahora[n] or not (SALIDA / f"{n}.pdf").exists()]
        for viejo in SALIDA.rglob("*.pdf") if "--pendientes" not in opciones else []:  # de una página que ya no está
            if viejo.relative_to(SALIDA).with_suffix("").as_posix() not in fuentes:
                viejo.unlink()
    if "--pendientes" in opciones:
        print(len(hacer))
        return
    mal, nucleos = 0, os.cpu_count() or 2
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(nucleos if os.environ.get("CI") else max(1, min(6, nucleos - 2))) as hilos:
        for nombre, bien, avisos in hilos.map(lambda n: convertir(n, fuentes[n], Path(t)), hacer):
            mal += not bien
            print(f"{'ok ' if bien else 'MAL'} {nombre}.pdf" + (f"\n{avisos}" if avisos else ""), flush=True)
            antes = {k: v for k, v in antes.items() if k in fuentes and k != nombre} | ({nombre: ahora[nombre]} if bien else {})
            HUELLAS.write_text(json.dumps(antes, indent=0, sort_keys=True), encoding="utf-8")
    print(f"{len(hacer) - mal} de {len(hacer)} en {SALIDA}" if hacer else "Nada cambió: los PDF están al día.")
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()
