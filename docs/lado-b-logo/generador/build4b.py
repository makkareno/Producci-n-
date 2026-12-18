import os, cubo2 as C, build as Bd
LBL, MUTED, BOARD, INK, PAPER = Bd.LBL, Bd.MUTED, Bd.BOARD, Bd.INK, Bd.PAPER
ANG = [(45, "45° · tu referencia"), (38, "38°"), (32, "32°"), (26, "26°")]
def panel(bg, label, lc):
    return f'''<div style="background: {bg}; border-radius: 6px; height: 560px; box-sizing: border-box; padding: 28px 32px; display: flex; flex-direction: column">
<p style="margin: 0; {LBL}; color: {lc}">{label}</p>
<div style="flex: 1; display: flex; align-items: center; justify-content: center">{C.cube(45, outline=12, h=430)}</div>
</div>'''
def mini(bg, size, h, o, rad):
    return f'<div style="width: {size}px; height: {size}px; border-radius: {rad}; background: {bg}; display: flex; align-items: center; justify-content: center; flex-shrink: 0">{C.cube(45, outline=o, h=h)}</div>'
minis = "".join([
    Bd.cell("Avatar 110 px", Bd.mini_pair([mini(INK, 110, 84, 16, "50%"), mini(PAPER, 110, 84, 16, "50%")])),
    Bd.cell("Favicon 32 px", Bd.mini_pair([mini(INK, 32, 28, 26, "7px"), mini(PAPER, 32, 28, 26, "7px")])),
    Bd.cell("Favicon 16 px", Bd.mini_pair([mini(INK, 16, 15, 40, "3px"), mini(PAPER, 16, 15, 40, "3px")])),
])
html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Ruta 4 · Cubo con contorno</title>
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
<div style="width: 1440px; height: 990px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 32px; font-family: Archivo, sans-serif">
<header style="display: flex; flex-direction: column; gap: 10px">
<p style="margin: 0; {LBL}; color: #5A32C0">Ruta 4 · sobre la referencia de Francisco</p>
<h1 style="margin: 0; font-family: 'Archivo Black', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">Cubo con contorno</h1>
<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">El ángulo de la referencia / LA y DO leen en la misma dirección / el contorno morado reparte el peso.</p>
</header>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{panel(INK, "Sobre tinta", "#A9A49B")}
{panel(PAPER, "Sobre papel", MUTED)}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
{minis}
<ul style="margin: 30px 0 0; padding: 0 0 0 18px; font-size: 15px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 6px; max-width: 460px">
<li style="margin: 0">El contorno separa el cubo blanco del fondo claro y reparte el morado</li>
<li style="margin: 0">En favicon el contorno llena el cuadro: ahí conviene la cara de la B sola</li>
</ul>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":990}}}}'>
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
print(len(html))
