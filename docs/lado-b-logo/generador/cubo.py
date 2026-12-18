# Ruta 4 · Cubo: reusa los trazos de Archivo Black y los inclina en isométrico.
# Sin contorno de cubo: una franja que dobla sobre la arista de arriba y la vertical de enfrente.
import glyphs as G
AB = "archivoblack.ttf"; S = 320; H = 210; c, s = 0.866, 0.5
PUR, PUR_D = "#6B3FD6", "#A98BFF"
INK, PAPER = "#141414", "#F3EFE8"
# franja por fondo: (arriba, frente, lateral, letras, B)
ON_PAPER = ("#4A4744", "#141414", "#2C2A28", PAPER, PUR_D)
ON_INK = ("#F3EFE8", "#D6CFC2", "#B9B1A3", INK, PUR)

# caras: x local 0..S, y local 0..S
TOP = f"{c},{s},{-c},{s},0,0"            # x: atrás→derecha / y: atrás→izquierda (LA lee de izquierda a derecha, como DO)
FRONT = f"{c},{s},0,1,{-c*S:.1f},{s*S:.1f}"
SIDE = f"{c},{-s},0,1,0,{S}"

def text(word, cap, y0, y1, dx=0):
    d, _ = G.text_path(AB, word)
    l, r = G.ink_bounds(AB, word)
    k = cap / 120
    tx = (S - (r - l) * k) / 2 - l * k + dx
    ty = (y0 + y1) / 2 - 60 * k
    return f'<path d="{d}" transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})"></path>'

NOTCH = 34
def band(mat, y0, y1, fill, inner, tail=None):
    # tail: "left" o "right" = extremo libre de la franja, cortado en V como listón
    m = (y0 + y1) / 2
    if tail == "left":
        pts = f"0,{y0} {S},{y0} {S},{y1} 0,{y1} {NOTCH},{m}"
    elif tail == "right":
        pts = f"0,{y0} {S},{y0} {S-NOTCH},{m} {S},{y1} 0,{y1}"
    else:
        pts = f"0,{y0} {S},{y0} {S},{y1} 0,{y1}"
    return (f'<g transform="matrix({mat})"><polygon points="{pts}" fill="{fill}"></polygon>{inner}</g>')

def cube(colors, h=None):
    top, front, side, ink, b = colors
    body = (band(TOP, S - H, S, top, f'<g fill="{ink}">{text("LA", 104, S - H, S, 20)}</g>', "left") +
            band(FRONT, 0, H, front, f'<g fill="{ink}">{text("DO", 104, 0, H, 20)}</g>', "left") +
            band(SIDE, 0, H, side, f'<g fill="{b}">{text("B", 150, 0, H, -14)}</g>', "right"))
    # caja: de la esquina izquierda a la derecha, del borde de atrás de la franja al borde de abajo
    x0, x1 = -c * S, c * S
    y0 = s * S - (S - H) * s - 0  # punto más alto de la franja de arriba
    y0 = min(s * (S - H), s * S - s * (S - H))
    y1 = S + H
    p = 16
    vb = f"{x0-p:.1f} {y0-p:.1f} {x1-x0+2*p:.1f} {y1-y0+2*p:.1f}"
    size = f' height="{h}"' if h else ""
    return f'<svg viewBox="{vb}"{size} role="img" aria-label="Lado B" style="display: block">{body}</svg>'
