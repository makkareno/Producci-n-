# Lado B · logo · exploración

Cuatro rutas para el logo del podcast. Lienzo con las cuatro: https://claude.ai/artifact/GSn9yohSvGJRqR9WB6jJSB

| Ruta | Idea | Letra de "LADO" |
|---|---|---|
| 1 · Cara B | La B es un casete volteado: las panzas son las dos bobinas | Archivo Black (press kit) |
| 2 · Fuera de cuadro | La B se sale del visor / lo que queda afuera va en contorno | Archivo ExtraCondensed ExtraBold |
| 3 · Toma B | La B se abre como claqueta / dos tonos: Ana arriba / invitado abajo | Bricolage Grotesque ExtraBold |
| 4 · Cubo | Franja que dobla sobre un cubo isométrico: LA arriba / DO de frente / B en la cara lateral, en morado | Archivo Black inclinada |
| 4b · Cubo con contorno | La referencia de Francisco: ángulo de 45°, caras blancas, LA y DO morados, cara lateral morada, contorno morado | Archivo ExtraCondensed inclinada |
| 4c · Versión horizontal | Secundaria: LADO en letra sola y la B en su recuadro morado / sin contornos ni divisiones / nunca convive con el cubo | Archivo ExtraCondensed |

Estado: **esperando que Francisco elija ruta.** Con esa sale el refinamiento (horizontal / apilada / monograma / positivo / negativo / una tinta / protección / mínimo), los archivos finales y la firma con QUERVO Studios.

## Generador

"LADO" y la B salen como trazos (sin depender de fuentes instaladas). Requiere Python 3 y `fonttools`.

```bash
pip install fonttools
./generador/fuentes.sh
python3 generador/build.py && python3 generador/build4.py && python3 generador/build4b.py && python3 generador/build4c.py   # escribe las mesas del lienzo en ./salida
```

La geometría de cada B está en `generador/marks.py`.
