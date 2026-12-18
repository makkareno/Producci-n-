# Ruta 4 · versión horizontal: el cubo desdoblado en una tira LA / DO / B. Nunca convive con el cubo.
import cubo2 as C
S = 300
def tira(h=None, outline=12, dashed=False, cap=0.56):
    W = 3 * S
    k = cap * S
    faces = ""
    for i, (word, bg, fg) in enumerate([("LA", C.WHITE, C.PUR), ("DO", C.WHITE, C.PUR), ("B", C.PUR, C.WHITE)]):
        faces += (f'<rect x="{i*S}" y="0" width="{S}" height="{S}" fill="{bg}"></rect>'
                  f'<g transform="translate({i*S} 0)" fill="{fg}">{C.fit(word, S, S, 0.1, k)}</g>')
    dash = f' stroke-dasharray="{outline*1.6:.0f} {outline*1.4:.0f}"' if dashed else ""
    folds = f'<path d="M{S},0 V{S} M{2*S},0 V{S}" stroke="{C.PUR}" stroke-width="{outline}"{dash}></path>'
    frame = f'<rect x="0" y="0" width="{W}" height="{S}" fill="none" stroke="{C.PUR}" stroke-width="{outline}" stroke-linejoin="round"></rect>'
    p = outline
    size = f' height="{h}"' if h else ""
    return (f'<svg viewBox="{-p} {-p} {W+2*p} {S+2*p}"{size} role="img" aria-label="Lado B" style="display: block">'
            f'{faces}{folds}{frame}</svg>')
