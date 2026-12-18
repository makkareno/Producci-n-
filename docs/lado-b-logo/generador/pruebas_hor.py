# Pruebas de equilibrio de la horizontal: tamaño de la cara de la B y su altura respecto a LADO.
import os, v1 as V, build_v1 as B
OUTC = B.OUTC

def hor(esc, t, tono="color"):
    """esc: arista de la cara / arista actual. t: 1 = LADO centrado en la orilla izquierda (actual) / 0 = cara centrada con LADO."""
    Ef = V.E * esc; FWf, FHf = V.FW * esc, V.FH * esc
    cap = V.CAP_TIRA; _l, _r = V.G.ink_bounds(V.AC, "LADO"); k = cap / 120
    ly = 0.0; lc_y = ly + cap / 2
    fc = lc_y - t * FHf / 2                 # centro de la cara
    oy = fc - (Ef - FHf) / 2                # esquina sup. izq. de la cara
    bx = (_r - _l) * k + V.GAP_TIRA
    dL = V.text_d(V.AC, "LADO", (k, 0, 0, k, -_l * k, ly))
    q = ((bx, oy), (bx + FWf, oy - FHf), (bx + FWf, oy - FHf + Ef), (bx, oy + Ef))
    dB = V.text_d(V.AC, "B", V.mul((FWf / V.S, -FHf / V.S, 0, Ef / V.S, bx, oy), V.fit("B", V.S, V.S, 0.16)))
    lc = {"color": V.PUR, "color-oscuro": V.PUR_CLARO, "negro": V.NEGRO}[tono]
    body = f'<path d="{dL}" fill="{lc}"></path>' + V._cara_svg(q, dB, "color" if tono.startswith("color") else tono)
    y0 = min(ly, oy - FHf); y1 = max(ly + cap, oy + Ef)
    return (0, y0, bx + FWf, y1 - y0), body

VARS = [("Actual", 1.00, 1.0, "cara del alto de la arista / LADO en la orilla izquierda"),
        ("A", 0.88, 0.5, "cara 88 % / a medio camino"),
        ("B", 0.82, 0.35, "cara 82 % / casi centrada"),
        ("C", 0.76, 0.25, "cara 76 % / casi centrada"),
        ("D", 0.82, 0.0, "cara 82 % / centrada con LADO"),
        ("E", 0.72, 0.0, "cara 72 % / centrada con LADO")]

def board():
    LBL, MUTED, PAPER, INK = B.LBL, B.MUTED, V.PAPEL, V.NEGRO
    cards = ""
    for name, esc, t, note in VARS:
        vb, body = hor(esc, t); vbo, bodyo = hor(esc, t, "color-oscuro")
        big = V.svg(vb, body, w=round(vb[2] * 0.34))      # misma escala en todas: LADO mide igual
        dark = V.svg(vbo, bodyo, w=round(vbo[2] * 0.2)); real = V.svg(vb, body, w=round(vb[2] * 24 / 450))
        cur = name == "Actual"
        cards += (f'<div style="background: {PAPER}; border-radius: 6px; padding: 22px 24px; display: flex; flex-direction: column; gap: 16px{"; outline: 2px dashed #A9A49B" if cur else ""}">'
                  f'<div style="display: flex; gap: 12px; align-items: baseline"><p style="margin: 0; {LBL}; color: #5A32C0">{name}</p>'
                  f'<p style="margin: 0; font-size: 14px; color: {MUTED}">{note}</p></div>'
                  f'<div style="height: 170px; display: flex; align-items: center; justify-content: center">{big}</div>'
                  f'<div style="display: flex; gap: 14px; align-items: center">'
                  f'<div style="background: {INK}; border-radius: 4px; height: 92px; flex: 1; display: flex; align-items: center; justify-content: center">{dark}</div>'
                  f'<div style="width: 110px; height: 92px; border: 1px solid #D8D2C7; border-radius: 4px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">{real}'
                  f'<span style="font-size: 12px; color: {MUTED}">24 px</span></div></div></div>')
    inner = (f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px">{cards}</div>'
             f'<p style="margin: 0; font-size: 16px; color: #2E2C29">Misma LADO en todas / solo cambia la cara de la B: su tamaño y qué tan centrada queda con las letras.</p>')
    return (B.head("Logo v1 · Pruebas horizontal") + B.root(1440, 1020, "Lado B · logo v1 · pruebas", "Horizontal: equilibrio de la B",
            "Cara más chica / más centrada con LADO / para que la B no pese más que la palabra.", inner) + B.foot(1440, 1020))

if __name__ == "__main__":
    open(os.path.join(OUTC, "v1-Horizontal-pruebas.dc.html"), "w").write(board())
