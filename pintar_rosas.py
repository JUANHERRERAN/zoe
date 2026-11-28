"""Pinta ramos de rosas en SVG con aspecto de acuarela; luego se rasterizan a PNG transparente."""
import math
import random

random.seed(6)

ROJA = ("#1c0002", "#4a0208", "#7c0a12", "#b52a36")
ROSADA = ("#a83a63", "#e27a9c", "#f7b3c8", "#ffe3ec")


def petalo(angulo, dist, ancho, largo, grad, sombra=True):
    """Petalo ondulado orientado hacia fuera desde el centro de la rosa."""
    p = []
    n = 14
    for i in range(n + 1):
        t = i / n
        a = math.pi * t
        ruido = 1 + random.uniform(-0.05, 0.05)
        x = math.cos(a) * ancho * ruido
        y = -math.sin(a) ** 0.72 * largo * ruido
        p.append((x, y))
    d = f"M{-ancho:.1f} 0" + "".join(f"L{x:.1f} {y:.1f}" for x, y in p) + f"Q0 {largo * 0.28:.1f} {-ancho:.1f} 0Z"
    borde = f"M{p[1][0]:.1f} {p[1][1]:.1f}" + "".join(f"L{x:.1f} {y:.1f}" for x, y in p[2:-1])
    return (
        f'<g transform="rotate({angulo:.1f}) translate(0 {-dist:.1f})">'
        + (f'<path d="{d}" fill="#1a0002" opacity=".42" filter="url(#sombra)" transform="translate(0 5)"/>' if sombra else "")
        + f'<path d="{d}" fill="url(#{grad})"/>'
        + f'<path d="{borde}" fill="none" stroke="url(#{grad}B)" stroke-width="{max(1.2, ancho * 0.05):.1f}" stroke-linecap="round" opacity=".85"/>'
        + "</g>"
    )


def rosa(cx, cy, r, giro, g):
    capas = [
        (6, 0.34, 0.60, 0.76, 0),
        (6, 0.27, 0.53, 0.68, 28),
        (5, 0.20, 0.45, 0.58, 12),
        (5, 0.13, 0.36, 0.47, 44),
        (4, 0.08, 0.28, 0.36, 18),
        (4, 0.04, 0.20, 0.26, 52),
    ]
    s = [f'<g transform="translate({cx} {cy}) rotate({giro})" filter="url(#acuarela)">']
    s.append(f'<circle r="{r * 0.62:.1f}" fill="url(#{g}Fondo)"/>')
    for n, dist, ancho, largo, base in capas:
        for i in range(n):
            a = base + i * 360 / n + random.uniform(-6, 6)
            s.append(petalo(a, r * dist, r * ancho * random.uniform(.94, 1.06), r * largo * random.uniform(.94, 1.06), g))
    # Corazon en espiral
    s.append(f'<circle r="{r * 0.17:.1f}" fill="url(#{g}Corazon)"/>')
    for i in range(7):
        rr = r * (0.03 + i * 0.022)
        a0 = i * 118
        s.append(
            f'<path transform="rotate({a0})" d="M{-rr:.1f} 0A{rr:.1f} {rr:.1f} 0 0 1 {rr:.1f} {-rr * 0.2:.1f}" fill="none" '
            f'stroke="url(#{g}B)" stroke-width="{max(1.1, r * 0.018):.1f}" stroke-linecap="round" opacity=".8"/>'
        )
    s.append("</g>")
    return "".join(s)


def hoja(x, y, largo, giro):
    a = largo * 0.42
    d = f"M0 0C{largo*.2:.0f} {-a:.0f} {largo*.7:.0f} {-a:.0f} {largo} 0C{largo*.7:.0f} {a*.86:.0f} {largo*.2:.0f} {a*.86:.0f} 0 0Z"
    nervios = "".join(
        f"M{largo*t:.1f} 0L{largo*(t+.14):.1f} {-a*.62*(1-t):.1f}M{largo*t:.1f} 0L{largo*(t+.14):.1f} {a*.56*(1-t):.1f}"
        for t in (.16, .32, .48, .64)
    )
    return (
        f'<g transform="translate({x} {y}) rotate({giro})">'
        f'<path d="{d}" fill="url(#gHoja)" stroke="#3e6650" stroke-width="1.4"/>'
        f'<path d="M0 0L{largo*.95:.1f} 0{nervios}" fill="none" stroke="#2e5240" stroke-width="1" opacity=".75"/></g>'
    )


def ramita(x, y, largo, giro, color):
    s = [f'<g transform="translate({x} {y}) rotate({giro})"><path d="M0 0Q{largo*.5:.0f} {-largo*.12:.0f} {largo} 0" fill="none" stroke="#6b8a78" stroke-width="1.5"/>']
    for i in range(9):
        t = 0.24 + i * 0.09
        ly = random.uniform(-.2, .2) * largo
        bx, by = largo * t, -largo * .08
        s.append(f'<path d="M{bx:.1f} {by:.1f}L{bx + 10:.1f} {by + ly:.1f}" stroke="#7d9a88" stroke-width="1" fill="none"/>')
        s.append(f'<circle cx="{bx + 10:.1f}" cy="{by + ly:.1f}" r="{random.uniform(2.6, 4.6):.1f}" fill="{color}" stroke="#fff" stroke-width=".6"/>')
    s.append("</g>")
    return "".join(s)


def degradado(pre, c):
    return (
        f'<radialGradient id="{pre}" gradientUnits="objectBoundingBox" cx=".5" cy="1" r="1.05"><stop offset="0" stop-color="{c[0]}"/><stop offset=".5" stop-color="{c[1]}"/><stop offset=".86" stop-color="{c[2]}"/><stop offset="1" stop-color="{c[3]}"/></radialGradient>'
        f'<linearGradient id="{pre}B" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c[1]}"/><stop offset=".5" stop-color="{c[3]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient>'
        f'<radialGradient id="{pre}Fondo"><stop offset="0" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></radialGradient>'
        f'<radialGradient id="{pre}Corazon"><stop offset="0" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></radialGradient>'
    )


DEFS = (
    "<defs>" + degradado("r", ROJA) + degradado("p", ROSADA) +
    '<linearGradient id="gHoja" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5f8a6e"/><stop offset="1" stop-color="#b7d2b8"/></linearGradient>'
    '<filter id="sombra" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>'
    '<filter id="acuarela" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>'
    "</defs>"
)


def lienzo(ancho, alto, cuerpo):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}">{DEFS}{cuerpo}</svg>'


# Ramo de esquina
ramo = "".join([
    ramita(330, 170, 300, 12, "#ffffff"),
    ramita(200, 330, 280, 72, "#ffffff"),
    ramita(370, 80, 260, -8, "#ffffff"),
    hoja(330, 120, 170, 2),
    hoja(350, 220, 150, 34),
    hoja(240, 330, 170, 62),
    hoja(120, 360, 160, 94),
    hoja(400, 60, 130, -16),
    rosa(95, 300, 88, 40, "r"),
    rosa(310, 95, 92, 110, "r"),
    rosa(275, 265, 104, 200, "r"),
    rosa(115, 110, 150, 10, "r"),
])
open("rosas_ramo.svg", "w", encoding="utf8").write(lienzo(720, 640, ramo))

# Base del espejo
base = "".join([
    ramita(330, 130, 240, 8, "#ffffff"),
    ramita(230, 130, 240, 172, "#ffffff"),
    hoja(330, 100, 150, -12),
    hoja(350, 150, 130, 18),
    hoja(230, 100, 150, 192),
    hoja(210, 150, 130, 162),
    rosa(190, 120, 70, 30, "r"),
    rosa(370, 120, 70, 140, "r"),
    rosa(280, 115, 98, 80, "r"),
])
open("rosas_base.svg", "w", encoding="utf8").write(lienzo(560, 240, base))
print("listo")
