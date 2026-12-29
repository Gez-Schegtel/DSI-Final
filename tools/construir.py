#!/usr/bin/env python3
"""Arma build/index.html: el sitio de estudio completo en un solo archivo.

Lee content/, oral/, preguntas/, tarjetas/, assets/diagramas/ y site/, convierte
el Markdown con pandoc y controla que nada quede roto: enlaces, imágenes,
preguntas sin respuesta correcta, exámenes incompletos, bloques que no existen.

Uso:
    tools/construir.py              arma el sitio
    tools/construir.py --control    solo controla, no escribe nada
    tools/construir.py -o otro.html

Si al lado de la salida hay una carpeta pdf/, cada página enlaza el suyo. Los archivos de
material/ se copian al lado de la salida; con --un-archivo no, y sus enlaces van al sitio publicado.
En GitHub Actions usa GITHUB_REPOSITORY para los enlaces de «Corregir» y SITIO_URL para la
vista previa.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml
from bs4 import BeautifulSoup, NavigableString

RAIZ = Path(__file__).resolve().parent.parent
CONTENIDO = RAIZ / "content"
DIAGRAMAS = RAIZ / "assets" / "diagramas"
MATERIAL = RAIZ / "material"  # los originales de la cátedra y de otros años, para bajar
SITIO = RAIZ / "site"
PUBLICADO = "https://gez-schegtel.github.io/DSI-Final"

TIPOS_NOTA = {"IMPORTANT": "clave", "TIP": "consejo", "WARNING": "ojo", "NOTE": "aparte", "EXAMPLE": "ejemplo"}
TIPOS_PREGUNTA = {"unica", "multiple", "vf", "emparejar"}
FRECUENCIAS = {"alta", "media", "baja"}

CLAVES = {"oficial", "estudiantes", "propia"}

# Orden de las páginas en el índice. Las que no estén acá dan error.
ORDEN = {
    "El final": ["00-como-es-el-final", "plan-de-estudio", "programa-2026", "relaciones"],
    "Teoría": None,  # todas las de content/teoria, por nombre
    "Cómo resolver el práctico": ["practico/guia", "examenes/que-descuentan"],
    "Guías de la cátedra, resueltas": ["guias/agregar-analisis", "guias/evaluar-docente", "guias/procesos-y-metodologias", "guias/1-entradas-y-salidas", "guias/2-clases", "guias/3-secuencias",
                                       "guias/4-casos-de-uso", "guias/5-realizacion", "guias/6-estados", "guias/7-patrones",
                                       "guias/despliegue-y-gestion", "guias/anteriores", "guias/cohesion-y-acoplamiento"],
    "Finales prácticos": ["practico/bicicletas", "practico/glam-eventos", "practico/growstronger", "practico/repuestos-de-motos",
                          "practico/viajes-compartidos", "practico/new-education",
                          "practico/agropecuario", "practico/beautiful", "practico/sonrisa-feliz",
                          "practico/parques-nacionales", "practico/clivixa", "practico/meteoritos"],
    "Parciales prácticos": ["practico/nodocircular", "practico/compras-2p", "practico/atp", "practico/feedtheworld", "practico/musculo-1p", "practico/club-ecuestre",
                            "practico/musculo-2p", "practico/off-side-1p", "practico/cielo", "practico/off-side-2p",
                            "practico/pinturas", "practico/el-arriero"],
    "Más casos para practicar": ["practico/biblioutn", "practico/leonas-del-sur", "practico/registrar-ticket",
                                 "practico/squatgym", "practico/arquitectura-restaurante", "examenes/otros-enunciados"],
    "Exámenes de teoría": ["examenes/teoricos", "examenes/orales", "examenes/preguntas-guia-gaona",
                           "examenes/viejos", "examenes/diseno-estructurado"],
    "Clases y originales": ["clases-y-videos", "originales", "material-original"],
    "Sobre el material": ["discrepancias", "sobre-este-sitio"],
}
# Las citas «Deni 5.1, p. 19-20» se enlazan solas a esa hoja: la unidad, el archivo de material/deni/ y cuántas hojas tiene.
DENI = {"1.1": ("1.1-metodologias", 15), "2.1": ("2.1-entradas-y-salidas", 10), "2.2": ("2.2-interfaces-graficas", 49),
        "2.3": ("2.3-interfaces-web", 19), "3.1": ("3.1-orientacion-a-objetos", 17), "3.2": ("3.2-uml", 105),
        "3.3": ("3.3-solid-y-grasp", 19), "4": ("4-arquitectura", 49), "5.1": ("5.1-proceso-unificado", 142),
        "5.2": ("5.2-metodologias-agiles", 6), "6.1": ("6-patrones", 65), "7": ("7-calidad-y-seguridad", 4)}
VISTAS = {"inicio", "leer", "examenes", "oral", "preguntas", "tarjetas"}  # las pestañas del sitio

errores: list[str] = []
anclas: list[tuple[str, str, str]] = []  # (dónde, id de página, título buscado): se controlan al final
internos: list[tuple[str, str]] = []  # (dónde, destino) de los enlaces «#…», que van a una vista del sitio
enlazados: set[Path] = set()  # los archivos de material/ que se enlazan desde algún lado


def error(donde: str, que: str) -> None:
    errores.append(f"{donde}: {que}")


# --- Markdown -----------------------------------------------------------------

def cabecera(texto: str) -> tuple[dict, str]:
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    return (yaml.safe_load(m[1]), texto[m.end():]) if m else ({}, texto)


def notas(md: str) -> str:
    """«> [!TIPO] Título» pasa a un div cercado, que pandoc convierte en <div class="nota …">."""
    sal, lineas, i = [], md.split("\n"), 0
    en_codigo = False
    while i < len(lineas):
        if lineas[i].startswith("```"):
            en_codigo = not en_codigo
        m = None if en_codigo else re.match(r"> \[!(\w+)\] *(.*)$", lineas[i])
        if not m:
            sal.append(lineas[i])
            i += 1
            continue
        i += 1
        cuerpo = []
        while i < len(lineas) and lineas[i].startswith(">"):
            cuerpo.append(re.sub(r"^> ?", "", lineas[i]))
            i += 1
        sal += ["", f"::::: {{.nota .{TIPOS_NOTA[m[1]]}}}", "::: titulo-nota", m[2], ":::", "", *cuerpo, ":::::", ""]
    return "\n".join(sal)


def pandoc(md: str) -> str:
    r = subprocess.run(
        ["pandoc", "-f", "markdown+hard_line_breaks-implicit_figures", "-t", "html5", "--mathml", "--wrap=none"],
        input=notas(md), capture_output=True, text=True, check=True)
    if r.stderr.strip():
        error("pandoc", r.stderr.strip())
    return r.stdout


def en_lote(partes: dict[str, str]) -> dict[str, str]:
    """Convierte muchos fragmentos con una sola llamada a pandoc."""
    claves = list(partes)
    if not claves:
        return {}
    md = "\n\n".join(f"<!--@@{i}-->\n\n{partes[c]}\n" for i, c in enumerate(claves))
    trozos = re.split(r"<!--@@(\d+)-->", pandoc(md))
    return {claves[int(trozos[k])]: trozos[k + 1].strip() for k in range(1, len(trozos), 2)}


# --- Diagramas ----------------------------------------------------------------

diagramas: dict[str, dict] = {}


def diagrama(nombre: str, donde: str) -> dict | None:
    if nombre in diagramas:
        return diagramas[nombre]
    ruta = DIAGRAMAS / f"{nombre}.svg"
    if not ruta.exists():
        error(donde, f"falta el diagrama {nombre}.svg")
        return None
    svg = ruta.read_text(encoding="utf-8")
    svg = re.sub(r"<\?.*?\?>|<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r'\s(?:data-[\w-]+|id)="[^"]*"', "", svg) if "url(#" not in svg and "href=\"#" not in svg else svg
    svg = svg.replace("font-family=\"'Liberation Sans'\"", "font-family=\"'Liberation Sans',Arial,Helvetica,sans-serif\"")
    svg = re.sub(r">\s+<", "><", svg).strip()
    m = re.search(r'viewBox="([\d.\- ]+)"', svg)
    _, _, ancho, alto = (float(v) for v in m[1].split())
    diagramas[nombre] = {"s": svg, "w": round(ancho), "h": round(alto)}
    return diagramas[nombre]


# --- HTML ---------------------------------------------------------------------

def id_pagina(rel: str) -> str:
    """content/teoria/3.2a-….md → teoria-3-2a; practico/guia → practico-guia."""
    if rel == "00-como-es-el-final":
        return "el-final"
    if rel == "plan-de-estudio":
        return "plan"
    if rel == "programa-2026":
        return "programa"
    if rel.startswith("teoria/"):
        base = rel.removeprefix("teoria/")
        m = re.match(r"(\d[\d.]*\w?)-", base)
        return "teoria-" + m[1].replace(".", "-")
    return rel.replace("/", "-")


def ascii_id(texto: str) -> str:
    import unicodedata
    t = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def citar(texto: str, donde: str) -> str:
    """Convierte cada «Deni 5.1, p. 19-20 y 47» en enlaces a esas hojas. Recibe y devuelve HTML."""
    def cita(m: re.Match) -> str:
        if m[2] not in DENI:
            error(donde, f"no hay apunte de Deni para la unidad {m[2]}")
            return m[0]
        nombre, hojas = DENI[m[2]]
        archivo = MATERIAL / "deni" / f"{nombre}.pdf"
        if not archivo.is_file():
            error(donde, f"archivo que no existe: {archivo.relative_to(RAIZ)}")
        enlazados.add(archivo)

        def hoja(n: re.Match) -> str:
            desde, hasta = int(n[2]), int(n[3] or n[2])
            if not desde <= hasta <= hojas or not desde:
                error(donde, f"«{m[0]}»: ese apunte tiene {hojas} hojas")
            return (f'<a class="archivo" href="material/deni/{nombre}.pdf#page={desde}" rel="noopener" target="_blank">'
                    f'{n[1]}{n[0].removeprefix(n[1])}</a>')
        primera = re.match(r"(Deni\s[\d.]+,\sp\.\s)(\d+)(?:-(\d+))?", m[0])
        return hoja(primera) + re.sub(r"()(\d+)(?:-(\d+))?", hoja, m[0][primera.end():])
    return re.sub(r"(Deni\s(\d(?:\.\d)?),\sp\.\s\d+(?:-\d+)?(?:(?:,\s|\sy\s)\d+(?:-\d+)?(?![\d.]*\w))*)", cita, texto)


def arreglar(fragmento: str, donde: str, carpeta: Path, rutas: dict[Path, str]) -> BeautifulSoup:
    """Enlaces entre notas, diagramas y tablas."""
    sopa = BeautifulSoup(fragmento, "html.parser")
    for a in sopa.find_all("a", href=True):
        h = a["href"]
        if h.startswith(("http://", "https://")):
            a["target"], a["rel"] = "_blank", "noopener"
        elif ".md" in h:
            archivo, _, ancla = h.partition("#")
            destino = (carpeta / archivo).resolve()
            if destino in rutas:
                a["href"] = "#" + rutas[destino]
                if ancla:
                    a["href"] += "--" + ascii_id(ancla)
                    anclas.append((donde, rutas[destino], ascii_id(ancla)))
            else:
                error(donde, f"enlace roto: {h}")
        elif "/material/" in h:
            ruta, numeral, hoja = h.partition("#")  # «#page=7» abre el PDF en esa hoja
            archivo = (carpeta / ruta).resolve()
            if hoja and not re.fullmatch(r"page=\d+", hoja):
                error(donde, f"después del # va page=número: {h}")
            if archivo.is_file() and archivo.is_relative_to(MATERIAL):
                enlazados.add(archivo)
                a["href"] = "material/" + archivo.relative_to(MATERIAL).as_posix() + numeral + hoja
                a["target"], a["rel"], a["class"] = "_blank", "noopener", "archivo"
            else:
                error(donde, f"archivo que no existe: {h}")
        elif re.fullmatch(r"#cb\d+-\d+", h):  # pandoc le pone un ancla a cada renglón de código
            a.unwrap()
        elif h.startswith("#"):
            internos.append((donde, h[1:]))
        else:
            error(donde, f"enlace raro: {h}")
    for t in sopa.find_all(string=re.compile(r"Deni\s\d")):
        if not t.find_parent(["a", "code", "h2", "h3"]):
            t.replace_with(BeautifulSoup(citar(html.escape(t, quote=False), donde), "html.parser"))
    for e in sopa.find_all(id=re.compile(r"^cb\d+(-\d+)?$")):  # y un id que se repite en todas las páginas
        del e["id"]
        if e.name == "span" and not e.attrs:
            e.unwrap()
    for img in sopa.find_all("img"):
        src = img["src"]
        nombre = Path(src).stem
        if not (carpeta / src).resolve().exists():
            error(donde, f"imagen rota: {src}")
        d = diagrama(nombre, donde)
        if not d:
            continue
        if not img.get("alt"):
            error(donde, f"imagen sin texto alternativo: {src}")
        fig = sopa.new_tag("figure", attrs={"class": "dibujo", "style": f"--w:{d['w']}px"})
        boton = sopa.new_tag("button", attrs={"type": "button", "class": "ampliar", "aria-label": f"Ampliar: {img.get('alt', nombre)}"})
        nueva = sopa.new_tag("img", attrs={"data-d": nombre, "alt": img.get("alt", ""), "width": d["w"], "height": d["h"]})
        boton.append(nueva)
        fig.append(boton)
        padre = img.parent
        img.replace_with(fig)
        if padre.name == "p":  # una figura no puede quedar adentro de un párrafo
            hijos = list(padre.contents)
            pos = hijos.index(fig)
            antes, despues = hijos[:pos], hijos[pos + 1:]
            for h in reversed(despues):
                h.extract()
            fig.extract()
            padre.insert_after(fig)
            resto = [h for h in despues if not (isinstance(h, NavigableString) and not h.strip()) and getattr(h, "name", "") != "br"]
            if resto:
                p = sopa.new_tag("p")
                for h in resto:
                    p.append(h)
                fig.insert_after(p)
            for h in reversed(antes):  # el salto de línea previo a la imagen
                if getattr(h, "name", "") == "br" or (isinstance(h, NavigableString) and not h.strip()):
                    h.extract()
                else:
                    break
            if not padre.get_text(strip=True) and not padre.find(True):
                padre.decompose()
    for t in sopa.find_all("table"):
        for x in t.find_all(["colgroup"]):
            x.decompose()
        columnas = [c.get_text(" ", strip=True) for c in t.find_all("th")]
        filas = t.find_all("tr")
        largo = max((len(c.get_text(" ", strip=True)) for f in filas for c in f.find_all("td")[1:]), default=0)
        ancha = len(columnas) >= 4 or (len(columnas) == 3 and largo > 45)  # en el celular se apila
        if ancha and max(len(f.find_all("td")) for f in filas) == len(columnas):
            t["class"] = "apilable"
            for f in filas:
                for titulo, celda in zip(columnas, f.find_all("td")):
                    celda["data-l"] = titulo
        caja = sopa.new_tag("div", attrs={"class": "tabla"})
        t.wrap(caja)
    for x in sopa.find_all(style=re.compile("text-align")):
        lado = re.search(r"text-align:\s*(\w+)", x["style"])[1]
        del x["style"]
        if lado != "left":
            x["class"] = [*x.get("class", []), "derecha" if lado == "right" else "centro"]
    return sopa


def cerrar(sopa) -> str:
    return re.sub(r"\n{2,}", "\n", str(sopa)).strip()


def pagina(ruta: Path, rutas: dict[Path, str]) -> dict:
    rel = ruta.relative_to(CONTENIDO).with_suffix("").as_posix()
    donde = f"content/{rel}.md"
    meta, md = cabecera(ruta.read_text(encoding="utf-8"))
    pid = rutas[ruta.resolve()]
    sopa = arreglar(pandoc(md), donde, ruta.parent, rutas)
    if sopa.find("h1"):
        error(donde, "usa un título de nivel 1: el título va en la cabecera")
    indice, vistos = [], set()
    for h in sopa.find_all(["h2", "h3", "h4", "h5"]):
        hid = f"{pid}--{ascii_id(h.get_text())}"
        while hid in vistos:
            hid += "-2"
        vistos.add(hid)
        h["id"] = hid
        if h.name == "h2":
            indice.append([hid, h.get_text(" ", strip=True)])
    for i, c in enumerate(sopa.select("ul.task-list input[type=checkbox]")):
        c["id"] = f"{pid}--casilla-{i + 1}"
        c["data-casilla"] = "1"
        if c.has_attr("disabled"):
            del c["disabled"]
        if c.parent.name == "label":  # el texto, en un solo elemento: la etiqueta es flexible y separaría cada enlace
            resto = sopa.new_tag("span")
            for x in list(c.next_siblings):
                resto.append(x.extract())
            c.insert_after(resto)
    for em in sopa.find_all("em"):
        if em.get_text().startswith(("Fuentes:", "Fuente:")) and em.parent.name == "p":
            em.parent["class"] = "fuentes"
    # En las guías, cada «### Resolución» queda plegada: primero se intenta y después se compara.
    ejercicios = [h for h in sopa.find_all("h3") if h.get_text().startswith("Resolución")] if rel.startswith("guias/") else []
    for h in ejercicios:
        caja, resumen, dentro = sopa.new_tag("details", attrs={"class": "resolucion"}), sopa.new_tag("summary"), sopa.new_tag("div", attrs={"class": "solucion"})
        h.insert_before(caja)
        for x in list(caja.next_siblings)[1:]:
            if getattr(x, "name", "") in ("h2", "h3") or "fuentes" in (getattr(x, "attrs", None) or {}).get("class", []):
                break
            dentro.append(x.extract())
        resumen.append(h.extract())
        caja.append(resumen)
        caja.append(dentro)
        if not dentro.get_text(strip=True):
            error(donde, "hay una resolución vacía")
    if rel.startswith("guias/") and not ejercicios:
        error(donde, "una guía necesita al menos una sección «### Resolución»")
    # En los casos resueltos la solución queda tapada hasta que se pide.
    if rel.startswith("practico/") and rel != "practico/guia":
        enunciado = next((h for h in sopa.find_all("h2") if h.get_text().startswith("Enunciado")), None)
        if not enunciado:
            error(donde, "un caso resuelto necesita la sección «Enunciado»")
        else:
            siguiente = enunciado.find_next_sibling("h2")
            tapada = sopa.new_tag("div", attrs={"class": "solucion", "id": f"{pid}--solucion"})
            siguiente.insert_before(tapada)
            for x in list(tapada.next_siblings):
                tapada.append(x.extract())
    texto = sopa.get_text(" ")
    unidad = re.match(r"teoria/(\d[\d.]*)", rel)
    return {"id": pid, "md": donde, "titulo": meta["title"], "corto": meta.get("corto", ""), "bajada": meta.get("subtitle", ""), "unidad": unidad[1].rstrip(".") if unidad else "",
            "de": unidad[1].rstrip(".") if unidad else meta.get("temas", ""),  # de qué unidad son sus preguntas y tarjetas
            "ejercicios": len(ejercicios),
            "minutos": max(1, round(len(texto.split()) / 190)), "indice": indice, "vistos": vistos, "html": cerrar(sopa)}


# --- Preguntas, tarjetas y oral -----------------------------------------------

def sin_p(h: str) -> str:
    """Saca el <p> cuando el fragmento es un solo párrafo."""
    m = re.fullmatch(r"<p>((?:(?!</?p>).)*)</p>", h.strip(), re.S)
    return m[1] if m else h.strip()


def leer_preguntas(ruta: Path, rutas: dict[Path, str]) -> list[dict]:
    donde = f"preguntas/{ruta.name}"
    meta, md = cabecera(ruta.read_text(encoding="utf-8"))
    partes, crudo = {}, []
    for bloque in re.split(r"^## ", md, flags=re.M)[1:]:
        m = re.match(r"\[([\w.]+-\d+)\] (.+)\n", bloque)
        if not m:
            error(donde, f"encabezado inválido: {bloque[:50]!r}")
            continue
        qid, cuerpo = m[1], bloque[m.end():]
        tipo = re.search(r"^tipo: (\w+)$", cuerpo, re.M)
        fuente = re.search(r"^fuente: (.+)$", cuerpo, re.M)
        examen = re.search(r"^examen: (.+)$", cuerpo, re.M)
        salio = [t.strip().partition("#")[::2] for t in examen[1].split(",")] if examen else []
        if any(not re.fullmatch(r"\d+[a-z]?", n) for _, n in salio):
            error(f"{donde} {qid}", "en «examen:» cada uno se escribe id#número, por ejemplo t1-2024#8a")
        opciones = re.findall(r"^- \[([ x])\] (.+)$", cuerpo, re.M)
        parejas = re.findall(r"^- (?:(.+) )?=> (.+)$", cuerpo, re.M)  # elemento => su pareja; sin elemento, una pareja que sobra
        explica = "\n".join(re.findall(r"^> ?(.*)$", cuerpo, re.M))
        extra = re.sub(r"^(tipo|examen|fuente): .+$|^- \[[ x]\] .+$|^- .*=> .+$|^>.*$", "", cuerpo, flags=re.M).strip()
        bien = [i for i, (x, _) in enumerate(opciones) if x == "x"]
        filas = [a for a, _ in parejas if a]
        if tipo and tipo[1] == "emparejar":  # las opciones son las parejas, y «bien», cuál le toca a cada fila
            unicas = list(dict.fromkeys(b for _, b in parejas))
            opciones, bien = [("", b) for b in unicas], [unicas.index(b) for a, b in parejas if a]
        if not tipo or tipo[1] not in TIPOS_PREGUNTA:
            error(f"{donde} {qid}", "tipo ausente o desconocido")
        elif bool(parejas) != (tipo[1] == "emparejar"):
            error(f"{donde} {qid}", "las líneas «- esto => aquello» van en las de tipo emparejar, y solo en esas")
        elif tipo[1] == "emparejar" and len(filas) < 2:
            error(f"{donde} {qid}", "para emparejar hacen falta al menos dos elementos")
        elif tipo[1] in ("unica", "vf") and len(bien) != 1:
            error(f"{donde} {qid}", f"tiene {len(bien)} correctas y es de tipo {tipo[1]}")
        elif not bien:
            error(f"{donde} {qid}", "no tiene ninguna correcta")
        if not fuente:
            error(f"{donde} {qid}", "no tiene fuente")
        if not explica.strip():
            error(f"{donde} {qid}", "no tiene explicación")
        if re.search(r"\b(primera|segunda|tercera|cuarta|quinta|última) (opción|es|está|se)\b", explica):
            error(f"{donde} {qid}", "la explicación nombra una opción por su posición, y el sitio las mezcla")
        if len(opciones) < 2:
            error(f"{donde} {qid}", "tiene menos de dos opciones")
        partes[f"{qid}/q"] = m[2]
        partes[f"{qid}/x"] = extra
        partes[f"{qid}/e"] = explica
        partes |= {f"{qid}/{i}": o for i, (_, o) in enumerate(opciones)} | {f"{qid}/f{i}": a for i, a in enumerate(filas)}
        crudo.append((qid, tipo[1] if tipo else "unica", fuente[1] if fuente else "", len(opciones), len(filas), bien, salio))
    h = en_lote({k: v for k, v in partes.items() if v})
    for k in h:
        if k.endswith("/x"):  # un diagrama o un trozo de código
            h[k] = cerrar(arreglar(h[k], f"{donde} {k[:-2]}", ruta.parent, rutas))
        elif not k.endswith("/e") and re.search(r"<[ou]l\b", h[k]):
            error(f"{donde} {k.split('/')[0]}", f"empieza con un número o un guion y quedó como lista: {partes[k][:50]!r}")
    return [{"id": q, "u": str(meta["unidad"]), "tipo": t, "q": sin_p(h[f"{q}/q"]), "x": h.get(f"{q}/x", ""),
             "o": [sin_p(h[f"{q}/{i}"]) for i in range(n)], "ok": bien, "e": h.get(f"{q}/e", ""), "f": citar(html.escape(f, quote=False), f"{donde} {q}"), "ex": salio,
             **({"fi": [sin_p(h[f"{q}/f{i}"]) for i in range(m)]} if m else {})}
            for q, t, f, n, m, bien, salio in crudo]


def leer_tarjetas(ruta: Path) -> list[dict]:
    meta, md = cabecera(ruta.read_text(encoding="utf-8"))
    partes, ids = {}, []
    for bloque in re.split(r"^### ", md, flags=re.M)[1:]:
        frente, _, dorso = bloque.partition("\n")
        if not dorso.strip():
            error(f"tarjetas/{ruta.name}", f"tarjeta sin respuesta: {frente}")
        tid = f"{meta['unidad']}-" + hashlib.sha1(frente.strip().encode()).hexdigest()[:8]
        if tid in ids:
            error(f"tarjetas/{ruta.name}", f"tarjeta repetida: {frente}")
        ids.append(tid)
        partes[f"{tid}/a"], partes[f"{tid}/b"] = frente, dorso
    h = en_lote(partes)
    return [{"id": t, "u": str(meta["unidad"]), "a": sin_p(h[f"{t}/a"]), "b": h[f"{t}/b"]} for t in ids]


SECCIONES = {"Lo que no puede faltar": "lista", "Dibujo": "dibujo", "Respuesta modelo": "modelo",
             "Te puede repreguntar": "repreguntas", "Errores que te bajan la nota": "errores"}


def leer_oral(ruta: Path, rutas: dict[Path, str]) -> list[dict]:
    donde = f"oral/{ruta.name}"
    meta, md = cabecera(ruta.read_text(encoding="utf-8"))
    partes, crudo = {}, []
    for bloque in re.split(r"^## ", md, flags=re.M)[1:]:
        titulo, _, cuerpo = bloque.partition("\n")
        dato = {k: (re.search(rf"^{k}: (.+)$", cuerpo, re.M) or [None, None])[1] for k in ("id", "frecuencia", "minutos")}
        if not dato["id"] or not re.fullmatch(r"[a-z0-9-]+", dato["id"]):
            error(donde, f"falta el id de «{titulo}»")
            continue
        if dato["frecuencia"] not in FRECUENCIAS or not (dato["minutos"] or "").isdigit():
            error(donde, f"frecuencia o minutos inválidos en «{titulo}»")
        partes[f"{dato['id']}/q"] = titulo
        trozos = re.split(r"^### (.+)\n", cuerpo, flags=re.M)
        for k in range(1, len(trozos), 2):
            if trozos[k] not in SECCIONES:
                error(donde, f"sección desconocida «{trozos[k]}» en «{titulo}»")
                continue
            partes[f"{dato['id']}/{SECCIONES[trozos[k]]}"] = trozos[k + 1]
        for falta in ("lista", "modelo", "repreguntas", "errores"):
            if f"{dato['id']}/{falta}" not in partes:
                error(donde, f"falta la sección {falta} en «{titulo}»")
        crudo.append(dato)
    h = en_lote(partes)
    sal = []
    for d in crudo:
        o = d["id"]
        sopas = {s: arreglar(h[f"{o}/{s}"], f"{donde} {o}", ruta.parent, rutas) for s in SECCIONES.values() if f"{o}/{s}" in h}

        def items(s):
            return ["".join(str(x) for x in li.contents).strip() for li in sopas[s].find_all("li")] if s in sopas else []
        rep = []
        for r in items("repreguntas"):
            p, flecha, r2 = r.partition("→")
            if not flecha:
                error(f"{donde} {o}", f"repregunta sin respuesta: {p[:60]}")
            rep.append([p.strip(), r2.strip()])
        sal.append({"id": o, "u": str(meta["unidad"]), "q": sin_p(h[f"{o}/q"]), "fr": d["frecuencia"], "min": int(d["minutos"] or 3),
                    "lista": items("lista"), "dibujo": cerrar(sopas["dibujo"]) if "dibujo" in sopas else "",
                    "modelo": cerrar(sopas["modelo"]) if "modelo" in sopas else "", "rep": rep, "errores": items("errores")})
    return sal


# --- Exámenes -----------------------------------------------------------------

def leer_examenes(paginas: list[dict], preguntas: list[dict]) -> dict:
    """site/examenes.yaml contra las páginas y las preguntas: que no falte ninguno de los dos lados."""
    donde = "site/examenes.yaml"
    datos, sal = yaml.safe_load((SITIO / "examenes.yaml").read_text(encoding="utf-8")), {}
    for lista, grupo in {"finales": "Finales prácticos", "parciales": "Parciales prácticos", "otros": "Más casos para practicar"}.items():
        estan = [x["pagina"] for x in datos[lista]]
        deben = {p["id"] for p in paginas if p["grupo"] == grupo} | ({"examenes-viejos"} if lista == "otros" else set())
        for x in deben - set(estan):
            error(donde, f"falta {x} en «{lista}»")
        for x in [x for x in estan if x not in deben or estan.count(x) > 1]:
            error(donde, f"{x} sobra en «{lista}»")
        sal[lista] = [[x["pagina"], x["nombre"], str(x["cuando"]), x["pide"]] for x in datos[lista]]
    usadas: dict[str, list] = {}
    for q in preguntas:
        for e, n in q["ex"]:
            usadas.setdefault(e, []).append((int(re.match(r"\d+", n)[0]), n, q["id"]))
    for e in set(usadas) - {t["id"] for t in datos["teoricos"]}:
        error(donde, f"hay preguntas del examen {e}, que no está en la lista")
    sal["teoricos"] = []
    for t in datos["teoricos"]:
        l = sorted(usadas.get(t["id"], []))
        numeros = [n for _, n, _ in l]
        huecos = set(range(1, max((n for n, _, _ in l), default=1) + 1)) - {n for n, _, _ in l}
        if huecos and not t.get("faltan"):
            error(donde, f"a {t['id']} le faltan las preguntas {sorted(huecos)}")
        for n in {n for n in numeros if numeros.count(n) > 1}:
            error(donde, f"{t['id']}#{n} está en más de una pregunta")
        if t["clave"] not in CLAVES:
            error(donde, f"{t['id']}: la clave tiene que ser una de {sorted(CLAVES)}")
        sal["teoricos"].append({**{k: t.get(k) for k in ("id", "titulo", "corto", "minutos", "clave", "nota")},
                                "cuando": str(t["cuando"]), "reloj": t.get("reloj", True), "faltan": bool(t.get("faltan")), "qs": [[n, q] for _, n, q in l]})
    return sal


# --- Plan ---------------------------------------------------------------------

def expandir(clave: str, preguntas: dict[str, list[str]], donde: str) -> list[str]:
    unidad, _, lista = clave.partition(":")
    if unidad not in preguntas:
        error(donde, f"no hay preguntas de la unidad {unidad}")
        return []
    if not lista:
        return preguntas[unidad]
    sal = []
    for tramo in lista.split(","):
        a, _, b = tramo.partition("-")
        for n in range(int(a), int(b or a) + 1):
            q = f"{unidad}-{n:02d}"
            if q not in preguntas[unidad]:
                error(donde, f"no existe la pregunta {q}")
            sal.append(q)
    return sal


def leer_plan(paginas: list[dict], oral: list[dict], preguntas: list[dict], examenes: dict, fuera: set[str]) -> list[dict]:
    donde = "site/plan.yaml"
    por_unidad: dict[str, list[str]] = {}
    for q in preguntas:
        por_unidad.setdefault(q["u"], []).append(q["id"])
    ids_pag, ids_oral = {p["id"] for p in paginas}, {o["id"] for o in oral}
    vistas = VISTAS | {f"examen-{t['id']}" for t in examenes["teoricos"]}
    bloques, usadas_q, usados_o, usadas_p = [], [], [], set()
    for i, b in enumerate(yaml.safe_load((SITIO / "plan.yaml").read_text(encoding="utf-8")), 1):
        for p in b.get("leer", []):
            if p not in ids_pag:
                error(donde, f"bloque {i}: no existe la página {p}")
            usadas_p.add(p)
        for o in b.get("decir", []):
            if o not in ids_oral:
                error(donde, f"bloque {i}: no existe la pregunta oral {o}")
            usados_o.append(o)
        qs = [q for c in b.get("preguntas", []) for q in expandir(str(c), por_unidad, f"{donde}, bloque {i}")]
        usadas_q += qs
        for t in b.get("tareas", []):
            if t["ir"] not in ids_pag | vistas:
                error(donde, f"bloque {i}: no existe {t['ir']}")
        bloques.append({"titulo": b["titulo"], "leer": b.get("leer", []), "decir": b.get("decir", []), "preguntas": qs,
                        "tareas": [[f"{i}-{ascii_id(t['texto'])[:32].strip('-')}", t["texto"], t["ir"]] for t in b.get("tareas", [])]})
    for repetida in {q for q in usadas_q if usadas_q.count(q) > 1} | {o for o in usados_o if usados_o.count(o) > 1}:
        error(donde, f"{repetida} está en más de un bloque")
    for falta in ids_oral - set(usados_o):
        error(donde, f"la pregunta oral {falta} no está en ningún bloque")
    for q in preguntas:  # las que solo están en un examen se guardan para rendirlo
        if q["id"] not in usadas_q and not q["ex"] and q["u"] not in fuera:
            error(donde, f"la pregunta {q['id']} no está en ningún bloque ni en un examen")
        if q["id"] in usadas_q and q["u"] in fuera:
            error(donde, f"la pregunta {q['id']} es de un tema fuera del programa")
    for falta in {p["id"] for p in paginas if p["id"].startswith("teoria-")} - usadas_p:
        error(donde, f"la página {falta} no está en ningún bloque")
    tabla = re.findall(r"^\| (\d+) \| (.+?) \|", (CONTENIDO / "plan-de-estudio.md").read_text(encoding="utf-8"), re.M)
    tabla = [(n, t) for n, t in tabla if not t.startswith("Tarjetas")]
    filas = [t for n, t in tabla if t[0].isupper() or t.startswith("**")]
    filas = filas[-len(bloques):]
    for i, (b, t) in enumerate(zip(bloques, filas), 1):
        if not re.sub(r"\*\*", "", t).startswith(b["titulo"]):
            error("content/plan-de-estudio.md", f"bloque {i}: la tabla dice «{t}» y el plan, «{b['titulo']}»")
    if len(filas) != len(bloques):
        error("content/plan-de-estudio.md", f"la tabla tiene {len(filas)} bloques y el plan, {len(bloques)}")
    return bloques


# --- Armado -------------------------------------------------------------------

def json_html(x) -> str:
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028")


def fuente64(nombre: str) -> str:
    return base64.b64encode((SITIO / "fuentes" / nombre).read_bytes()).decode()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--salida", type=Path, default=RAIZ / "build" / "index.html")
    ap.add_argument("--control", action="store_true", help="controla sin escribir")
    ap.add_argument("--un-archivo", action="store_true", help="no copia material/: sus enlaces van al sitio publicado")
    args = ap.parse_args()

    ORDEN["Teoría"] = sorted(p.relative_to(CONTENIDO).with_suffix("").as_posix() for p in (CONTENIDO / "teoria").glob("*.md"))
    orden = [(g, r) for g, l in ORDEN.items() for r in l]
    existentes = {p.relative_to(CONTENIDO).with_suffix("").as_posix() for p in CONTENIDO.rglob("*.md")}
    for falta in existentes - {r for _, r in orden}:
        error("tools/construir.py", f"content/{falta}.md no está en ORDEN")
    rutas = {(CONTENIDO / f"{r}.md").resolve(): id_pagina(r) for _, r in orden}

    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as ex:
        f_pag = [ex.submit(pagina, CONTENIDO / f"{r}.md", rutas) for _, r in orden]
        por_nombre = lambda d: sorted((RAIZ / d).glob("*.md"))
        f_pre = [ex.submit(leer_preguntas, p, rutas) for p in por_nombre("preguntas")]
        f_tar = [ex.submit(leer_tarjetas, p) for p in por_nombre("tarjetas")]
        f_ora = [ex.submit(leer_oral, p, rutas) for p in por_nombre("oral")]
        paginas = [f.result() for f in f_pag]
        preguntas = [q for f in f_pre for q in f.result()]
        tarjetas = [t for f in f_tar for t in f.result()]
        oral = [o for f in f_ora for o in f.result()]
    for p, (g, _) in zip(paginas, orden):
        p["grupo"] = g
    titulos = {p["id"]: p.pop("vistos") for p in paginas}
    for donde, pid, ancla in anclas:
        if f"{pid}--{ancla}" not in titulos[pid]:
            error(donde, f"enlace a una sección que no existe: {pid}, «{ancla}»")
    ids_o = [o["id"] for o in oral]
    for r in {i for i in ids_o if ids_o.count(i) > 1}:
        error("oral", f"id repetido: {r}")
    unidades, fuera = {}, set()
    for d in ("oral", "preguntas", "tarjetas"):
        for r in por_nombre(d):
            meta, _ = cabecera(r.read_text(encoding="utf-8"))
            unidades.setdefault(str(meta["unidad"]), meta["titulo"])
            if meta.get("fuera"):
                fuera.add(str(meta["unidad"]))
    for u in unidades:
        if not any(p["de"] == u for p in paginas):
            error("content", f"ninguna página explica la unidad {u}")
    examenes = leer_examenes(paginas, preguntas)
    plan = leer_plan(paginas, oral, preguntas, examenes, fuera)
    destinos = {p["id"] for p in paginas} | VISTAS | {f"oral-{o}" for o in ids_o} | {f"examen-{t['id']}" for t in examenes["teoricos"]}
    for donde, h in internos:
        if h not in destinos and not (re.fullmatch(r"bloque-\d+", h) and 0 < int(h[7:]) <= len(plan)):
            error(donde, f"enlace a algo que no existe en el sitio: #{h}")

    usados = set(diagramas)
    for sobra in sorted({p.stem for p in DIAGRAMAS.glob("*.svg")} - usados):
        print(f"  aviso: {sobra}.svg no se usa en ningún lado")
    for sobra in sorted({p for p in MATERIAL.rglob("*") if p.is_file()} - enlazados):
        print(f"  aviso: {sobra.relative_to(RAIZ)} no se enlaza desde ningún lado")
    if errores:
        print(f"\n{len(errores)} problemas:", *sorted(errores), sep="\n  ", file=sys.stderr)
        return 1
    print(f"{len(paginas)} páginas, {len(oral)} preguntas orales, {len(preguntas)} de opción múltiple, "
          f"{len(tarjetas)} tarjetas, {len(diagramas)} diagramas, {len(plan)} bloques.\n"
          f"Exámenes: {len(examenes['finales'])} finales y {len(examenes['parciales'])} parciales prácticos, "
          f"{len(examenes['teoricos'])} de teoría. Todo cierra.")
    if args.control:
        return 0

    articulos = "\n".join(
        f'<article class="pagina" id="pag-{p["id"]}" data-pagina="{p["id"]}" hidden>\n{p.pop("html")}\n</article>' for p in paginas)
    for p in paginas:
        pdf = f"pdf/{p['md'].removeprefix('content/').removesuffix('.md')}.pdf"
        p["pdf"] = pdf if (args.salida.parent / pdf).exists() else ""
    for e in examenes["teoricos"]:
        pdf = f"pdf/examenes/teorico-{e['id']}.pdf"
        e["pdf"] = pdf if (args.salida.parent / pdf).exists() else ""
    cuadernillos = [n for n in ("oral", "repaso") if (args.salida.parent / "pdf" / f"{n}.pdf").exists()]
    repo = os.environ.get("GITHUB_REPOSITORY")
    datos = {"paginas": paginas, "oral": oral, "preguntas": preguntas, "tarjetas": tarjetas, "plan": plan, "examenes": examenes,
             "unidades": unidades, "fuera": sorted(fuera), "diagramas": dict(sorted(diagramas.items())), "cuadernillos": cuadernillos,
             "repo": {"url": f"https://github.com/{repo}", "rama": os.environ.get("GITHUB_REF_NAME") or "main"} if repo else None}
    estilo = (SITIO / "estilo.css").read_text(encoding="utf-8")
    estilo = estilo.replace("fuentes/archivo-normal.woff2", "data:font/woff2;base64," + fuente64("archivo-normal.woff2"))
    estilo = estilo.replace("fuentes/archivo-italic.woff2", "data:font/woff2;base64," + fuente64("archivo-italic.woff2"))
    salida = (SITIO / "plantilla.html").read_text(encoding="utf-8")
    args.salida.parent.mkdir(parents=True, exist_ok=True)
    url, vista = os.environ.get("SITIO_URL", "").rstrip("/"), ""
    if url:  # al compartir el enlace, la vista previa necesita direcciones completas
        shutil.copy(RAIZ / "assets" / "vista-previa.png", args.salida.parent / "vista-previa.png")
        vista = (f'<meta property="og:url" content="{html.escape(url)}/">\n<meta property="og:image" content="{html.escape(url)}/vista-previa.png">\n'
                 '<meta name="twitter:card" content="summary_large_image">')
    for marca, valor in {"/*ESTILO*/": estilo, "<!--VISTA-->": vista, "<!--ARTICULOS-->": articulos, "/*DATOS*/": json_html(datos),
                         "/*APP*/": (SITIO / "app.js").read_text(encoding="utf-8")}.items():
        assert salida.count(marca) == 1, marca
        salida = salida.replace(marca, valor)
    if args.un_archivo:
        for comilla in ('"', '\\"'):  # en las páginas, y adentro de los datos
            salida = salida.replace(f"href={comilla}material/", f"href={comilla}{url or PUBLICADO}/material/")
    args.salida.write_text(salida, encoding="utf-8")
    if not args.un_archivo and MATERIAL.is_dir():
        shutil.copytree(MATERIAL, args.salida.parent / "material", dirs_exist_ok=True)
    print(f"{args.salida}: {args.salida.stat().st_size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
