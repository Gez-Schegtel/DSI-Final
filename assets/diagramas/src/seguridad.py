"""Escenario de seguridad y tácticas (Bass, 4ª ed., c. 11)."""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "tools"))
from uml import Dibujo, TINTA, SUAVE  # noqa: E402

SAL = AQUI.parent
GRIS = "#52606d"


def tacticas():
    d = Dibujo("Tácticas de seguridad: ante un ataque se puede detectar, resistir, reaccionar y recuperarse; cada una agrupa tácticas concretas")
    cols = [
        ("Detectar", ["Detectar intrusiones", "Detectar denegación", "de servicio", "Verificar integridad", "de los mensajes", "Detectar anomalías", "en las entregas"]),
        ("Resistir", ["Identificar, autenticar", "y autorizar actores", "Limitar el acceso", "Limitar la exposición", "Cifrar datos", "Separar entidades", "Validar entradas"]),
        ("Reaccionar", ["Revocar el acceso", "Restringir el inicio", "de sesión", "Informar a los", "actores"]),
        ("Recuperarse", ["Restaurar servicios", "y datos", "Auditar", "No repudio"]),
    ]
    continuan = {"de servicio", "de los mensajes", "en las entregas", "y autorizar actores", "de sesión", "actores", "y datos"}
    w, sep = 168, 14
    total = 4 * w + 3 * sep
    r = d.rect(total / 2 - 60, 0, 120, 32, SUAVE, radio=6)
    d.texto(total / 2, 21, "Ataque", 14, "middle", negrita=True)
    d.linea([(total / 2, 32), (total / 2, 48)])
    d.linea([(w / 2, 48), (total - w / 2, 48)])
    for i, (t, filas) in enumerate(cols):
        x = i * (w + sep)
        d.relacion([(x + w / 2, 48), (x + w / 2, 66)], fin="llena")
        d.rect(x, 66, w, 32, SUAVE)
        d.texto(x + w / 2, 87, t, 14, "middle", negrita=True)
        d.rect(x, 98, w, 160)
        y = 118
        for f in filas:
            if f in continuan:
                y -= 5
                d.texto(x + 22, y, f, 12)
            else:
                d.crudo(f'<circle cx="{x + 13}" cy="{y - 4}" r="2.2" fill="{TINTA}"/>', (x + 11, y - 6), (x + 15, y - 2))
                d.texto(x + 22, y, f, 12)
            y += 20
    d.guardar(SAL / "seguridad-tacticas.svg")


def escenario():
    d = Dibujo("Escenario concreto de seguridad: un empleado descontento, en forma remota, intenta modificar la tabla de sueldos durante la operación normal; el sistema mantiene un registro de auditoría y los datos se restauran en un día")
    y, h = 40, 84
    izq = d.rect(0, y, 128, h, SUAVE, radio=6)
    med = d.rect(256, y - 24, 196, h + 34, "#ffffff", radio=6)
    der = d.rect(580, y, 128, h, SUAVE, radio=6)

    def bloque(cx, y0, titulo, lineas):
        d.texto(cx, y0, titulo, 13, "middle", negrita=True)
        for i, l in enumerate(lineas):
            d.texto(cx, y0 + 18 + 15 * i, l, 12, "middle")

    bloque(64, y + 24, "Fuente", ["Empleado descon-", "tento, a distancia"])
    bloque(354, y - 3, "Artefacto", ["Tabla de sueldos"])
    d.linea([(270, y + 28), (438, y + 28)], color="#9aa5b1")
    bloque(354, y + 50, "Entorno", ["Operación normal"])
    bloque(644, y + 24, "Medida", ["Datos correctos", "en menos de un día"])
    d.relacion([izq.der(), med.izq()], fin="llena")
    d.relacion([med.der(), der.izq()], fin="llena")
    bloque(192, y + 6, "Estímulo", [])
    d.texto(192, y + 60, "Intenta modificar", 12, "middle")
    d.texto(192, y + 75, "los datos", 12, "middle")
    bloque(516, y + 6, "Respuesta", [])
    d.texto(516, y + 60, "Detecta y deja", 12, "middle")
    d.texto(516, y + 75, "registro", 12, "middle")
    d.guardar(SAL / "seguridad-escenario.svg")


if __name__ == "__main__":
    tacticas()
    escenario()
