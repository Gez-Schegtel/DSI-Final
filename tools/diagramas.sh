#!/usr/bin/env bash
# Regenera todos los SVG de assets/diagramas a partir de sus fuentes (.puml y .py).
# Uso: PLANTUML=/ruta/plantuml.jar tools/diagramas.sh [archivo.puml ...]
set -euo pipefail
raiz="$(cd "$(dirname "$0")/.." && pwd)"
src="$raiz/assets/diagramas/src"
out="$raiz/assets/diagramas"
jar="${PLANTUML:-$raiz/tools/plantuml.jar}"
cd "$src"
if [ $# -gt 0 ]; then puml=("$@"); else puml=(*.puml); fi
if [ -f "$jar" ]; then
  java -jar "$jar" -tsvg -charset UTF-8 -nbthread auto -o "$out" "${puml[@]}"
  # PlantUML dibuja a los actores con una línea finísima que casi no se ve.
  for f in "${puml[@]}"; do
    svg="$out/$(basename "$f" .puml).svg"
    [ ! -f "$svg" ] || perl -pi -e 's/(<(?:ellipse|path)\b[^>]*stroke:#1F2933;stroke-width:)0\.5;/${1}1.3;/g' "$svg"
  done
else
  echo "No encuentro PlantUML en $jar (definí PLANTUML=...). Salteo los .puml." >&2
fi
if [ $# -eq 0 ]; then for f in *.py; do python3 "$f"; done; fi
