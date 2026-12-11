"""Importa una pose de Gemini a la biblioteca: quita el fondo blanco, recorta y la guarda como PNG con transparencia.

Uso: python3 produccion/importar_pose.py <imagen> <grupo/nombre> [<imagen> <grupo/nombre> ...]
     p. ej. python3 produccion/importar_pose.py descargas/a.jpg observadora/04_escribiendo

Por qué un script aparte del editor: las poses de Gemini traen fondo blanco puro (255) y el cuerpo del personaje
es blanco cálido (~251,248,241). Ese margen permite separar bien el fondo, incluidos los huecos encerrados
(entre las patas del banco o entre los brazos), cosa que el relleno desde el borde del editor no alcanza.
Se hace una sola vez por pose y el editor usa el PNG con transparencia tal cual.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
POSES_DIR = ROOT / "personaje" / "biblioteca_poses"
ALTO_MAX = 1400          # suficiente para el escenario (≤ 900 px de alto en el video) con margen para zoom
BLANCO = 249             # min(R,G,B) ≥ esto = fondo candidato (el cuerpo queda por debajo, ~241)
SOMBRA_MIN, SOMBRA_SAT = 205, 12   # gris claro casi sin color pegado al fondo = sombra de Gemini; también se quita
HUECO_PX = 15            # huecos encerrados más angostos que esto (px) se conservan: brillos y detalles


def _relleno_desde_borde(cand):
    """Marca con 128 lo candidato conectado al borde (cand: imagen L con 255 = candidato)."""
    w, h = cand.size
    for x in range(0, w, 8):
        for y in (0, h - 1):
            if cand.getpixel((x, y)) == 255:
                ImageDraw.floodfill(cand, (x, y), 128, thresh=0)
    for y in range(0, h, 8):
        for x in (0, w - 1):
            if cand.getpixel((x, y)) == 255:
                ImageDraw.floodfill(cand, (x, y), 128, thresh=0)
    return cand


def quitar_fondo(img):
    rgb = img.convert("RGB")
    if rgb.height > ALTO_MAX:
        rgb = rgb.resize((round(rgb.width * ALTO_MAX / rgb.height), ALTO_MAX), Image.LANCZOS)
    a = np.asarray(rgb).astype(np.int16)
    mn, mx = a.min(axis=2), a.max(axis=2)

    # 1) blanco puro conectado al borde; se limpian motas de compresión JPEG con apertura morfológica
    cand = Image.fromarray(np.where(mn >= BLANCO, 255, 0).astype(np.uint8))
    cand = cand.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    fondo = np.asarray(_relleno_desde_borde(cand)) == 128

    # 2) sombra suave de Gemini (gris claro sin color) que toca el fondo
    sombra = (mn >= SOMBRA_MIN) & ((mx - mn) < SOMBRA_SAT) & ~fondo
    # fondo + sombra en un solo valor y relleno desde el borde: solo la sombra pegada al fondo se vuelve fondo
    # (el sombreado del cuerpo está encerrado por la línea oscura y no se alcanza)
    mi = Image.fromarray(np.where(fondo | sombra, 255, 0).astype(np.uint8))
    fondo = np.asarray(_relleno_desde_borde(mi)) == 128

    # 3) huecos encerrados de blanco puro (entre patas del banco, entre brazos y cuerpo): una apertura morfológica
    # grande borra los brillos chicos y deja solo huecos amplios; no hace falta etiquetar componentes (es lento)
    resto = Image.fromarray(np.where((mn >= BLANCO) & ~fondo, 255, 0).astype(np.uint8))
    abierto = resto.filter(ImageFilter.MinFilter(HUECO_PX)).filter(ImageFilter.MaxFilter(HUECO_PX))
    fondo |= (np.asarray(abierto) == 255) & (mn >= BLANCO)

    # alfa con borde suave de ~1 px para que la línea no quede dentada
    alfa = Image.fromarray(np.where(fondo, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    out = rgb.convert("RGBA")
    out.putalpha(alfa)
    caja = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    out = out.crop(caja)
    m = 12  # margen transparente
    lienzo = Image.new("RGBA", (out.width + 2 * m, out.height + 2 * m), (0, 0, 0, 0))
    lienzo.paste(out, (m, m))
    return lienzo


def main(args):
    if len(args) < 2 or len(args) % 2:
        sys.exit(__doc__)
    for src, nombre in zip(args[::2], args[1::2]):
        dst = POSES_DIR / (nombre + ".png")
        dst.parent.mkdir(parents=True, exist_ok=True)
        im = quitar_fondo(Image.open(src))
        im.save(dst, optimize=True)
        print(f"OK {nombre}: {im.size[0]}×{im.size[1]} -> {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
