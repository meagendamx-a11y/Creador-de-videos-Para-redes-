"""Formato v2 "collage": La Observadora (o El Observador) sobre fondo claro, con stickers, flechas, globos y listas
que aparecen con un pequeño "pop" mientras habla la voz. Lo usa editar.py cuando la config trae "modo": "collage".

Diseño (ver docs/sistema_v2.md):
- Zonas en 1080×1920: barra de la app y<190 · título 230–370 · gancho/subtítulos 420–620 · escenario 640–1560 ·
  botones laterales x>940 entre y 820–1590 · nombre y descripción y>1590. Nada importante fuera de su zona.
- Todo se dibuja con PIL cuadro por cuadro y se manda crudo a ffmpeg (sin archivos intermedios por cuadro).
- Las poses viven en personaje/biblioteca_poses/ y se reutilizan entre videos; el fondo blanco de la imagen
  de Gemini se vuelve transparente solo si está conectado al borde (el cuerpo del personaje también es blanco).
"""
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "produccion" / "fuentes" / "Nunito.ttf"
EMOJI_FONT = Path("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
POSES_DIR = ROOT / "personaje" / "biblioteca_poses"
W, H, FPS = 1080, 1920, 30

FONDO = (252, 250, 246)
TINTA = (29, 29, 43)
ACENTO = (217, 72, 15)      # palabras clave, flechas y tachones
AZUL = (63, 127, 181)       # azul de la marca
GRIS = (120, 110, 100)
COLORES = {"tinta": TINTA, "acento": ACENTO, "azul": AZUL, "gris": GRIS, "blanco": (255, 255, 255)}

PISO_Y = 1500              # base de los pies del personaje
POP = 0.22                 # segundos de la animación de entrada


def _font(sz, peso="Black"):
    f = ImageFont.truetype(str(FONT), sz)
    try:
        f.set_variation_by_name(peso)
    except Exception:
        pass
    return f


def _quitar_fondo(img):
    """Vuelve transparente el fondo claro conectado al borde (relleno por inundación desde varios puntos del borde)."""
    rgb = img.convert("RGB")
    marca = (255, 0, 255)
    w, h = rgb.size
    semillas = [(x, y) for x in range(0, w, max(w // 12, 1)) for y in (0, h - 1)] + \
               [(x, y) for y in range(0, h, max(h // 12, 1)) for x in (0, w - 1)]
    for s in semillas:
        r, g, b = rgb.getpixel(s)
        # PIL compara la SUMA de diferencias de R, G y B: 60 tolera fondos casi blancos o gris muy claro
        if min(r, g, b) > 215 and rgb.getpixel(s) != marca:
            ImageDraw.floodfill(rgb, s, marca, thresh=60)
    out = img.convert("RGBA")
    px_o, px_r = out.load(), rgb.load()
    for y in range(h):
        for x in range(w):
            if px_r[x, y] == marca:
                px_o[x, y] = (0, 0, 0, 0)
    return out


_cache_poses = {}


def _tarjeta_pendiente(nombre):
    """Silueta gris con el nombre de la pose que falta: permite revisar ritmo y composición antes de tener la pose."""
    im = Image.new("RGBA", (420, 760), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((130, 20, 290, 180), fill=(225, 222, 216, 255))
    d.rounded_rectangle((90, 190, 330, 740), radius=90, fill=(225, 222, 216, 255))
    d.multiline_text((210, 470), "pose\npendiente\n" + nombre.split("/")[-1], font=_font(30, "Bold"),
                     fill=(130, 125, 118), anchor="mm", align="center", spacing=6)
    return im


def cargar_pose(nombre, base):
    """nombre = "observadora/02_pensativa" (biblioteca) o ruta relativa a la carpeta del video ("assets/x.png")."""
    if nombre in _cache_poses:
        return _cache_poses[nombre]
    archivo = nombre if nombre.endswith(".png") else nombre + ".png"
    # Orden de búsqueda: carpeta del video → biblioteca definitiva → _provisional (recortes de nuestras hojas de
    # referencia mientras Gemini genera la definitiva). Así un video se re-renderiza solo con la pose buena cuando llega.
    for p in (base / nombre, POSES_DIR / archivo, POSES_DIR / "_provisional" / archivo):
        if p.exists():
            break
    else:
        print(f"  ⚠ pose pendiente: {nombre} (se dibuja una tarjeta en su lugar)")
        img = _tarjeta_pendiente(nombre)
        _cache_poses[nombre] = img
        return img
    if "_provisional" in p.parts:
        print(f"  · pose provisional: {nombre}")
    img = Image.open(p)
    if img.mode != "RGBA" or img.getextrema()[3][0] == 255:  # sin transparencia real: quitar el fondo blanco
        img = _quitar_fondo(img)
    img = img.crop(img.getbbox())
    _cache_poses[nombre] = img
    return img


# ---------- elementos del collage (cada uno se dibuja una sola vez como imagen RGBA) ----------

def _lienzo(w, h):
    return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


def el_globo(e):
    f = _font(e.get("tam", 46), "Bold")
    txt = e["texto"]
    d0 = ImageDraw.Draw(_lienzo(10, 10))
    bb = d0.multiline_textbbox((0, 0), txt, font=f, align="center", spacing=8)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + 80, th + 60
    im = _lienzo(pw + 12, ph + 70)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, pw, ph), radius=38, fill="white", outline=TINTA, width=6)
    izq = e.get("cola", "izq") == "izq"
    cx = 70 if izq else pw - 70
    tail = [(cx - 22, ph - 2), (cx + (-30 if izq else 30), ph + 58), (cx + 26, ph - 2)]
    d.polygon(tail, fill="white")
    d.line(tail[:2], fill=TINTA, width=6)
    d.line(tail[1:], fill=TINTA, width=6)
    d.multiline_text((6 + pw / 2, 6 + ph / 2), txt, font=f, fill=TINTA, anchor="mm", align="center", spacing=8)
    return im


def el_texto(e):
    f = _font(e.get("tam", 54), e.get("peso", "Black"))
    col = COLORES.get(e.get("color", "tinta"), TINTA)
    d0 = ImageDraw.Draw(_lienzo(10, 10))
    bb = d0.multiline_textbbox((0, 0), e["texto"], font=f, spacing=10)
    im = _lienzo(bb[2] - bb[0] + 40, bb[3] - bb[1] + 40)
    d = ImageDraw.Draw(im)
    if e.get("subrayar"):  # marcatextos debajo de la última línea
        d.rectangle((14, im.height - 40, im.width - 14, im.height - 22), fill=(255, 216, 74))
    d.multiline_text((20 - bb[0], 20 - bb[1]), e["texto"], font=f, fill=col, spacing=10)
    return im


def el_lista_item(texto, tam, color):
    return el_texto({"texto": "– " + texto, "tam": tam, "peso": "Bold", "color": color})


def el_chat(e):
    """Teléfono con mensajes. mensajes: [{"de": "yo"|"otro", "texto": "..."}], estado: "visto 23:41"."""
    pw, ph = 300, 540
    im = _lienzo(pw, ph)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, pw, ph), radius=44, fill=(40, 40, 52))
    d.rounded_rectangle((16, 44, pw - 16, ph - 44), radius=20, fill="white")
    d.rounded_rectangle((pw / 2 - 40, 18, pw / 2 + 40, 28), radius=5, fill=(70, 70, 84))
    y = 70
    f = _font(28, "Bold")
    for m in e.get("mensajes", []):
        yo = m.get("de", "yo") == "yo"
        bb = d.multiline_textbbox((0, 0), m["texto"], font=f, spacing=4)
        bw, bh = bb[2] - bb[0] + 32, bb[3] - bb[1] + 26
        x0 = pw - 30 - bw if yo else 30
        d.rounded_rectangle((x0, y, x0 + bw, y + bh), radius=18, fill=(214, 240, 207) if yo else (236, 236, 240))
        d.multiline_text((x0 + 16, y + 13 - bb[1]), m["texto"], font=f, fill=TINTA, spacing=4)
        y += bh + 14
    if e.get("estado"):
        d.text((pw - 32, y + 4), e["estado"], font=_font(24, "Bold"), fill=(150, 150, 160), anchor="ra")
    return im


def el_emoji(e):
    """Emoji a color como sticker (Noto Color Emoji solo se dibuja a 109 px; luego se escala)."""
    f = ImageFont.truetype(str(EMOJI_FONT), 109)
    im = _lienzo(160, 160)
    ImageDraw.Draw(im).text((80, 80), e["emoji"], font=f, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox())
    t = e.get("tam", 140)
    return im.resize((t, int(t * im.height / im.width)), Image.LANCZOS)


def el_sticker(e, base):
    p = base / e["imagen"] if (base / e["imagen"]).exists() else POSES_DIR / e["imagen"]
    im = Image.open(p).convert("RGBA")
    t = e.get("tam", 220)
    return im.resize((t, int(t * im.height / im.width)), Image.LANCZOS)


def construir_elementos(escenas, base):
    """Devuelve una lista plana de sprites: dict(img, cx, cy, en, hasta, tipo, de/a para flechas)."""
    sprites = []
    for i, sc in enumerate(escenas):
        fin = sc["_fin"]
        for e in sc.get("elementos", []):
            en = float(e.get("en", sc["inicio"]))
            hasta = float(e.get("hasta", fin))
            t = e["tipo"]
            if t == "flecha":
                sprites.append(dict(tipo="flecha", de=e["de"], a=e["a"], en=en, hasta=hasta,
                                    color=COLORES.get(e.get("color", "acento"), ACENTO)))
                continue
            if t == "lista":
                tam, col, paso = e.get("tam", 56), COLORES.get(e.get("color", "tinta"), TINTA), e.get("paso", 0.7)
                for k, it in enumerate(e["items"]):
                    img = el_lista_item(it, tam, col)
                    # en listas, x/y es la esquina superior izquierda del primer renglón
                    sprites.append(dict(tipo="img", img=img, cx=e["x"] + img.width / 2,
                                        cy=e["y"] + k * int(tam * 1.85) + img.height / 2,
                                        en=float(e.get("tiempos", [None] * 99)[k] or en + k * paso), hasta=hasta,
                                        texto=True))
                continue
            img = {"globo": el_globo, "texto": el_texto, "chat": el_chat, "emoji": el_emoji}.get(t)
            img = img(e) if img else el_sticker(e, base)
            sprites.append(dict(tipo="img", img=img, cx=e["x"], cy=e["y"], en=en, hasta=hasta, texto=t in ("texto", "globo")))
    return sprites


def _escala_pop(dt):
    """0 → 1.08 → 1 en POP segundos; devuelve (escala, alfa)."""
    if dt >= POP:
        return 1.0, 255
    k = dt / POP
    s = 0.6 + 0.48 * math.sin(k * math.pi / 2) if k < 0.7 else 1.08 - 0.08 * (k - 0.7) / 0.3
    return s, int(255 * min(1, k * 2.5))


# "vida" del personaje (v2): micro-movimientos hechos por código sobre la pose fija, para que no parezca foto.
# Amplitudes chicas a propósito: se deben sentir, no notar. Periodos distintos y sin múltiplo común para que
# el movimiento no se vea en bucle. Apagado por defecto (decisión del fundador); se activa con "vida": true.
RESPIRA_T, RESPIRA_A = 3.4, 0.010      # periodo (s) y estiramiento vertical de la respiración
VAIVEN_T, VAIVEN_GRADOS = 5.3, 0.7     # balanceo lento alrededor de los pies
HABLA_PX, HABLA_DUR = 3, 0.34          # pequeño "asentir" al inicio de cada palabra dicha


def _pulsos_habla(words, n):
    """Por cuadro, 0..1: un pulso suave al inicio de cada palabra (usa los tiempos de whisper ya desplazados)."""
    env = [0.0] * n
    for w in words or []:
        f0 = int(w["s"] * FPS)
        for f in range(f0, min(n, f0 + int(HABLA_DUR * FPS) + 1)):
            k = (f / FPS - w["s"]) / HABLA_DUR
            if 0 <= k <= 1:
                env[f] = max(env[f], math.sin(k * math.pi))
    return env


def _pose_animada(img, cx, piso, s, t, fase, habla):
    """Transforma la pose con una sola afín (escala, respiración, vaivén, asentir) anclada en los pies.

    Va con precisión de subpíxel y filtro bicúbico: redondear a píxeles enteros en cada cuadro produce
    un temblor visible en zooms lentos. Devuelve (imagen RGBA, x, y) para pegar en el cuadro."""
    w, h = img.size
    r = math.sin(2 * math.pi * t / RESPIRA_T + fase)
    sy = s * (1 + RESPIRA_A * r + 0.004 * habla)
    sx = s * (1 - 0.35 * RESPIRA_A * r)          # al estirarse se angosta un poco (conserva el volumen)
    ang = math.radians(VAIVEN_GRADOS * math.sin(2 * math.pi * t / VAIVEN_T + 1.7 * fase))
    ax, ay = cx, piso - HABLA_PX * habla        # el ancla (pies) sube apenas al asentir
    bw, bh = int(w * sx * 1.08) + 8, int(h * sy * 1.02) + 16
    x0, y0 = math.floor(ax - bw / 2), math.floor(ay - bh + 12)
    ox, oy = x0 - ax, y0 - ay
    co, si = math.cos(ang), math.sin(ang)
    a, b, d, e = co / sx, si / sx, -si / sy, co / sy   # inversa de (rotación · escala): salida → pose
    data = (a, b, a * ox + b * oy + w / 2, d, e, d * ox + e * oy + h)
    # premultiplicado para que el bicúbico no deje un halo oscuro/blanco en el borde transparente
    im = img.convert("RGBa").transform((bw, bh), Image.AFFINE, data, Image.BICUBIC).convert("RGBA")
    return im, x0, y0


def revisar_zonas(sprites, capas):
    """Avisa si algo cae donde la app pone botones (derecha) o nombre/descripción (abajo),
    o si un texto/lista tapa a un personaje que está en pantalla al mismo tiempo."""
    avisos = []
    for s in sprites:
        if s["tipo"] != "img":
            continue
        x0, x1 = s["cx"] - s["img"].width / 2, s["cx"] + s["img"].width / 2
        y0, y1 = s["cy"] - s["img"].height / 2, s["cy"] + s["img"].height / 2
        if x1 > 940 and y1 > 820 and y0 < 1590:
            avisos.append(f"elemento en t={s['en']:.1f}s toca los botones laterales (x hasta {x1:.0f})")
        if y1 > 1590:
            avisos.append(f"elemento en t={s['en']:.1f}s baja a la zona de la descripción (y hasta {y1:.0f})")
        if y0 < 640:
            avisos.append(f"elemento en t={s['en']:.1f}s sube a la zona de título/subtítulos (y desde {y0:.0f})")
        for c in capas:
            if not (c["en"] < s["hasta"] and s["en"] < c["hasta"]):
                continue
            # caja del personaje, un poco recortada (los bordes de la pose suelen ser aire)
            cx0, cx1 = c["cx"] - c["img"].width * 0.42, c["cx"] + c["img"].width * 0.42
            cy0, cy1 = c["piso"] - c["img"].height * 0.95, c["piso"]
            ix = max(0, min(x1, cx1) - max(x0, cx0))
            iy = max(0, min(y1, cy1) - max(y0, cy0))
            if s.get("texto") and ix * iy > 0.25 * (x1 - x0) * (y1 - y0):
                avisos.append(f"texto en t={s['en']:.1f}s tapa al personaje")
    for a in avisos:
        print("  ⚠", a)
    return avisos


def render(base, cfg, dur, out, words=None):
    """Dibuja el video mudo del collage en `out` (MP4 1080×1920, 30 fps).

    `words` (tiempos de whisper) solo se usa para el pequeño "asentir" del personaje al hablar."""
    escenas = sorted(cfg["escenas"], key=lambda s: s["inicio"])
    for i, sc in enumerate(escenas):
        sc["_fin"] = escenas[i + 1]["inicio"] if i + 1 < len(escenas) else dur
    sprites = construir_elementos(escenas, base)

    # poses: una por escena (o dos, p. ej. pareja en imágenes separadas)
    capas = []
    for sc in escenas:
        # una pose con sus opciones en la escena, o varias en "poses" (p. ej. pareja en imágenes separadas)
        una = {k: sc[k] for k in ("pose", "x", "lado", "alto", "espejo", "piso") if k in sc}
        poses = sc.get("poses") or ([una] if sc.get("pose") else [])
        for p in poses:
            img = cargar_pose(p["pose"], base)
            alto = p.get("alto", sc.get("alto", 820))
            img = img.resize((int(img.width * alto / img.height), alto), Image.LANCZOS)
            if p.get("espejo"):
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            x = p.get("x", {"izq": 300, "der": 780}.get(p.get("lado", sc.get("lado", "centro")), 540))
            capas.append(dict(img=img, cx=x, piso=p.get("piso", PISO_Y), en=sc["inicio"], hasta=sc["_fin"],
                              zoom=sc.get("zoom", 0.04)))
    revisar_zonas(sprites, capas)
    vida = cfg.get("vida", False)  # decidido por el fundador: poses fijas; "vida": true lo reactiva
    habla = _pulsos_habla(words, int(math.ceil(dur * FPS)) + 1) if vida else None

    fondo = Image.new("RGB", (W, H), tuple(cfg.get("fondo", FONDO)))
    # sombra suave del "piso" para que el personaje no flote
    sombra = _lienzo(520, 60)
    ImageDraw.Draw(sombra).ellipse((0, 0, 520, 60), fill=(0, 0, 0, 22))

    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                             "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    try:
        for n in range(int(math.ceil(dur * FPS))):
            t = n / FPS
            fr = fondo.copy()
            for i, c in enumerate(capas):
                if not (c["en"] <= t < c["hasta"]):
                    continue
                dt = t - c["en"]
                s, a = _escala_pop(dt)
                s = min(s, 1.0) * (1 + c["zoom"] * dt / max(c["hasta"] - c["en"], 0.1))  # zoom lento de toda la escena
                fr.paste(sombra, (int(c["cx"] - 260), c["piso"] - 30), sombra)
                if vida:
                    # fase distinta por capa: en escenas de pareja no respiran sincronizados
                    im, x0, y0 = _pose_animada(c["img"], c["cx"], c["piso"], s, t, i * 1.3, habla[n])
                else:
                    im = c["img"].resize((max(1, int(c["img"].width * s)), max(1, int(c["img"].height * s))), Image.BILINEAR)
                    x0, y0 = int(c["cx"] - im.width / 2), int(c["piso"] - im.height)
                if a < 255:
                    im = im.copy()
                    im.putalpha(im.getchannel("A").point(lambda v, a=a: v * a // 255))
                fr.paste(im, (x0, y0), im)
            d = None
            for sp in sprites:
                if not (sp["en"] <= t < sp["hasta"]):
                    continue
                dt = t - sp["en"]
                if sp["tipo"] == "flecha":
                    # la flecha se "dibuja" de origen a punta
                    d = d or ImageDraw.Draw(fr)
                    k = min(dt / POP, 1)
                    (x1, y1), (x2, y2) = sp["de"], sp["a"]
                    xe, ye = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k
                    d.line((x1, y1, xe, ye), fill=sp["color"], width=16)
                    if k >= 1:
                        ang = math.atan2(y2 - y1, x2 - x1)
                        for g in (0.55, -0.55):
                            d.line((x2, y2, x2 - 64 * math.cos(ang + g), y2 - 64 * math.sin(ang + g)), fill=sp["color"], width=16)
                    continue
                s, a = _escala_pop(dt)
                im = sp["img"]
                if s != 1.0 or a < 255:
                    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
                    if a < 255:
                        im.putalpha(im.getchannel("A").point(lambda v, a=a: v * a // 255))
                fr.paste(im, (int(sp["cx"] - im.width / 2), int(sp["cy"] - im.height / 2)), im)
            proc.stdin.write(fr.tobytes())
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode:
        raise RuntimeError("ffmpeg falló al codificar el collage")


def construir_ass(cfg, words, dur, out, ts, ass_color):
    """Título fijo (tema), línea "(manual para…)" opcional, gancho de apertura y subtítulos karaoke suaves."""
    hl = {k.lower() for k in cfg.get("resaltar", [])}
    tinta, acento = ass_color("#1D1D2B"), ass_color("#D9480F")
    amarillo, crema = ass_color("#FFD84A"), ass_color("#FCFAF6")
    gancho_hasta = float(cfg.get("gancho_hasta", 3.0))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Titulo,Nunito,84,&H00FFFFFF,&H00000000,{tinta},&H00000000,-1,0,0,0,100,100,0,0,3,20,0,8,60,60,236,1
Style: Manual,Nunito,40,{ass_color("#786E64")},&H00000000,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,90,90,392,1
Style: Gancho,Nunito,76,{tinta},&H00000000,{amarillo},&H00000000,-1,0,0,0,100,100,0,0,3,18,0,8,90,90,460,1
Style: Sub,Nunito,64,{tinta},&H00000000,{crema},&H00000000,-1,0,0,0,100,100,0,0,1,5,0,8,100,100,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    if cfg.get("titulo"):
        ev.append(f"Dialogue: 1,{ts(0)},{ts(dur)},Titulo,,0,0,0,,{cfg['titulo'].upper()}")
    if cfg.get("manual"):
        ev.append(f"Dialogue: 1,{ts(0)},{ts(dur)},Manual,,0,0,0,,{cfg['manual']}")
    if cfg.get("gancho"):
        # entra con un pequeño "pop" y se queda hasta que termina la pregunta hablada
        ev.append(f"Dialogue: 3,{ts(0)},{ts(gancho_hasta)},Gancho,,0,0,0,,"
                  f"{{\\fscx85\\fscy85\\t(0,140,\\fscx100\\fscy100)}}{cfg['gancho'].upper()}")
    # subtítulos: bloques de hasta 3 palabras; la palabra que se dice va plena y las demás tenues (karaoke suave).
    # Mientras está el gancho no hay subtítulos: el gancho ES la frase hablada.
    ws = [w for w in words if w["s"] >= gancho_hasta - 0.05] if cfg.get("gancho") else words
    chunks, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w["w"][-1:] in ".,?!:;":
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    for i, c in enumerate(chunks):
        c_end = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else c[-1]["e"] + 0.4
        c_end = min(c_end, c[-1]["e"] + 0.6)
        for j, w in enumerate(c):
            we = c[j + 1]["s"] if j + 1 < len(c) else c_end
            partes = []
            for k, w2 in enumerate(c):
                limpio = w2["w"].strip(".,?!¿¡:;\"").lower()
                col = acento if limpio in hl else tinta
                alfa = "&H00&" if k == j else "&H99&"
                partes.append("{\\c" + col + "\\alpha" + alfa + "}" + w2["w"].strip(".,;:").upper())
            ev.append(f"Dialogue: 2,{ts(w['s'])},{ts(we)},Sub,,0,0,0,,{' '.join(partes)}")
    out.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")
