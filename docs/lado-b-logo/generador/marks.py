import glyphs as G
INK="#141414"; PAPER="#F3EFE8"; RED="#D1222B"; RED_D="#FF5C5C"
AB="archivoblack.ttf"; AC="archivo62-800.ttf"; BR="bricolage800.ttf"

def circ(cx, cy, r, cw=True):
    s = 1 if cw else 0
    return f"M{cx-r},{cy} A{r},{r} 0 1 {s} {cx+r},{cy} A{r},{r} 0 1 {s} {cx-r},{cy} Z"

# ---------- Ruta 1: casete ----------
def b_cassette(x=0, hubs=True):
    # outer (clockwise), counters (ccw), hubs (cw). nonzero fill.
    X = lambda v: round(v + x, 2)
    d = (f"M{X(0)},0 H{X(76)} A30,30 0 0 1 {X(76)},60 H{X(0)} Z "
         f"M{X(0)},52 H{X(76)} A34,34 0 0 1 {X(76)},120 H{X(0)} Z ")
    d += circ(X(60), 31, 16.5, cw=False) + " " + circ(X(62), 87, 18.5, cw=False)
    if hubs:
        d += " " + hub(X(60), 31, 9.2) + " " + hub(X(62), 87, 10)
    return d

import math
def hub(cx, cy, r):
    # cassette reel hub: ring with six teeth pointing inward
    ri = r * 0.6
    d = circ(cx, cy, r) + " " + circ(cx, cy, ri, cw=False)
    for k in range(6):
        a = math.radians(k * 60 + 90)
        ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
        w = r * 0.12; r0 = ri * 0.62; r1 = ri + 0.8
        pts = [(cx + ux*r0 + px*w, cy + uy*r0 + py*w), (cx + ux*r1 + px*w, cy + uy*r1 + py*w),
               (cx + ux*r1 - px*w, cy + uy*r1 - py*w), (cx + ux*r0 - px*w, cy + uy*r0 - py*w)]
        # clockwise so it fills inside the hole
        if (pts[1][0]-pts[0][0])*(pts[2][1]-pts[0][1]) - (pts[1][1]-pts[0][1])*(pts[2][0]-pts[0][0]) < 0: pts.reverse()
        d += " M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"
    return d
B1_W = 110

def lockup1(word="LADO", gap=46):
    d, w = G.text_path(AB, word)
    lsb, right = G.ink_bounds(AB, word)
    bx = right + gap
    return dict(word=d, b=b_cassette(bx), vb=(lsb, 0, bx + B1_W - lsb, 120))

# ---------- Ruta 2: fuera de cuadro ----------
def lockup2(word="LADO", gap=34, cut=0.7, pad=26, arm=24, th=6):
    d, w = G.text_path(AC, word)
    lsb, right = G.ink_bounds(AC, word)
    bl, bt, br, bb = G.glyph_bounds(AC, "B")
    bx = right + gap - bl
    bd, _ = G.text_path(AC, "B", x0=bx)
    cutx = bx + bl + (br - bl) * cut
    L, T, R, Bt = lsb - pad, -pad, cutx, 120 + pad
    return dict(word=d, b=bd, cutx=cutx, frame=frame(L, T, R, Bt, arm, th),
                vb=(L, T, (bx + br + 4) - L, Bt - T), box=(L, T, R, Bt))

def frame(L, T, R, B, arm, th):
    # four L-shaped corner marks, centered on the frame line
    h = th / 2
    def corner(x, y, sx, sy):
        x0, y0 = x - sx * h, y - sy * h
        return (f"M{x0:.2f},{y0:.2f} h{sx*arm:.2f} v{sy*th:.2f} h{-sx*(arm-th):.2f} "
                f"v{sy*(arm-th):.2f} h{-sx*th:.2f} Z")
    return " ".join([corner(L, T, 1, 1), corner(R, T, -1, 1), corner(L, B, 1, -1), corner(R, B, -1, -1)])

def mono2(cut=0.7, pad=22, arm=22, th=6):
    bl, bt, br, bb = G.glyph_bounds(AC, "B")
    bd, _ = G.text_path(AC, "B", x0=-bl)
    w = br - bl
    cutx = w * cut
    L, T, R, Bt = -pad, -pad, cutx, 120 + pad
    return dict(b=bd, cutx=cutx, frame=frame(L, T, R, Bt, arm, th), vb=(L, T, w + 4 - L, Bt - T), box=(L, T, R, Bt))

# ---------- Ruta 3: claqueta / pantalla dividida ----------
SPLIT = 58; GAP = 7; ANG = -13
def lockup3(word="LADO", gap=44):
    d, w = G.text_path(BR, word)
    lsb, right = G.ink_bounds(BR, word)
    bl, bt, br, bb = G.glyph_bounds(BR, "B")
    bx = right + gap - bl
    bd, _ = G.text_path(BR, "B", x0=bx)
    return dict(word=d, b=bd, bx=bx + bl, vb=(lsb, -34, bx + br + 6 - lsb, 154))

def mono3():
    bl, bt, br, bb = G.glyph_bounds(BR, "B")
    bd, _ = G.text_path(BR, "B", x0=-bl)
    return dict(b=bd, bx=0, w=br - bl, vb=(-4, -34, br - bl + 12, 158))
