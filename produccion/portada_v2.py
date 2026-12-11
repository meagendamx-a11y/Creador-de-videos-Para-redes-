"""Portada vertical v2 (1080×1920) para Reels, TikTok y Shorts: fondo crema, pose(s) de la biblioteca y 2 líneas
de texto en cajas alternadas negra/amarilla (guía: docs/guia_miniaturas.md). Todo dentro de y 240–1680 (recorte 3:4).

Uso: python3 produccion/portada_v2.py <salida.png> "LÍNEA 1" "LÍNEA 2" pose[@x] [pose[@x] ...]
     p. ej. ... "¿HABLARLO YA" "O IRTE UN RATO?" observadora/11_explica@330 observador/04_brazos_cruzados@760
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collage  # noqa: E402  (reutiliza fuentes, colores y la carga de poses)

W, H = 1080, 1920
NEGRO, AMARILLO, BLANCO = (29, 29, 43), (255, 216, 74), (255, 255, 255)


def caja(d, cy, texto, fondo, tinta, tam=92):
    while True:  # se achica hasta caber con margen (zona segura de 900 px de ancho)
        f = collage._font(tam, "Black")
        x0, y0, x1, y1 = d.textbbox((0, 0), texto, font=f)
        if x1 - x0 <= 840 or tam <= 50:
            break
        tam -= 4
    w, h = x1 - x0, y1 - y0
    px, py = 34, 22
    d.rounded_rectangle((W / 2 - w / 2 - px, cy - h / 2 - py, W / 2 + w / 2 + px, cy + h / 2 + py), 22, fill=fondo)
    d.text((W / 2, cy), texto, font=f, fill=tinta, anchor="mm")


def main(out, l1, l2, *poses):
    im = Image.new("RGB", (W, H), collage.FONDO)
    piso = 1600
    sombra = Image.new("RGBA", (560, 64), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).ellipse((0, 0, 560, 64), fill=(0, 0, 0, 22))
    alto = 1000 if len(poses) == 1 else 860
    for p in poses:
        nombre, _, x = p.partition("@")
        x = int(x or 540)
        pose = collage.cargar_pose(nombre, Path("."))
        a = alto if pose.height >= pose.width else int(alto * 0.62)   # poses acostadas: más bajas
        pose = pose.resize((int(pose.width * a / pose.height), a), Image.LANCZOS)
        if pose.width > 1000:
            pose = pose.resize((1000, int(pose.height * 1000 / pose.width)), Image.LANCZOS)
        im.paste(sombra, (x - 280, piso - 32), sombra)
        im.paste(pose, (x - pose.width // 2, piso - pose.height), pose)
    d = ImageDraw.Draw(im)
    caja(d, 360, l1, NEGRO, BLANCO)
    caja(d, 500, l2, AMARILLO, NEGRO)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)
    print("OK", out)


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
