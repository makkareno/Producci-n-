# Lado B · logo v1. Geometría final en coordenadas absolutas (sin fuentes, sin transformaciones).
# Principal: cubo. Secundaria: horizontal (LADO + la B en su cara girada), solo en espacios muy alargados. Monograma: la cara de la B sola.
import math
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
import glyphs as G

AC = "archivo62-800.ttf"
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

# ---------- la cara de la B (girada como en el cubo) ----------
# La B nunca va de frente: siempre en su cara lateral / misma inclinación que en el cubo.
E = S                                   # arista vertical de la cara
_kf = E / dn; FW, FH = w[0] * _kf, -w[1] * _kf   # ancho de la cara / cuánto sube de izquierda a derecha
def cara(ox, oy):
    """Cara con su esquina superior izquierda en (ox, oy). Devuelve (polígono, trazo de la B)."""
    q = ((ox, oy), (ox + FW, oy - FH), (ox + FW, oy - FH + E), (ox, oy + E))
    M = (FW / S, -FH / S, 0, E / S, ox, oy)
    return q, text_d(AC, "B", mul(M, fit("B", S, S, 0.16)))
def _cara_svg(q, dB, tono):
    if tono == "color":
        return f'<polygon points="{pts(*q)}" fill="{PUR}"></polygon><path d="{dB}" fill="{BLANCO}"></path>'
    c = {"blanco": BLANCO, "negro": NEGRO}[tono]
    return f'<path d="{poly_d(*q)} {dB}" fill="{c}" fill-rule="evenodd"></path>'

# ---------- horizontal ----------
# LADO plano / la B en su cara girada, al 82 % de la arista y casi centrada con LADO (prueba B).
HOR_ESC, HOR_T = 0.82, 0.35      # tamaño de la cara / 1 = LADO en la orilla izquierda, 0 = cara centrada con LADO
_k = CAP_TIRA / 120; _l, _r = G.ink_bounds(AC, "LADO")
_bx = (_r - _l) * _k + GAP_TIRA
HOR_E, _fw, _fh = E * HOR_ESC, FW * HOR_ESC, FH * HOR_ESC
_fc = CAP_TIRA / 2 - HOR_T * _fh / 2            # centro de la cara
_oy = _fc - (HOR_E - _fh) / 2                   # esquina superior izquierda
_qh = ((_bx, _oy), (_bx + _fw, _oy - _fh), (_bx + _fw, _oy - _fh + HOR_E), (_bx, _oy + HOR_E))
d_Bh = text_d(AC, "B", mul((_fw / S, -_fh / S, 0, HOR_E / S, _bx, _oy), fit("B", S, S, 0.16)))
d_LADO = text_d(AC, "LADO", (_k, 0, 0, _k, -_l * _k, 0))
_y0, _y1 = min(0, _oy - _fh), max(CAP_TIRA, _oy + HOR_E)
HOR_VB = (0, _y0, _bx + _fw, _y1 - _y0)
def horizontal(tono="color"):
    lc = {"color": PUR, "color-oscuro": PUR_CLARO, "blanco": BLANCO, "negro": NEGRO}[tono]
    return f'<path d="{d_LADO}" fill="{lc}"></path>' + _cara_svg(_qh, d_Bh, "color" if tono.startswith("color") else tono)

# ---------- monograma: la cara sola ----------
_qm, d_Bm = cara(0, FH)
MONO_VB = (0, 0, FW, FH + E)
def monograma(tono="color"):
    return _cara_svg(_qm, d_Bm, tono)

def svg(vb, body, h=None, w=None, label="Lado B", file=False):
    x, y, W, H = vb
    if file:
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}" width="{W:.0f}" height="{H:.0f}">'
                f'<title>{label}</title>{body}</svg>\n')
    size = f' height="{h}"' if h else (f' width="{w}"' if w else "")
    return f'<svg viewBox="{x:.2f} {y:.2f} {W:.2f} {H:.2f}"{size} role="img" aria-label="{label}" style="display: block">{body}</svg>'
