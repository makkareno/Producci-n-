import json, itertools, render as R, marks as M
INK, PAPER, RED, REDD = M.INK, M.PAPER, M.RED, M.RED_D
BOARD = "#E6E1D8"; MUTED = "#55524C"
import os
OUT = os.path.join(os.path.dirname(__file__), "..", "salida") + "/"
_n = itertools.count()
def uid(p): return f"{p}{next(_n)}"

ROUTES = {
 1: dict(file="Main.dc.html", name="Cara B", title="Ruta 1 · Cara B",
   reason="La B es el casete volteado: el lado que nadie pone primero / el que termina siendo el favorito.",
   type="LADO en Archivo Black (la del press kit) / B dibujada: las panzas son las dos bobinas",
   notes=["En 110 px las bobinas se leen", "En favicon los ejes se pierden: va la B con los huecos lisos"],
   word=lambda ink, red, w: R.r1_word(ink, red, w=w),
   word_w=470,
   mono=lambda ink, red, h: R.r1_mono(red, h=h), mono_h=124,
   avatar=lambda ink, red: R.r1_mono(red, h=58),
   fav=lambda ink, red, s: R.r1_mono(red, h=(22 if s == 32 else 12), hubs=False),
   alt=lambda word: R.r1_word(INK, RED, h=40, word=word)),
 2: dict(file="Ruta-2.dc.html", name="Fuera de cuadro", title="Ruta 2 · Fuera de cuadro",
   reason="La B no cabe en el encuadre: lo que queda afuera es justo de lo que se habla.",
   type="LADO en Archivo ExtraCondensed (letra de créditos) / esquinas de visor / la B se sale y queda en contorno",
   notes=["En 110 px el contorno aguanta", "En favicon el contorno desaparece: va la B completa saliéndose de las esquinas"],
   word=lambda ink, red, w: R.r2_word(uid("w"), ink, red, w=w),
   word_w=420,
   mono=lambda ink, red, h: R.r2_mono(uid("m"), ink, red, h=h), mono_h=160,
   avatar=lambda ink, red: R.r2_mono(uid("a"), ink, red, h=74),
   fav=lambda ink, red, s: R.r2_mono_solid(ink, red, h=(25 if s == 32 else 14)),
   alt=lambda word: R.r2_word(uid("n"), INK, RED, h=57, word=word)),
 3: dict(file="Ruta-3.dc.html", name="Toma B", title="Ruta 3 · Toma B",
   reason="La B se abre como claqueta / y parte la pantalla en dos: Ana arriba / invitado abajo.",
   type="LADO en Bricolage Grotesque ExtraBold (más cálida, más pop) / B partida en dos tonos",
   notes=["Se lee igual en 110 px que en 16 px", "En una tinta la división se sostiene por el corte y el giro"],
   word=lambda ink, red, w: R.r3_word(uid("w"), ink, ink, red, w=w),
   word_w=460,
   mono=lambda ink, red, h: R.r3_mono(uid("m"), ink, red, h=h), mono_h=156,
   avatar=lambda ink, red: R.r3_mono(uid("a"), ink, red, h=74),
   fav=lambda ink, red, s: R.r3_mono(uid("f"), ink, red, h=(30 if s == 32 else 16)),
   alt=lambda word: R.r3_word(uid("n"), INK, INK, RED, h=51, word=word)),
}

LBL = "font-family: Archivo, sans-serif; font-weight: 600; font-size: 13px; letter-spacing: 0.14em; text-transform: uppercase"

def panel(r, bg, fg, red, label):
    lc = "#A9A49B" if bg == INK else MUTED
    return f'''<div style="background: {bg}; border-radius: 6px; height: 470px; box-sizing: border-box; padding: 28px 32px; display: flex; flex-direction: column">
<p style="margin: 0; {LBL}; color: {lc}">{label}</p>
<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 52px">
{r["word"](fg, red, r["word_w"])}
{r["mono"](fg, red, r["mono_h"])}
</div>
</div>'''

def mini_pair(contents):
    return '<div style="display: flex; gap: 14px; align-items: center">' + "".join(contents) + "</div>"

def avatar(r, bg, fg, red):
    return f'<div style="width: 110px; height: 110px; border-radius: 50%; background: {bg}; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{r["avatar"](fg, red)}</div>'

def fav(r, bg, fg, red, s):
    rad = 7 if s == 32 else 3
    return f'<div style="width: {s}px; height: {s}px; border-radius: {rad}px; background: {bg}; display: flex; align-items: center; justify-content: center; flex-shrink: 0; overflow: hidden">{r["fav"](fg, red, s)}</div>'

def tab(r, s):
    # browser-tab strip at real size
    return f'''<div style="display: flex; align-items: center; gap: 8px; background: #FFFFFF; border-radius: 8px 8px 0 0; padding: 8px 14px; width: 190px; box-sizing: border-box">
{fav(r, INK, PAPER, REDD, 16)}<span style="font-family: Archivo, sans-serif; font-size: 13px; color: #3C3A36">Lado B · Ep. 01</span></div>'''

def cell(label, inner):
    return f'''<div style="display: flex; flex-direction: column; gap: 14px">
<p style="margin: 0; {LBL}; color: {MUTED}">{label}</p>
{inner}
</div>'''

def board(n):
    r = ROUTES[n]
    notes = "".join(f'<li style="margin: 0">{t}</li>' for t in r["notes"])
    minis = "".join([
        cell("Avatar 110 px", mini_pair([avatar(r, INK, PAPER, REDD), avatar(r, PAPER, INK, RED)])),
        cell("Favicon 32 px", mini_pair([fav(r, INK, PAPER, REDD, 32), fav(r, PAPER, INK, RED, 32)])),
        cell("Favicon 16 px", mini_pair([fav(r, INK, PAPER, REDD, 16), fav(r, PAPER, INK, RED, 16)])),
        cell("En una pestaña", tab(r, 16)),
    ])
    alts = "".join(f'<div style="display: flex; align-items: center">{r["alt"](w)}</div>' for w in ["MODO", "LA CARA"])
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{r["title"]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600&amp;family=Archivo+Black&amp;family=Newsreader:ital,opsz,wght@1,6..72,400&amp;display=swap">
<style>
body{{margin:0}}
a{{color:#141414}}a:hover{{color:#D1222B}}
</style>
</helmet>
<div style="width: 1440px; height: 1060px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 32px; font-family: Archivo, sans-serif">
<header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 10px; max-width: 980px">
<p style="margin: 0; {LBL}; color: #B01B23">Ruta {n} de 3</p>
<h1 style="margin: 0; font-family: 'Archivo Black', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">{r["name"]}</h1>
<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">{r["reason"]}</p>
</div>
<p style="margin: 0; max-width: 270px; font-size: 14px; line-height: 1.45; color: {MUTED}">{r["type"]}</p>
</header>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{panel(r, INK, PAPER, REDD, "Sobre tinta")}
{panel(r, PAPER, INK, RED, "Sobre papel")}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
{minis}
<ul style="margin: 30px 0 0; padding: 0 0 0 18px; font-size: 15px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 6px; max-width: 300px">{notes}</ul>
</div>
<div style="display: flex; align-items: center; gap: 56px; border-top: 1px solid #C9C3B8; padding-top: 26px">
<p style="margin: 0; {LBL}; color: {MUTED}; width: 150px; line-height: 1.5">Si cambia el nombre</p>
{alts}
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1060}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-18T18:00:00Z"}, "title": "Lado B · exploración de logo",
  "launch": {"view": "canvas"}, "pages": [],
  "boards": {r["file"]: {"x": (n - 1) * 1520, "y": 0, "w": 1440, "h": 1060, "title": r["title"]} for n, r in ROUTES.items()},
  "order": [ROUTES[n]["file"] for n in (1, 2, 3)],
  "notes": {
    "titulo": {"x": 0, "y": -300, "text": "Lado B · logo · 3 rutas", "kind": "title1", "maxW": 4400},
    "siguiente": {"x": 4640, "y": 0, "w": 380, "size": "m", "fill": "yellow" if False else "orange",
      "text": "Siguiente paso: Francisco elige una ruta.\n\nCon esa sale el refinamiento: horizontal / apilada / monograma B / positivo / negativo / una tinta / espacio de protección / tamaño mínimo.\n\nLa firma con QUERVO Studios va en esa misma entrega."}
  },
  "designSystems": []}
import sys
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in (1, 2, 3):
        open(OUT + ROUTES[n]["file"], "w").write(board(n))
    open(OUT + "canvas.json", "w").write(json.dumps(canvas, ensure_ascii=False, indent=1))
    import os
    for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(OUT + f))
