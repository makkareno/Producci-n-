# Lado B · logo · exploración

Cuatro rutas para el logo del podcast. Lienzo con las cuatro: https://claude.ai/artifact/GSn9yohSvGJRqR9WB6jJSB

| Ruta | Idea | Letra de "LADO" |
|---|---|---|
| 1 · Cara B | La B es un casete volteado: las panzas son las dos bobinas | Archivo Black (press kit) |
| 2 · Fuera de cuadro | La B se sale del visor / lo que queda afuera va en contorno | Archivo ExtraCondensed ExtraBold |
| 3 · Toma B | La B se abre como claqueta / dos tonos: Ana arriba / invitado abajo | Bricolage Grotesque ExtraBold |
| 4 · Cubo | Franja que dobla sobre un cubo isométrico: LA arriba / DO de frente / B en la cara lateral, en morado | Archivo Black inclinada |
| 4b · Cubo, ángulos | Sobre la referencia de Francisco: caras blancas, LA y DO morados, cara lateral morada / giro de 45° a 26° / con y sin contorno | Archivo ExtraCondensed inclinada |

Estado: **esperando que Francisco elija ruta.** Con esa sale el refinamiento (horizontal / apilada / monograma / positivo / negativo / una tinta / protección / mínimo), los archivos finales y la firma con QUERVO Studios.

## Generador

"LADO" y la B salen como trazos (sin depender de fuentes instaladas). Requiere Python 3 y `fonttools`.

```bash
pip install fonttools
./generador/fuentes.sh
python3 generador/build.py && python3 generador/build4.py && python3 generador/build4b.py   # escribe las mesas del lienzo en ./salida
```

La geometría de cada B está en `generador/marks.py`.
