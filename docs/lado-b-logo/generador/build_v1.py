# Genera los archivos finales de v1 (SVG, PNG transparente, avatares, favicon) y las mesas del lienzo.
import os, json, subprocess, v1 as V, build as Bd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
OUTV = os.path.join(ROOT, "v1"); OUTC = os.path.join(ROOT, "salida")
LBL, MUTED, BOARD, INK, PAPER = Bd.LBL, Bd.MUTED, Bd.BOARD, V.NEGRO, V.PAPEL
FOTO, LILA = "#4A3F38", "#EDE8FB"

# ---------- archivos ----------
FILES = {}
for t in ("color", "blanco", "negro"): FILES[f"lado-b_cubo_{t}"] = (V.CUBO_VB, V.cubo(t))
for t in ("color", "color-oscuro", "blanco", "negro"): FILES[f"lado-b_horizontal_{t}"] = (V.HOR_VB, V.horizontal(t))
for t in ("color", "blanco", "negro"): FILES[f"lado-b_monograma_{t}"] = (V.MONO_VB, V.monograma(t))
FILES["lado-b_firma-quervo_negro"] = (V.FIRMA_VB, V.firma(V.NEGRO))
FILES["lado-b_firma-quervo_blanco"] = (V.FIRMA_VB, V.firma(V.BLANCO))
PNG_LONG = {"cubo": 2000, "horizontal": 3000, "monograma": 1024, "firma-quervo": 2000}

def write_files():
    for d in ("svg", "png", "redes"): os.makedirs(os.path.join(OUTV, d), exist_ok=True)
    jobs = []
    for name, (vb, body) in FILES.items():
        open(os.path.join(OUTV, "svg", name + ".svg"), "w").write(V.svg(vb, body, file=True, label="Lado B"))
        kind = name.split("_")[1]; L = PNG_LONG[kind]; W, H = vb[2], vb[3]; k = L / max(W, H)
        jobs.append(dict(html=V.svg(vb, body, w=round(W * k)), w=round(W * k), h=round(H * k), out=f"png/{name}.png", bg=None))
    def square(name, bg, size, body_vb, body, frac):
        vb = body_vb; k = size * frac / max(vb[2], vb[3])
        inner = V.svg(vb, body, w=round(vb[2] * k))
        jobs.append(dict(html=f'<div style="width:{size}px;height:{size}px;background:{bg};display:flex;align-items:center;justify-content:center">{inner}</div>',
                         w=size, h=size, out=f"redes/{name}.png", bg=bg))
    square("lado-b_avatar_tinta_1080", INK, 1080, V.CUBO_VB, V.cubo("color"), 0.66)
    square("lado-b_avatar_lila_1080", LILA, 1080, V.CUBO_VB, V.cubo("color"), 0.66)
    square("lado-b_portada-podcast_3000", PAPER, 3000, V.CUBO_VB, V.cubo("color"), 0.6)
    for s in (512, 180, 32, 16):
        jobs.append(dict(html=V.svg(V.MONO_VB, V.monograma("color"), w=s), w=s, h=s, out=f"redes/lado-b_favicon_{s}.png", bg=None))
    js = os.path.join(HERE, "_png.js"); jf = os.path.join(OUTV, "_jobs.json")
    json.dump(jobs, open(jf, "w"))
    open(js, "w").write("""const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const [,, jf, out] = process.argv; const jobs = JSON.parse(fs.readFileSync(jf)); const b = await chromium.launch();
  for (const j of jobs) { const p = await b.newPage({ viewport: { width: j.w, height: j.h } });
    await p.setContent(`<html><body style="margin:0;background:transparent">${j.html}</body></html>`);
    await p.screenshot({ path: path.join(out, j.out), omitBackground: !j.bg, clip: { x: 0, y: 0, width: j.w, height: j.h } }); await p.close(); }
  await b.close(); })();""")
    subprocess.run(["node", js, jf, OUTV], check=True); os.remove(jf); os.remove(js)

# ---------- mesas ----------
def head(title):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600&amp;family=Archivo+Black&amp;family=Newsreader:ital,opsz,wght@1,6..72,400&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
'''
def foot(w, h):
    return f'''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def root(w, h, kicker, title, sub, inner):
    return (f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 30px; font-family: Archivo, sans-serif">'
            f'<header style="display: flex; flex-direction: column; gap: 10px"><p style="margin: 0; {LBL}; color: #5A32C0">{kicker}</p>'
            f'<h1 style="margin: 0; font-family: \'Archivo Black\', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">{title}</h1>'
            f'<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">{sub}</p></header>{inner}</div>\n')
def tile(bg, label, svgm, hgt, lc=None):
    lc = lc or ("#BDB6AA" if bg in (INK, FOTO) else MUTED)
    return (f'<div style="background: {bg}; border-radius: 6px; height: {hgt}px; box-sizing: border-box; padding: 18px 20px; display: flex; flex-direction: column">'
            f'<p style="margin: 0; {LBL}; font-size: 12px; color: {lc}">{label}</p>'
            f'<div style="flex: 1; display: flex; align-items: center; justify-content: center">{svgm}</div></div>')
def row(title, note, tiles):
    return (f'<section style="display: flex; flex-direction: column; gap: 12px"><div style="display: flex; gap: 18px; align-items: baseline">'
            f'<p style="margin: 0; {LBL}; color: #5A32C0">{title}</p><p style="margin: 0; font-size: 15px; color: {MUTED}">{note}</p></div>'
            f'<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px">{"".join(tiles)}</div></section>')

def board_versiones():
    c = lambda t, h: V.svg(V.CUBO_VB, V.cubo(t), h=h)
    hz = lambda t, h: V.svg(V.HOR_VB, V.horizontal(t), h=h)
    m = lambda t, h: V.svg(V.MONO_VB, V.monograma(t), h=h)
    inner = (row("Principal · cubo", "perfil / portada / set / cierre de video / todo espacio cuadrado o vertical",
                 [tile(PAPER, "Color · fondo claro", c("color", 210), 290), tile(INK, "Color · fondo oscuro", c("color", 210), 290),
                  tile(FOTO, "Blanco · foto o color", c("blanco", 210), 290), tile(PAPER, "Negro · una tinta", c("negro", 210), 290)]) +
             row("Secundaria · horizontal", "solo donde el espacio es muy alargado y delgado: cintillas / encabezados / créditos",
                 [tile(PAPER, "Color · fondo claro", hz("color", 62), 150), tile(INK, "Color · fondo oscuro", hz("color-oscuro", 62), 150),
                  tile(FOTO, "Blanco · foto o color", hz("blanco", 62), 150), tile(PAPER, "Negro · una tinta", hz("negro", 62), 150)]) +
             row("Monograma · la cara de la B", "favicon / ícono de app / donde el cubo ya no se lee",
                 [tile(PAPER, "Color", m("color", 86), 150), tile(INK, "Color · fondo oscuro", m("color", 86), 150),
                  tile(FOTO, "Blanco · foto o color", m("blanco", 86), 150), tile(PAPER, "Negro · una tinta", m("negro", 86), 150)]) +
             f'<p style="margin: 0; font-size: 16px; color: #2E2C29"><strong style="font-weight: 600">Regla:</strong> el cubo y la horizontal nunca aparecen en la misma pieza / se usa uno u otro.</p>')
    return head("Logo v1 · Versiones y color") + root(1440, 1040, "Lado B · logo v1", "Versiones y color",
        "El cubo es el logo / la horizontal lo acompaña solo donde no cabe / el monograma es para lo más chico.", inner) + foot(1440, 1040)

def proteccion(vb, body, X, h, extra_label):
    x, y, W, H = vb; pad = X * 1.25
    big = (x - pad, y - pad, W + 2 * pad, H + 2 * pad)
    sq = lambda sx, sy: f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{X:.1f}" height="{X:.1f}" fill="#DCD2F7"></rect>'
    t = X * 0.42
    marks = (sq(x - X, y - X) + sq(x + W, y + H) +
             f'<text x="{x - X / 2:.1f}" y="{y - X / 2 + t * 0.36:.1f}" font-family="Archivo" font-weight="600" font-size="{t:.1f}" text-anchor="middle" fill="#5A32C0">X</text>'
             f'<rect x="{x - X:.1f}" y="{y - X:.1f}" width="{W + 2 * X:.1f}" height="{H + 2 * X:.1f}" fill="none" stroke="#6B3FD6" stroke-width="{X * 0.025:.1f}" stroke-dasharray="{X * 0.08:.1f} {X * 0.06:.1f}"></rect>'
             f'<rect x="{x:.1f}" y="{y:.1f}" width="{W:.1f}" height="{H:.1f}" fill="none" stroke="#A9A49B" stroke-width="{X * 0.012:.1f}"></rect>')
    return V.svg(big, marks + body, h=h)

def board_proteccion():
    Xc = V.dn / 2; Xh = V.S / 2; Xm = V.S / 4
    cards = [("Cubo", proteccion(V.CUBO_VB, V.cubo("color"), Xc, 330, ""), "X = la mitad de la arista vertical del cubo", "64 px de alto / 16 mm impreso", V.svg(V.CUBO_VB, V.cubo("color"), h=64)),
             ("Horizontal", proteccion(V.HOR_VB, V.horizontal("color"), Xh, 150, ""), "X = la mitad del recuadro de la B", "18 px de alto / 5 mm impreso", V.svg(V.HOR_VB, V.horizontal("color"), h=18)),
             ("Monograma", proteccion(V.MONO_VB, V.monograma("color"), Xm, 150, ""), "X = un cuarto del recuadro", "16 px / 4 mm impreso", V.svg(V.MONO_VB, V.monograma("color"), h=16))]
    cols = ""
    for name, diag, xdef, mn, sample in cards:
        cols += (f'<div style="background: {PAPER}; border-radius: 6px; padding: 24px; display: flex; flex-direction: column; gap: 18px">'
                 f'<p style="margin: 0; {LBL}; color: #5A32C0">{name}</p>'
                 f'<div style="height: 340px; display: flex; align-items: center; justify-content: center">{diag}</div>'
                 f'<p style="margin: 0; font-size: 15px; line-height: 1.45">Protección: <strong style="font-weight: 600">{xdef}</strong>, libre por los cuatro lados.</p>'
                 f'<div style="border-top: 1px solid #D8D2C7; padding-top: 16px; display: flex; flex-direction: column; gap: 12px">'
                 f'<p style="margin: 0; font-size: 15px; line-height: 1.45">Tamaño mínimo: <strong style="font-weight: 600">{mn}</strong></p>'
                 f'<div style="display: flex; gap: 14px; align-items: center">{sample}<span style="font-size: 13px; color: {MUTED}">tamaño real</span></div></div></div>')
    inner = (f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px">{cols}</div>'
             f'<ul style="margin: 0; padding: 0 0 0 18px; font-size: 16px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 6px">'
             f'<li style="margin: 0">Abajo de 64 px el cubo pasa a monograma / no se encoge más</li>'
             f'<li style="margin: 0">La horizontal no baja de 18 px de alto: en créditos más chicos va solo el monograma</li>'
             f'<li style="margin: 0">El logo no se deforma / no se gira / no cambia de colores / no lleva sombra ni caja extra</li></ul>')
    return head("Logo v1 · Protección y tamaño mínimo") + root(1440, 1000, "Lado B · logo v1", "Protección y tamaño mínimo",
        "Cuánto aire necesita cada versión / y desde qué tamaño deja de leerse.", inner) + foot(1440, 1000)

def board_quervo():
    fw = lambda c, w: V.svg(V.FIRMA_VB, V.firma(c), w=w)
    portada = (f'<div style="width: 520px; height: 520px; background: {PAPER}; position: relative; flex-shrink: 0">'
               f'<div style="position: absolute; left: 0; right: 0; top: 70px; display: flex; justify-content: center">{V.svg(V.CUBO_VB, V.cubo("color"), h=290)}</div>'
               f'<div style="position: absolute; left: 0; right: 0; bottom: 40px; display: flex; justify-content: center">{fw(INK, 150)}</div></div>')
    cierre = (f'<div style="width: 640px; height: 360px; background: {INK}; position: relative; flex-shrink: 0">'
              f'<div style="position: absolute; left: 0; right: 0; top: 46px; display: flex; justify-content: center">{V.svg(V.CUBO_VB, V.cubo("color"), h=180)}</div>'
              f'<div style="position: absolute; left: 0; right: 0; bottom: 34px; display: flex; justify-content: center">{fw("#FFFFFF", 140)}</div></div>')
    cap = lambda t: f'<p style="margin: 0; {LBL}; color: {MUTED}">{t}</p>'
    inner = (f'<div style="display: flex; gap: 40px; align-items: flex-start">'
             f'<div style="display: flex; flex-direction: column; gap: 12px">{cap("Portada del podcast 1:1")}{portada}</div>'
             f'<div style="display: flex; flex-direction: column; gap: 12px">{cap("Cierre de video 16:9")}{cierre}'
             f'<ul style="margin: 18px 0 0; padding: 0 0 0 18px; font-size: 16px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 8px; max-width: 640px">'
             f'<li style="margin: 0">La firma va abajo y centrada / separada del cubo por lo menos 2 X</li>'
             f'<li style="margin: 0">QUERVO siempre en una tinta: negro en fondo claro / blanco en fondo oscuro / nunca en morado</li>'
             f'<li style="margin: 0">La firma mide a lo mucho la mitad del ancho del cubo / el podcast manda</li>'
             f'<li style="margin: 0">QUERVO no baja de 140 px de ancho (versión chica) / si no cabe, la firma se quita</li>'
             f'<li style="margin: 0">Nunca dentro del cubo / nunca en avatares ni favicon</li></ul></div></div>')
    return head("Logo v1 · Firma con QUERVO") + root(1440, 860, "Lado B · logo v1", "Firma con QUERVO Studios",
        "Una producción de QUERVO Studios / abajo, chica y en una tinta.", inner) + foot(1440, 860)

if __name__ == "__main__":
    write_files()
    os.makedirs(OUTC, exist_ok=True)
    for name, fn in (("v1-Versiones.dc.html", board_versiones), ("v1-Proteccion.dc.html", board_proteccion), ("v1-Firma-QUERVO.dc.html", board_quervo)):
        open(os.path.join(OUTC, name), "w").write(fn())
    print(sorted(os.listdir(os.path.join(OUTV, "svg"))), sorted(os.listdir(os.path.join(OUTV, "redes"))))
