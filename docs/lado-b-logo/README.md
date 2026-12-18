# Lado B · logo · exploración

Logo del podcast. Lienzo con las rutas y el v1: https://claude.ai/artifact/GSn9yohSvGJRqR9WB6jJSB

| Ruta | Idea | Letra de "LADO" |
|---|---|---|
| 1 · Cara B | La B es un casete volteado: las panzas son las dos bobinas | Archivo Black (press kit) |
| 2 · Fuera de cuadro | La B se sale del visor / lo que queda afuera va en contorno | Archivo ExtraCondensed ExtraBold |
| 3 · Toma B | La B se abre como claqueta / dos tonos: Ana arriba / invitado abajo | Bricolage Grotesque ExtraBold |
| 4 · Cubo | Franja que dobla sobre un cubo isométrico: LA arriba / DO de frente / B en la cara lateral, en morado | Archivo Black inclinada |
| 4b · Cubo con contorno | La referencia de Francisco: ángulo de 45°, caras blancas, LA y DO morados, cara lateral morada, contorno morado | Archivo ExtraCondensed inclinada |
| 4c · Versión horizontal | Secundaria: LADO en letra sola y la B en su recuadro morado / sin contornos ni divisiones / nunca convive con el cubo | Archivo ExtraCondensed |

Estado: **elegida la ruta 4b.** Es el logo v1.

## Logo v1

| Versión | Uso | Protección (X) | Mínimo |
|---|---|---|---|
| Cubo · principal | Perfil / portada / set / cierre de video / todo espacio cuadrado o vertical | ½ arista vertical del cubo | 64 px / 16 mm |
| Horizontal · secundaria | Solo espacios muy alargados y delgados: cintillas / encabezados / créditos | ½ recuadro de la B | 18 px de alto / 5 mm |
| Monograma | Favicon / ícono de app / donde el cubo ya no se lee | ¼ del recuadro | 16 px / 4 mm |

Reglas: el cubo y la horizontal nunca van en la misma pieza / el nombre no se repite junto al cubo / no se deforma, no se gira, no cambia de color.

Firma: "Una producción de QUERVO Studios" abajo y centrada / a 2X del cubo como mínimo / QUERVO siempre en una tinta (negro o blanco, nunca morado) / a lo mucho la mitad del ancho del cubo / se quita si QUERVO queda debajo de 140 px / nunca en avatares ni favicon.

Color: morado `#6B3FD6` / morado claro `#A98BFF` (LADO sobre fondo oscuro) / tinta `#141414` / papel `#F3EFE8`.

Archivos en `v1/`:

- `svg/`: cubo, horizontal, monograma y firma en color / blanco / negro. Letras en trazos / sin fuentes. El contorno del cubo es un `stroke`.
- `png/`: los mismos con fondo transparente.
- `redes/`: avatar 1080 (tinta y lila) / portada de podcast 3000 / favicon 512 · 180 · 32 · 16.

## Generador

"LADO" y la B salen como trazos (sin depender de fuentes instaladas). Requiere Python 3 y `fonttools`.

```bash
pip install fonttools
./generador/fuentes.sh
python3 generador/build.py && python3 generador/build4.py && python3 generador/build4b.py && python3 generador/build4c.py   # escribe las mesas del lienzo en ./salida
python3 generador/build_v1.py   # logo v1: escribe ./v1 (svg / png / redes) y sus mesas en ./salida
```

La geometría de cada B está en `generador/marks.py`.
