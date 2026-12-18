import os, cubo2 as C, build as Bd
LBL, MUTED, BOARD, INK, PAPER = Bd.LBL, Bd.MUTED, Bd.BOARD, Bd.INK, Bd.PAPER
ANG = [(45, "45° · tu referencia"), (38, "38°"), (32, "32°"), (26, "26°")]
def cell(psi, name, outline):
    pct = round(C.purple_share(psi) * 100)
    o_big, o_av, o_fav = (12, 16, 26) if outline else (0, 0, 0)
    return f'''<div style="background: {PAPER}; border-radius: 6px; padding: 24px; display: flex; flex-direction: column; gap: 18px; align-items: center">
<div style="height: 250px; display: flex; align-items: center">{C.cube(psi, outline=o_big, h=240)}</div>
<p style="margin: 0; font-size: 15px; color: {INK}; text-align: center"><strong style="font-weight: 600">{name}</strong> / {pct} % morado</p>
<div style="display: flex; gap: 16px; align-items: center">
<div style="width: 110px; height: 110px; border-radius: 50%; background: #E4DEF7; display: flex; align-items: center; justify-content: center">{C.cube(psi, outline=o_av, h=84)}</div>
<div style="width: 32px; height: 32px; border-radius: 7px; background: #E4DEF7; display: flex; align-items: center; justify-content: center">{C.cube(psi, outline=o_fav, h=28)}</div>
</div>
</div>'''
def row(title, note, outline):
    cells = "".join(cell(p, n, outline) for p, n in ANG)
    return f'''<section style="display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; gap: 20px; align-items: baseline"><p style="margin: 0; {LBL}; color: #5A32C0">{title}</p><p style="margin: 0; font-size: 15px; color: {MUTED}">{note}</p></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px">{cells}</div>
</section>'''
html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Ruta 4 · Cubo, ángulos y contorno</title>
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
<div style="width: 1440px; height: 1290px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 32px; font-family: Archivo, sans-serif">
<header style="display: flex; flex-direction: column; gap: 10px">
<p style="margin: 0; {LBL}; color: #5A32C0">Ruta 4 · sobre la referencia de Francisco</p>
<h1 style="margin: 0; font-family: 'Archivo Black', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">Cubo: ángulos y contorno</h1>
<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">Mientras más gira el cubo / más angosta queda la cara morada y menos pesa a la derecha.</p>
</header>
{row("Sin contorno", "caras blancas, como la referencia", False)}
{row("Con contorno morado", "el contorno reparte el morado por todo el cubo", True)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1290}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
os.makedirs(Bd.OUT, exist_ok=True)
open(Bd.OUT + "Ruta-4b.dc.html", "w").write(html)
print(len(html), [round(C.purple_share(p)*100) for p, _ in ANG])
