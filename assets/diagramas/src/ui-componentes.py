"""Una pantalla de ejemplo con los cuatro grupos de componentes de una interfaz señalados."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from uml import Dibujo, NOTA, NOTA_BORDE, SUAVE, TINTA, ancho  # noqa: E402

SAL = Path(__file__).resolve().parents[1]
W, X = 600, 22
GRIS = "#5b6876"
d = Dibujo("Pantalla para reservar un libro, con los componentes de navegación, informativos, de entrada y contenedores señalados")


def nombre(x, y, s, ancla="start"):
    d.texto(x, y, s, 11.5, ancla, cursiva=True, color=GRIS)


def grupo(y0, y1, s, detalle):
    """La llave de la derecha, con el nombre del grupo."""
    d.linea([(W + 10, y0), (W + 18, y0), (W + 18, y1), (W + 10, y1)])
    m = (y0 + y1) / 2
    d.linea([(W + 18, m), (W + 28, m)])
    d.texto(W + 34, m - 2, s, 14, negrita=True)
    d.texto(W + 34, m + 14, detalle, 12, color=GRIS)


d.rect(0, 0, W, 452, radio=6)
d.crudo(f'<path d="M0 34 V6 Q0 0 6 0 H{W - 6} Q{W} 0 {W} 6 V34 Z" fill="{SUAVE}" stroke="{TINTA}" stroke-width="1.3"/>', (0, 0), (W, 34))
d.texto(X, 22, "Biblioteca", 14, negrita=True)

# --- navegación: miga de pan y buscador
x = X
for i, t in enumerate(("Inicio", "Catálogo", "Informática")):
    if i:
        d.texto(x + 6, 66, "›", 14)
        x += 18
    d.texto(x, 66, t, 13, subrayado=i < 2, negrita=i == 2)
    x += ancho(t, 13, i == 2)
nombre(X, 86, "miga de pan")
d.rect(370, 48, 208, 27, radio=4)
d.texto(380, 66, "Buscar un libro", 13, color=GRIS)
d.crudo(f'<circle cx="560" cy="60" r="5.5" fill="none" stroke="{TINTA}" stroke-width="1.5"/><path d="M564 64 L569 69" stroke="{TINTA}" stroke-width="1.8"/>', (554, 54), (569, 69))
nombre(370, 90, "buscador")
grupo(48, 90, "De navegación", "moverse y encontrar")

# --- informativos: barra de progreso y tooltip
d.linea([(X, 106), (W - X, 106)], color="#c5ced8")
d.texto(X, 136, "Paso 2 de 3", 13)
d.rect(X + 84, 125, 150, 14, radio=7)
d.crudo(f'<rect x="{X + 84}" y="125" width="100" height="14" rx="7" fill="{TINTA}"/>', (X + 84, 125), (X + 184, 139))
nombre(X + 84, 158, "barra de progreso")
d.crudo(f'<circle cx="382" cy="132" r="10" fill="#ffffff" stroke="{TINTA}" stroke-width="1.3"/>', (372, 122), (392, 142))
d.texto(382, 137, "?", 13, "middle", negrita=True)
d.crudo(f'<path d="M398 132 L406 127 V120 Q406 116 410 116 H574 Q578 116 578 120 V144 Q578 148 574 148 H410 Q406 148 406 144 V137 Z" fill="{NOTA}" stroke="{NOTA_BORDE}" stroke-width="1.2"/>', (398, 116), (578, 148))
d.texto(492, 136, "Hasta tres por socio", 12.5, "middle")
nombre(406, 164, "tooltip")
grupo(118, 164, "Informativos", "explicar y avisar")

# --- de entrada: fecha, casilla, interruptor y botón
d.linea([(X, 180), (W - X, 180)], color="#c5ced8")
d.texto(X, 204, "Fecha de retiro", 13)
d.rect(X, 212, 130, 27, radio=4)
d.texto(X + 10, 230, "12/08/2026", 13)
d.crudo(f'<path d="M{X + 106} 219 h14 v13 h-14 z M{X + 106} 223.5 h14 M{X + 110} 216.5 v4 M{X + 116} 216.5 v4" fill="none" stroke="{TINTA}" stroke-width="1.3"/>', (X + 106, 216), (X + 120, 232))
nombre(X, 256, "campo de fecha")
d.rect(186, 217, 16, 16, radio=2)
d.crudo(f'<path d="M189 225 L193 229.5 L199.500 220.5" fill="none" stroke="{TINTA}" stroke-width="2"/>', (189, 220), (200, 230))
d.texto(210, 230, "Solo disponibles", 13)
nombre(186, 256, "casilla")
d.crudo(f'<rect x="340" y="216" width="34" height="18" rx="9" fill="{TINTA}"/><circle cx="365" cy="225" r="6.5" fill="#ffffff"/>', (340, 216), (374, 234))
d.texto(382, 230, "Avisarme", 13)
nombre(340, 256, "interruptor")
d.crudo(f'<rect x="480" y="210" width="98" height="30" rx="5" fill="{TINTA}"/>', (480, 210), (578, 240))
d.texto(529, 230, "Reservar", 13.5, "middle", negrita=True, color="#ffffff")
nombre(480, 256, "botón")
grupo(196, 256, "De entrada", "cargar y elegir datos")

# --- contenedores: acordeón
d.linea([(X, 272), (W - X, 272)], color="#c5ced8")
y = 286
for abierto, t in ((True, "Dónde se retira"), (False, "Reseñas")):
    d.rect(X, y, W - 2 * X, 26, relleno=SUAVE)
    s = f"M{X + 10} {y + 10} h10 l-5 7 z" if abierto else f"M{X + 12} {y + 8} v10 l7 -5 z"
    d.crudo(f'<path d="{s}" fill="{TINTA}"/>', (X + 10, y + 8), (X + 20, y + 18))
    d.texto(X + 28, y + 18, t, 13, negrita=abierto)
    y += 26
    if abierto:
        d.rect(X, y, W - 2 * X, 28)
        d.texto(X + 28, y + 18, "En el mostrador, de 8 a 20.", 13)
        y += 28
nombre(X, y + 17, "acordeón")
grupo(286, y + 17, "Contenedores", "agrupar y mostrar de a partes")

# --- otra vez navegación: paginación
d.linea([(X, 396), (W - X, 396)], color="#c5ced8")
for i, t in enumerate(("‹", "1", "2", "3", "›")):
    x = 236 + i * 28
    if t == "2":
        d.crudo(f'<rect x="{x - 11}" y="405" width="22" height="22" rx="4" fill="{TINTA}"/>', (x - 11, 405), (x + 11, 427))
    d.texto(x, 421, t, 13.5, "middle", negrita=t == "2", color="#ffffff" if t == "2" else TINTA)
nombre(292, 443, "paginación", "middle")
grupo(405, 443, "De navegación", "")

d.guardar(SAL / "ui-componentes.svg")
