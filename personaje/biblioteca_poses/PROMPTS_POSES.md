# Prompts de Gemini para la biblioteca de poses (v2)

## Cómo generarlas
1. Abre **una sola conversación** de Gemini para todas las poses; así se mantiene la consistencia.
2. Adjunta **las dos referencias**:
   - `personaje/observer/referencia_gemini_observadora.jpg`
   - `personaje/observer/referencia_gemini_conceptos_observer.jpg`
3. Pega primero la **ficha** (sección 1) y luego, una por una, las líneas de pose (secciones 2 y 3): **una imagen por pose**.
4. Descárgalas y pásamelas. Yo reviso cada una contra los rasgos canónicos y las guardo con su nombre en `observadora/`, `observador/` o `pareja/`.

## ▶ Lote 1: primero estas 12 (las necesitan los 3 remakes)
Las poses provisionales son recortes de unos 200 px y se ven borrosas en el video. Estas 12 las reemplazan y además dejan las escenas como se diseñaron (pareja discutiendo, abrazo, acostada…):

- **La Observadora:**
  - 02 pensativa
  - 04 escribiendo
  - 05 ajá
  - 06 preocupada
  - 10 respira
  - 11 explica
  - 18 acostada
  - 19 lupa
  - 20 sentada en banco
- **El Observador:** 24 brazos cruzados.
- **Pareja:**
  - 27 abrazo
  - 28 discuten

Pide cada imagen **lo más grande posible** (vertical, al menos 1024 px de alto). Si Gemini la entrega pequeña, se vuelve a pedir.

**Se descarta la imagen si:**
- los ojos están unidos por una línea, o hay nariz o pestañas marcadas;
- cambian las proporciones o el grosor de línea;
- el fondo no es blanco liso, o trae sombra fuerte, texto o marco.

---

## 1. Ficha (pégala al inicio)
```
CHARACTER SHEET — "La Observadora" (v2, keep EXACTLY consistent across all images):
- Same body, line and face style as "The Observer" in the attached references: soft rounded humanoid, round head SEPARATE from a soft pear-shaped body, warm white skin (#FBF8F3), subtle cool-grey shading (#D9D4CC), thin soft charcoal outline (#4A4A5C).
- Face: two small SEPARATE dot eyes, short expressive eyebrows, tiny mouth. No nose. No eyelashes, no blush, no makeup. NEVER connect the eyes with a line.
- Feminine but neutral: simple chin-length bob with short soft bangs (dark grey-brown #5B5052), plain loose crew-neck sweater in oatmeal (#E9DFCF), legs the same warm white as the body, no shoes.
- Style: clean hand-drawn 2D illustration, flat soft shading, calm and kind.
- Output rules for EVERY image: ONE single full-body pose, centered, PURE WHITE background (#FFFFFF), generous empty margin around the character, NO text, NO frame, NO border, NO floor or cast shadow, NO extra objects unless the pose names one.
- Avoid: 3D/Pixar render, anime, Ghibli, sepia tint, realistic hands, changing proportions.
```

## 2. Poses de La Observadora (20)
Pega cada línea después de la ficha: `Draw La Observadora: <pose>`.

| # | Archivo | Pose (texto para Gemini) |
|---|---|---|
| 01 | `observadora/01_neutral` | standing relaxed, facing the viewer, small gentle smile, arms at her sides |
| 02 | `observadora/02_pensativa` | standing, one hand on her chin, eyes looking up, thinking |
| 03 | `observadora/03_telefono` | standing, holding a smartphone with both hands, looking at the screen, slightly worried, waiting for a message |
| 04 | `observadora/04_escribiendo` | standing, writing in a small notebook with a pencil, focused |
| 05 | `observadora/05_aja` | standing, both arms raised, eyes wide, mouth open in a happy "aha!" discovery, two tiny sparkles near her head |
| 06 | `observadora/06_preocupada` | standing, both hands clasped near her chest, eyebrows raised in worry |
| 07 | `observadora/07_triste_rodillas` | sitting on the ground hugging her knees, head slightly down, sad |
| 08 | `observadora/08_cansada` | standing with slumped shoulders, arms hanging, tired half-closed eyes |
| 09 | `observadora/09_frustrada` | standing, fists down at her sides, frowning eyebrows, puffed cheeks, frustrated (not aggressive) |
| 10 | `observadora/10_respira` | standing, eyes closed, one hand on her chest, calm breathing, peaceful |
| 11 | `observadora/11_explica` | standing turned 3/4 to the right, one arm extended pointing to the right side, friendly explaining expression |
| 12 | `observadora/12_no_se` | standing, shrugging with both palms up, unsure small smile |
| 13 | `observadora/13_se_aleja` | walking away to the right, seen from behind at 3/4, head slightly down |
| 14 | `observadora/14_abrazo_propio` | standing, hugging herself gently, eyes closed, soft smile (self-care) |
| 15 | `observadora/15_llora` | standing, wiping a small tear with one hand, sad but calm |
| 16 | `observadora/16_rie` | standing, laughing with eyes closed, one hand near her mouth |
| 17 | `observadora/17_verguenza` | standing, covering her face with both hands, embarrassed |
| 18 | `observadora/18_acostada` | lying on her back, hands on her belly, eyes open looking up, thinking at night (no bed, just lying) |
| 19 | `observadora/19_lupa` | standing, looking through a big magnifying glass, curious (signature pose of the channel) |
| 20 | `observadora/20_sentada_banco` | sitting on a simple wooden stool, hands on her knees, listening attentively |

## 3. El Observador (6) y escenas de pareja (4)
Para El Observador, pega la ficha de `personaje/observer/PROMPTS_GEMINI.md` §0 y luego: `Draw The Observer: <pose>`.

| # | Archivo | Pose |
|---|---|---|
| 21 | `observador/01_neutral` | standing relaxed, facing the viewer, small gentle smile |
| 22 | `observador/02_pensativo` | standing, hand on chin, thinking |
| 23 | `observador/03_telefono` | standing, looking at a smartphone, neutral face |
| 24 | `observador/04_brazos_cruzados` | standing with arms crossed, looking slightly away, distant |
| 25 | `observador/05_se_aleja` | walking away to the left, seen from behind at 3/4 |
| 26 | `observador/06_explica` | standing turned 3/4 to the left, pointing to the left side, explaining |

Para las escenas de pareja, pega las **dos fichas** y luego: `Draw La Observadora and The Observer together: <escena>`.

| # | Archivo | Escena |
|---|---|---|
| 27 | `pareja/01_abrazo` | hugging warmly, both eyes closed, small smiles |
| 28 | `pareja/02_discuten` | facing each other a step apart, she gestures with open hands, he has arms crossed, both frustrated (not aggressive) |
| 29 | `pareja/03_ella_busca_el_se_aleja` | she reaches one hand toward him, he takes a step back looking away |
| 30 | `pareja/04_espalda_con_espalda` | standing back to back, both looking down, distant |
