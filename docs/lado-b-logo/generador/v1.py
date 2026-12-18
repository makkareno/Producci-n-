# Lado B · logo v1. Geometría final en coordenadas absolutas (sin fuentes, sin transformaciones).
# Principal: cubo. Secundaria: horizontal (LADO + B en recuadro), solo en espacios muy alargados. Monograma: la cara de la B.
import math, os, re
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
import glyphs as G

AC = "archivo62-800.ttf"; OUTFIT = "Outfit-Medium.ttf"
PUR, PUR_CLARO, BLANCO, NEGRO, PAPEL = "#6B3FD6", "#A98BFF", "#FFFFFF", "#141414", "#F3EFE8"
S = 300.0; LINEA = 14.0           # arista del cubo / grosor del contorno
CAP_TIRA = 0.56 * S; GAP_TIRA = 0.13 * S

def mul(A, B):
    a, b, c, d, e, f = A; g, h, i, j, k, l = B
    return (a*g + c*h, b*g + d*h, a*i + c*j, b*i + d*j, a*k + c*l + e, b*k + d*l + f)

def text_d(fname, s, M, track=0):
    t, gs, cmap, caph = G.font(fname)
    if fname not in G._kc: G._kc[fname] = G.kern_pairs(t)
    kp = G._kc[fname]; sc = 120 / caph
    pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    x = 0; prev = None
    for ch in s:
        g = cmap[ord(ch)]
        if prev: x += kp.get((prev, g), 0)
        rec = DecomposingRecordingPen(gs); gs[g].draw(rec)   # acentos: componentes desarmados
        rec.replay(TransformPen(pen, mul(M, (sc, 0, 0, -sc, x * sc, 120))))
        x += gs[g].width + track; prev = g
    return pen.getCommands()

def fit(word, w, h, pad, cap_max=1e9, font=AC):
    l, r = G.ink_bounds(font, word)
    k = min(w * (1 - 2 * pad) / (r - l), h * (1 - 2 * pad) / 120, cap_max / 120)
    return (k, 0, 0, k, (w - (r - l) * k) / 2 - l * k, (h - 120 * k) / 2)

pts = lambda *q: " ".join(f"{x:.2f},{y:.2f}" for x, y in q)
poly_d = lambda *q: "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in q) + " Z"

# ---------- cubo ----------
e = math.radians(35.26); p = math.radians(45)
u = (math.cos(p) * S, math.sin(p) * math.sin(e) * S); w = (math.sin(p) * S, -math.cos(p) * math.sin(e) * S); dn = math.cos(e) * S
F = (0.0, 0.0); L = (-u[0], -u[1]); R = (w[0], w[1]); Bk = (L[0] + w[0], L[1] + w[1])
Lb, Fb, Rb = (L[0], L[1] + dn), (0.0, dn), (R[0], R[1] + dn)
TOP, FRONT, SIDE = (u[0]/S, u[1]/S, -w[0]/S, -w[1]/S) + Bk, (u[0]/S, u[1]/S, 0, dn/S) + L, (w[0]/S, w[1]/S, 0, dn/S) + F
d_LA = text_d(AC, "LA", mul(TOP, fit("LA", S, S, 0.1, 0.55 * S)))
d_DO = text_d(AC, "DO", mul(FRONT, fit("DO", S, S, 0.1)))
d_Bc = text_d(AC, "B", mul(SIDE, fit("B", S, S, 0.16)))
h2 = LINEA / 2
CUBO_VB = (L[0] - h2, Bk[1] - h2, R[0] - L[0] + LINEA, Fb[1] - Bk[1] + LINEA)
def _lineas(c):
    return (f'<path d="M{L[0]:.2f},{L[1]:.2f} L{Bk[0]:.2f},{Bk[1]:.2f} L{R[0]:.2f},{R[1]:.2f} L{Rb[0]:.2f},{Rb[1]:.2f} L{Fb[0]:.2f},{Fb[1]:.2f} L{Lb[0]:.2f},{Lb[1]:.2f} Z '
            f'M{L[0]:.2f},{L[1]:.2f} L0,0 L{R[0]:.2f},{R[1]:.2f} M0,0 L0,{dn:.2f}" fill="none" stroke="{c}" stroke-width="{LINEA}" stroke-linejoin="round" stroke-linecap="round"></path>')
def cubo(tono="color"):
    if tono == "color":
        return (f'<polygon points="{pts(L, F, R, Bk)}" fill="{BLANCO}"></polygon><polygon points="{pts(L, F, Fb, Lb)}" fill="{BLANCO}"></polygon>'
                f'<polygon points="{pts(F, R, Rb, Fb)}" fill="{PUR}"></polygon>'
                f'<path d="{d_LA} {d_DO}" fill="{PUR}"></path><path d="{d_Bc}" fill="{BLANCO}"></path>' + _lineas(PUR))
    c = {"blanco": BLANCO, "negro": NEGRO, "morado": PUR}[tono]
    return (f'<path d="{d_LA} {d_DO}" fill="{c}"></path>'
            f'<path d="{poly_d(F, R, Rb, Fb)} {d_Bc}" fill="{c}" fill-rule="evenodd"></path>' + _lineas(c))

# ---------- horizontal ----------
_k = CAP_TIRA / 120; _l, _r = G.ink_bounds(AC, "LADO")
d_LADO = text_d(AC, "LADO", (_k, 0, 0, _k, -_l * _k, (S - CAP_TIRA) / 2))
_bx = (_r - _l) * _k + GAP_TIRA
d_Bh = text_d(AC, "B", mul((1, 0, 0, 1, _bx, 0), fit("B", S, S, 0.1, CAP_TIRA)))
HOR_VB = (0, 0, _bx + S, S)
def horizontal(tono="color"):
    if tono in ("color", "color-oscuro"):
        lc = PUR if tono == "color" else PUR_CLARO
        return (f'<path d="{d_LADO}" fill="{lc}"></path><rect x="{_bx:.2f}" y="0" width="{S}" height="{S}" fill="{PUR}"></rect>'
                f'<path d="{d_Bh}" fill="{BLANCO}"></path>')
    c = {"blanco": BLANCO, "negro": NEGRO}[tono]
    return f'<path d="{d_LADO}" fill="{c}"></path><path d="{poly_d((_bx, 0), (_bx + S, 0), (_bx + S, S), (_bx, S))} {d_Bh}" fill="{c}" fill-rule="evenodd"></path>'

# ---------- monograma ----------
d_Bm = text_d(AC, "B", fit("B", S, S, 0.1, CAP_TIRA))
MONO_VB = (0, 0, S, S)
def monograma(tono="color"):
    if tono == "color":
        return f'<rect x="0" y="0" width="{S}" height="{S}" fill="{PUR}"></rect><path d="{d_Bm}" fill="{BLANCO}"></path>'
    c = {"blanco": BLANCO, "negro": NEGRO}[tono]
    return f'<path d="{poly_d((0, 0), (S, 0), (S, S), (0, S))} {d_Bm}" fill="{c}" fill-rule="evenodd"></path>'

# ---------- firma con QUERVO Studios ----------
_Q = os.path.join(os.path.dirname(__file__), "..", "..", "..", "sistema", "public", "marca", "quervo-studios_horizontal_positivo_chica.svg")
_q_inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", open(_Q).read(), flags=re.S)
Q_W, Q_H = 255.65, 28.93
_lab_cap = 9.5; _lab_track = 160
_lab_l, _lab_r = G.ink_bounds(OUTFIT, "UNA PRODUCCIÓN DE", 120, _lab_track)
LAB_W = (_lab_r - _lab_l) * _lab_cap / 120
_ACC = 2.6   # aire para el acento de la Ó
FIRMA_W, FIRMA_H = max(Q_W, LAB_W), _ACC + _lab_cap + 9 + Q_H
def firma(c=NEGRO):
    k = _lab_cap / 120
    lab = text_d(OUTFIT, "UNA PRODUCCIÓN DE", (k, 0, 0, k, (FIRMA_W - LAB_W) / 2 - _lab_l * k, _ACC), _lab_track)
    q = _q_inner.replace("#000000", c)
    return (f'<path d="{lab}" fill="{c}"></path>'
            f'<g transform="translate({(FIRMA_W - Q_W) / 2:.2f} {_ACC + _lab_cap + 9:.2f}) translate(-127.11 480.72)">{q}</g>')
FIRMA_VB = (0, 0, FIRMA_W, FIRMA_H)

def svg(vb, body, h=None, w=None, label="Lado B", file=False):
    x, y, W, H = vb
    if file:
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}" width="{W:.0f}" height="{H:.0f}">'
                f'<title>{label}</title>{body}</svg>\n')
    size = f' height="{h}"' if h else (f' width="{w}"' if w else "")
    return f'<svg viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}"{size} role="img" aria-label="{label}" style="display: block">{body}</svg>'
