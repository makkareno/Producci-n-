import os, cubo, build as Bd
INK, PAPER = Bd.INK, Bd.PAPER
LBL, MUTED, BOARD = Bd.LBL, Bd.MUTED, Bd.BOARD
def pnl(bg, fg, b, label):
    lc = "#A9A49B" if bg == INK else MUTED
    return f'''<div style="background: {bg}; border-radius: 6px; height: 470px; box-sizing: border-box; padding: 28px 32px; display: flex; flex-direction: column">
<p style="margin: 0; {LBL}; color: {lc}">{label}</p>
<div style="flex: 1; display: flex; align-items: center; justify-content: center">{cubo.cube(cubo.ON_INK if bg == INK else cubo.ON_PAPER, h=300)}</div>
</div>'''
def box(bg, fg, b, size, h, edge, rad):
    return f'<div style="width: {size}px; height: {size}px; border-radius: {rad}; background: {bg}; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{cubo.cube(cubo.ON_INK if bg == INK else cubo.ON_PAPER, h=h)}</div>'
def pair(label, size, h, edge, rad):
    return Bd.cell(label, Bd.mini_pair([box(INK, PAPER, cubo.PUR_D, size, h, edge, rad), box(PAPER, INK, cubo.PUR, size, h, edge, rad)]))
minis = pair("Avatar 110 px", 110, 66, 0, "50%") + pair("Favicon 32 px", 32, 24, 0, "7px") + pair("Favicon 16 px", 16, 12, 0, "3px")
html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Ruta 4 · Cubo</title>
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
<div style="width: 1440px; height: 960px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 32px; font-family: Archivo, sans-serif">
<header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 10px; max-width: 980px">
<p style="margin: 0; {LBL}; color: #5A32C0">Ruta 4 · idea de Francisco</p>
<h1 style="margin: 0; font-family: 'Archivo Black', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">Cubo</h1>
<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">Una franja le da la vuelta al cubo: LA arriba / DO de frente / la B en la cara que apenas se alcanza a ver.</p>
</div>
<p style="margin: 0; max-width: 270px; font-size: 14px; line-height: 1.45; color: {MUTED}">Trazos de Archivo Black inclinados en isométrico / LA y DO leen en la misma dirección / morado en lugar de rojo, por ahora</p>
</header>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{pnl(INK, PAPER, cubo.PUR_D, "Sobre tinta")}
{pnl(PAPER, INK, cubo.PUR, "Sobre papel")}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
{minis}
<ul style="margin: 30px 0 0; padding: 0 0 0 18px; font-size: 15px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 6px; max-width: 420px">
<li style="margin: 0">En 110 px se lee el cubo y la B</li>
<li style="margin: 0">En favicon solo sobrevive la B: ahí iría la cara lateral sola</li>
<li style="margin: 0">Es la única ruta que se lee como objeto / sirve para animar el giro del cubo en intros</li>
</ul>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":960}}}}'>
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
open(Bd.OUT + "Ruta-4.dc.html", "w").write(html)
print(len(html))
