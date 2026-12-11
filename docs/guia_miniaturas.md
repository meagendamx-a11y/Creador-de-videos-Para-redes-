# Guía de miniaturas y portadas

Cada video guarda sus imágenes en `contenido/NNN_tema/publicacion/`:

| Archivo | Medida | Dónde se usa |
|---|---|---|
| `miniatura_youtube_1280x720.png` | 1280 × 720 | Miniatura de YouTube (video normal, o Short si YouTube permite subirla) |
| `portada_vertical_1080x1920.png` | 1080 × 1920 | Portada del Reel (Instagram) y de TikTok; también sirve para Shorts |

## Estilo (plantilla validada en la investigación, informe 02)
- Un fotograma del propio video, con **una sola emoción clara** del personaje y el objeto que cuenta el tema.
- **2 a 5 palabras en MAYÚSCULAS**, en cajas redondeadas que se alternan: negra `#1D1D2B` con texto blanco y amarilla `#FFD84A` con texto negro.
- Tipografía **Nunito Black** (`produccion/fuentes/Nunito.ttf`).
- El texto **no tapa la cara** del personaje.
- Sin emojis dentro de la imagen, porque la tipografía no los dibuja.

## Zonas seguras
- **Portada vertical:** todo lo importante va entre **y = 240 y y = 1680 px**, que es el recorte 3:4 que muestran las cuadrículas de perfil de Instagram y TikTok.
- **Miniatura horizontal:** el personaje va a un lado y el texto al otro. Si la escena es vertical, se rellena con la misma escena desenfocada.

## Estado
| Video | Miniatura YouTube | Portada vertical |
|---|---|---|
| 001 | ✅ | ✅ |
| 002 | ⏳ | ⏳ |
| 003 | ⏳ | ⏳ |
| 004 | ✅ | ✅ |
| 005 | ✅ | ✅ |
| 006 | ✅ | ✅ |
| 011 | ✅ | ✅ |
| 012 | — | ✅ |
| 013 | — | ✅ |
| v2_r014, v2_r013, v2_r009 | — (Shorts) | ✅ con `produccion/portada_v2.py` |
| 008 | — | ✅ |
| 009 | — | ✅ |
| 010 | — | ✅ |
