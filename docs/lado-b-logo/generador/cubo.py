# Ruta 4 · Cubo: reusa los trazos de Archivo Black y los inclina en isométrico
import glyphs as G
AB = "archivoblack.ttf"; S = 320; c, s = 0.866, 0.5
PUR, PUR_D = "#6B3FD6", "#A98BFF"

def face(word, scale, mat):
    d, _ = G.text_path(AB, word)
    l, r = G.ink_bounds(AB, word)
    w, h = (r - l) * scale, 120 * scale
    tx, ty = (S - w) / 2 - l * scale, (S - h) / 2
    return f'<g transform="matrix({mat})"><path d="{d}" transform="translate({tx:.1f} {ty:.1f}) scale({scale})"></path></g>'

def cube(fg, b, h=None, edge=5):
    top = f"{c},{-s},{c},{s},{-c*S:.1f},{s*S:.1f}"
    left = f"{c},{s},0,1,{-c*S:.1f},{s*S:.1f}"
    right = f"{c},{-s},0,1,0,{S}"
    lines = (f"M0,0 L{c*S:.1f},{s*S:.1f} L{c*S:.1f},{1.5*S:.1f} L0,{2*S} L{-c*S:.1f},{1.5*S:.1f} L{-c*S:.1f},{s*S:.1f} Z "
             f"M{-c*S:.1f},{s*S:.1f} L0,{S} L{c*S:.1f},{s*S:.1f} M0,{S} L0,{2*S}")
    p = 24
    vb = f"{-c*S-p:.1f} {-p} {2*c*S+2*p:.1f} {2*S+2*p}"
    size = f' height="{h}"' if h else ""
    return (f'<svg viewBox="{vb}"{size} role="img" aria-label="Lado B" style="display: block">'
            f'<path d="{lines}" fill="none" stroke="{fg}" stroke-width="{edge}" stroke-linejoin="round"></path>'
            f'<g fill="{fg}">{face("LA", 0.95, top)}{face("DO", 0.92, left)}</g>'
            f'<g fill="{b}">{face("B", 1.9, right)}</g></svg>')
