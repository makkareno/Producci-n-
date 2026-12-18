# Ruta 4b · Cubo según la referencia de Francisco: caras blancas, letras moradas, cara lateral morada con B blanca.
# psi = giro sobre el eje vertical (45 = isométrico; menos = cara morada más angosta). e = elevación de la cámara.
import math, glyphs as G
AC = "archivo62-800.ttf"; S = 300
PUR, WHITE = "#6B3FD6", "#FFFFFF"

def fit(word, w, h, pad=0.12, cap_max=None):
    d, _ = G.text_path(AC, word)
    l, r = G.ink_bounds(AC, word)
    tw, th = r - l, 120.0
    k = min(w * (1 - 2 * pad) / tw, h * (1 - 2 * pad) / th, (cap_max or 1e9) / th)
    tx = (w - tw * k) / 2 - l * k; ty = (h - th * k) / 2
    return f'<path d="{d}" transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})"></path>'

def cube(psi=45, e=35.26, outline=0, h=None, uid="c"):
    p, el = math.radians(psi), math.radians(e)
    u = (math.cos(p) * S, math.sin(p) * math.sin(el) * S)      # frente, hacia la derecha
    w = (math.sin(p) * S, -math.cos(p) * math.sin(el) * S)     # lateral, hacia atrás
    dn = math.cos(el) * S                                       # arista vertical
    F = (0.0, 0.0); L = (-u[0], -u[1]); R = (w[0], w[1]); Bk = (L[0] + w[0], L[1] + w[1])
    pts = [L, F, R, Bk, (L[0], L[1] + dn), (F[0], F[1] + dn), (R[0], R[1] + dn)]
    m = lambda a, b, o: f"{a[0]:.3f},{a[1]:.3f},{b[0]:.3f},{b[1]:.3f},{o[0]:.2f},{o[1]:.2f}"
    poly = lambda *q: " ".join(f"{x:.1f},{y:.1f}" for x, y in q)
    top = poly(L, F, R, Bk); front = poly(L, F, (F[0], dn), (L[0], L[1] + dn)); side = poly(F, R, (R[0], R[1] + dn), (F[0], dn))
    body = (f'<polygon points="{top}" fill="{WHITE}"></polygon>'
            f'<polygon points="{front}" fill="{WHITE}"></polygon>'
            f'<polygon points="{side}" fill="{PUR}"></polygon>'
            # LA: lee en la dirección de la arista de enfrente (como DO), con la cabeza de las letras hacia atrás
            f'<g transform="matrix({m((u[0]/S, u[1]/S), (-w[0]/S, -w[1]/S), Bk)})" fill="{PUR}">{fit("LA", S, S, 0.1, 0.55*S)}</g>'
            f'<g transform="matrix({m((u[0]/S, u[1]/S), (0, dn/S), L)})" fill="{PUR}">{fit("DO", S, S, 0.1)}</g>'
            f'<g transform="matrix({m((w[0]/S, w[1]/S), (0, dn/S), F)})" fill="{WHITE}">{fit("B", S, S, 0.16)}</g>')
    if outline:
        sil = poly(L, Bk, R, (R[0], R[1] + dn), (F[0], dn), (L[0], L[1] + dn))
        body += (f'<polygon points="{sil}" fill="none" stroke="{PUR}" stroke-width="{outline}" stroke-linejoin="round"></polygon>'
                 f'<path d="M{L[0]:.1f},{L[1]:.1f} L0,0 L{R[0]:.1f},{R[1]:.1f} M0,0 L0,{dn:.1f}" fill="none" stroke="{PUR}" stroke-width="{outline}" stroke-linecap="round"></path>')
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; pd = 12 + outline
    vb = f"{min(xs)-pd:.1f} {min(ys)-pd:.1f} {max(xs)-min(xs)+2*pd:.1f} {max(ys)-min(ys)+2*pd:.1f}"
    size = f' height="{h}"' if h else ""
    return f'<svg viewBox="{vb}"{size} role="img" aria-label="Lado B" style="display: block">{body}</svg>'

def purple_share(psi=45, e=35.26):
    p, el = math.radians(psi), math.radians(e)
    ux, uy = math.cos(p), math.sin(p) * math.sin(el)
    wx, wy = math.sin(p), -math.cos(p) * math.sin(el)
    dn = math.cos(el)
    top = abs(ux * wy - uy * wx); front = ux * dn; side = wx * dn
    return side / (top + front + side)
