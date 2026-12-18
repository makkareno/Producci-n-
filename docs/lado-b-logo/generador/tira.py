# Ruta 4 · versión horizontal secundaria: LADO en letra sola y la B en su recuadro morado.
# Sin contorno ni divisiones. Nunca convive con el cubo.
import glyphs as G, cubo2 as C
AC = C.AC; S = 300; CAP = 0.56 * S; GAP = 0.13 * S
PUR_D = "#A98BFF"   # LADO sobre fondo oscuro

def tira(h=None, dark=False, **_):
    k = CAP / 120
    d, _w = G.text_path(AC, "LADO")
    l, r = G.ink_bounds(AC, "LADO")
    ty = (S - CAP) / 2
    word = f'<path d="{d}" transform="translate({-l*k:.1f} {ty:.1f}) scale({k:.3f})" fill="{PUR_D if dark else C.PUR}"></path>'
    bx = (r - l) * k + GAP
    box = (f'<rect x="{bx:.1f}" y="0" width="{S}" height="{S}" fill="{C.PUR}"></rect>'
           f'<g transform="translate({bx:.1f} 0)" fill="{C.WHITE}">{C.fit("B", S, S, 0.1, CAP)}</g>')
    size = f' height="{h}"' if h else ""
    return (f'<svg viewBox="0 0 {bx + S:.1f} {S}"{size} role="img" aria-label="Lado B" style="display: block">{word}{box}</svg>')
