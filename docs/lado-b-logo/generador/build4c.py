import os, tira as T, cubo2 as C, build as Bd
LBL, MUTED, BOARD, INK, PAPER = Bd.LBL, Bd.MUTED, Bd.BOARD, Bd.INK, Bd.PAPER
def panel(bg, label, lc, body):
    return f'''<div style="background: {bg}; border-radius: 6px; height: 300px; box-sizing: border-box; padding: 28px 32px; display: flex; flex-direction: column">
<p style="margin: 0; {LBL}; color: {lc}">{label}</p>
<div style="flex: 1; display: flex; align-items: center; justify-content: center">{body}</div>
</div>'''
def use(label, body, w):
    return f'''<div style="display: flex; flex-direction: column; gap: 14px; width: {w}px">
<p style="margin: 0; {LBL}; color: {MUTED}">{label}</p>{body}</div>'''
lower = f'''<div style="position: relative; width: 640px; height: 300px; background: #3A3631; border-radius: 6px; overflow: hidden">
<div style="position: absolute; left: 32px; bottom: 32px; display: flex; flex-direction: column; align-items: flex-start; gap: 10px">
{T.tira(h=34, outline=10)}
<p style="margin: 0; font-family: Archivo, sans-serif; font-weight: 600; font-size: 20px; color: #FFFFFF">[Nombre del invitado]</p>
<p style="margin: 0; font-family: Archivo, sans-serif; font-size: 14px; color: #D9D4CC">[Oficio]</p>
</div>
<p style="position: absolute; top: 20px; right: 24px; margin: 0; {LBL}; color: #BDB6AA">Cuadro de video 16:9</p>
</div>'''
html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Ruta 4 · Tira horizontal</title>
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
<div style="width: 1440px; height: 1230px; box-sizing: border-box; padding: 56px 64px; background: {BOARD}; color: {INK}; display: flex; flex-direction: column; gap: 32px; font-family: Archivo, sans-serif">
<header style="display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 10px; max-width: 900px">
<p style="margin: 0; {LBL}; color: #5A32C0">Ruta 4 · versión secundaria · prueba</p>
<h1 style="margin: 0; font-family: 'Archivo Black', sans-serif; font-weight: 400; font-size: 52px; line-height: 1; letter-spacing: -0.01em">Tira desdoblada</h1>
<p style="margin: 0; font-family: Newsreader, serif; font-style: italic; font-size: 24px; line-height: 1.3">El cubo abierto en una tira: LA / DO / B de corrido, con los pliegues marcados.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 8px; align-items: flex-end">
<div style="display: flex; align-items: center; gap: 14px">{C.cube(45, outline=12, h=96)}<span style="font-size: 22px; color: {MUTED}">o</span>{T.tira(h=40, outline=12)}</div>
<p style="margin: 0; max-width: 300px; font-size: 14px; line-height: 1.45; color: {MUTED}; text-align: right">Una o la otra / nunca las dos en la misma pieza</p>
</div>
</header>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{panel(INK, "Sobre tinta / pliegues sólidos", "#A9A49B", T.tira(h=150))}
{panel(PAPER, "Sobre papel / pliegues sólidos", MUTED, T.tira(h=150))}
{panel(INK, "Sobre tinta / pliegues punteados", "#A9A49B", T.tira(h=150, dashed=True))}
{panel(PAPER, "Sobre papel / pliegues punteados", MUTED, T.tira(h=150, dashed=True))}
</div>
<div style="display: flex; gap: 56px; align-items: flex-start">
{use("Cintilla en video", lower, 640)}
<div style="display: flex; flex-direction: column; gap: 22px">
{use("Encabezado web / firma de correo", f'<div style="background: #FFFFFF; padding: 16px 20px; border-radius: 6px; width: 320px; box-sizing: border-box">{T.tira(h=30, outline=10)}</div>', 320)}
{use("Créditos (chica)", f'<div style="display: flex; gap: 20px; align-items: center">{T.tira(h=22, outline=9)}{T.tira(h=16, outline=8)}</div>', 320)}
<ul style="margin: 4px 0 0; padding: 0 0 0 18px; font-size: 15px; line-height: 1.5; color: #2E2C29; display: flex; flex-direction: column; gap: 6px; max-width: 520px">
<li style="margin: 0">El cubo va donde hay espacio cuadrado: perfil / portada / set / cierre de video</li>
<li style="margin: 0">La tira va donde el espacio es ancho y bajo: cintillas / encabezados / créditos</li>
<li style="margin: 0">El punteado se lee como “recortar y doblar” / el sólido se ve más limpio en chico</li>
</ul>
</div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1230}}}}'>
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
open(Bd.OUT + "Ruta-4c.dc.html", "w").write(html)
print(len(html))
