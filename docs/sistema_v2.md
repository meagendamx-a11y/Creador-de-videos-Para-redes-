# Sistema de contenido v2 (desde el 11-dic-2026)

Este es el manual de cómo hacemos los videos en la **versión 2**:
- **Qué cambió respecto a la v1:** `docs/versiones.md`.
- **Evidencia:** `investigacion/11_cuentas_constantes_dic2026.md` y los informes 08–10.
- **Reglas:** `docs/reglas_contenido.md` sigue mandando en ética, crisis y transparencia.

> Es un sistema **en prueba**. Lo validamos con 10–15 videos (sección 9), analizamos los datos y sacamos la v3.

---

## 1. En una frase
**La Observadora** explica un tema de la vida diaria en un collage claro (stickers, flechas, globos, listas). La voz arranca en el segundo 0 con una frase que te nombra, el tono es cálido con un toque de humor, y cada dato va firmado por un psicólogo real.

## 2. Formatos (mitad y mitad)
| Formato | Duración | Para qué | Cuántos en el piloto |
|---|---|---|---|
| **Largo** | 55–75 s · ~150–180 palabras | Explicar con profundidad, rendir en el buscador y lograr que se guarde y se comparta | 50% |
| **Corto de prueba** | 20–30 s · ~50–75 palabras | Probar ganchos y temas antes de hacer el largo (en Instagram, como Trial Reel) | 50% |

Si un corto rinde bien en retención a 3 s o en compartidos, su tema pasa a la versión larga.

## 3. Personajes
- **La Observadora es la protagonista.**
  - Es femenina, pero un poco más neutra que en la v1: bob al mentón con fleco corto, suéter liso color avena, sin pestañas marcadas ni rubor.
  - Se eligió porque el público de salud mental es mayoritariamente femenino, según el fundador; **hay que confirmarlo con las estadísticas** cuando publiquemos.
- **El Observador** aparece en las escenas de pareja o cuando el tema lo pide.
- **Rasgos que no cambian:**
  - mismo cuerpo, línea y cara (dos ojos de punto separados, sin nariz);
  - **nunca se unen los ojos con una línea**.
- **Biblioteca de poses:** `personaje/biblioteca_poses/`. Se generan **una sola vez** con Gemini y se reutilizan; no se piden imágenes nuevas en cada video.

## 4. Diseño de pantalla (1080×1920)
| Zona | Coordenada | Qué va |
|---|---|---|
| Barra de la app | y < 190 | Nada |
| **Título fijo** | y ≈ 236–360 | El tema en caja oscura (`#1D1D2B`, letra blanca, Nunito 84): "APEGO EVITATIVO" |
| Línea "manual" (opcional) | y ≈ 392 | "(manual para quien…)", en gris y pequeña. Solo cuando suene natural |
| **Gancho / subtítulos** | y ≈ 460–620 | 0–3 s: la pregunta gancho en caja amarilla (`#FFD84A`, Nunito 76). Después: los subtítulos |
| **Escenario** | y ≈ 640–1560 | La Observadora (piso en y=1500) y los elementos del collage |
| Botones laterales | x > 940 entre y 820–1590 | Ningún elemento |
| Nombre y descripción | y > 1590 | Nada |

**Subtítulos elegidos** (con base en las referencias del informe 11):
- Van **arriba, debajo del título**, como en Salcedo y wise.ish: el ojo empieza arriba y la parte de abajo la tapa la app.
- Son **pequeños**: Nunito 64, 1–3 palabras.
- **Karaoke suave:** la palabra que se dice va en tinta oscura plena y las demás tenues. Las palabras clave van en naranja acento (`#D9480F`).
- No llevan caja; un contorno crema los separa del collage.

**Colores del collage:**

| Uso | Color |
|---|---|
| Fondo | crema `#FCFAF6` |
| Tinta | `#1D1D2B` |
| Acento (flechas, palabras clave) | `#D9480F` |
| Marcatextos | `#FFD84A` |
| Azul de la marca | `#3F7FB5` |

## 5. Guion: fórmula v2

### Largo (≈65 s)
| Tiempo | Bloque | Ejemplo (apego evitativo) |
|---|---|---|
| 0–3 s | **Gancho**: una frase que te nombra, con la palabra clave dicha | "¿Por qué se aleja justo cuando todo va bien?" |
| 3–12 s | **Escena cotidiana concreta** | "Le escribes, ves 'visto 23:41' y empiezas a repasar qué hiciste." |
| 12–35 s | **Por qué**, con el concepto con nombre y la fuente revisada | "En apego evitativo, la cercanía puede encender una alarma; se le llama desactivación." |
| 35–50 s | **Paralelo memorable** (dos frases en paralelo, sin "no es esto, sino aquello") | "Tú te acercas para calmarte. Él se aleja para lo mismo." |
| 50–62 s | **Validación y una acción pequeña** | "Pregunta con calma cuándo retoman la plática." |
| 62–65 s | **Cierre en bucle**: regresa a la frase del inicio | "Por eso se aleja justo cuando todo va bien." |

### Corto (20–30 s)
Gancho → una idea con su concepto → una acción → cierre. Es la plantilla v1, pero con la voz desde el segundo 0.

### Tipos de gancho (se rotan y se comparan)
1. **"¿Por qué…?"**: "¿Por qué explotas con quien más quieres?"
2. **"Las personas que…"**: "Las personas que se callan cuando algo les duele…"
3. **Situación en segunda persona**: "Si le escribiste y te dejó en visto…"
4. **Contraste**: "Si de verdad te ama, su mayor miedo es otro."

### Tono
- Cálido, con **1 o 2 guiños de humor** por video. Nunca burla del malestar.
- Los temas de crisis van sin humor y con la Línea de la Vida.

## 6. Guion visual (lo que Claude entrega con cada guion)
Una tabla que el fundador aprueba junto con el texto:

| Seg. | Pose | Elementos en pantalla |
|---|---|---|
| 0.0 | observadora/03_telefono | 📱 chat "¿estás bien?" · visto 23:41 |
| 3.5 | observadora/06_preocupada | globo "¿hice algo mal?" |
| … | … | … |

Esa tabla se convierte en `edicion.json` en modo collage (sección 7).

## 7. Producción técnica
Comando: `python3 produccion/editar.py contenido/<carpeta>/edicion.json` (el código del modo collage está en `produccion/collage.py`).

```json
{
  "modo": "collage",
  "voz": "assets/voz.mp3",
  "musica": "../../audio/musica/calm_piano_drift.mp3",
  "volumen_musica_db": -18,
  "titulo": "Apego evitativo",
  "manual": "(manual para quien siempre espera el mensaje)",
  "gancho": "¿Por qué se aleja justo cuando todo va bien?",
  "gancho_hasta": 3.0,
  "resaltar": ["alarma", "desactivación"],
  "escenas": [
    {"inicio": 0, "pose": "observadora/03_telefono", "lado": "izq", "elementos": [
      {"tipo": "chat", "mensajes": [{"de": "yo", "texto": "¿estás bien?"}], "estado": "visto 23:41", "x": 760, "y": 1000, "en": 0.8}
    ]},
    {"inicio": 3.5, "pose": "observadora/06_preocupada", "elementos": [
      {"tipo": "globo", "texto": "¿hice algo\nmal?", "x": 300, "y": 760, "en": 3.8},
      {"tipo": "flecha", "de": [700, 900], "a": [600, 1000], "en": 5.0},
      {"tipo": "lista", "items": ["se acerca", "se asusta", "se aleja"], "x": 80, "y": 760, "en": 8, "paso": 0.7},
      {"tipo": "texto", "texto": "su alarma\nse encendió", "color": "acento", "x": 760, "y": 900, "en": 12},
      {"tipo": "emoji", "emoji": "💔", "tam": 140, "x": 800, "y": 760, "en": 14}
    ]}
  ]
}
```

**Escenas**
- Cada escena puede llevar `pose`, `lado` (`izq`, `centro` o `der`), `x`, `alto` (alto en px, 820 por defecto), `espejo` y `zoom` (0.04 por defecto).
- **Movimiento del personaje ("vida"), activo por defecto.** Se hace con código sobre la pose fija:
  - respiración: estiramiento vertical de 1%, cada 3.4 s;
  - vaivén: ±0.7°, cada 5.3 s;
  - un "asentir" de 3 px al inicio de cada palabra.

  Va con precisión de subpíxel para que no tiemble. Se apaga con `"vida": false`. Ajustes en las constantes `RESPIRA_*`, `VAIVEN_*` y `HABLA_*` de `produccion/collage.py`.
- Para dos personajes en la misma escena se usa `"poses": [...]`.
- **No usar `espejo`** si la pose trae texto o símbolos, porque saldrían al revés.

**Elementos**
- Tipos: `globo`, `texto` (con `color` y `subrayar` opcionales), `lista`, `flecha`, `chat`, `emoji` y `sticker` (cualquier imagen).
- `en` es el segundo en que aparece; `hasta` es opcional.

**Avisos automáticos:** al renderizar, el editor avisa si un elemento:
- toca los botones laterales;
- baja a la zona de la descripción;
- sube a la zona del título;
- o si un texto tapa al personaje.

**Otros detalles**
- `pausa_inicial` vale 0 en modo collage: la voz arranca en el cuadro 0.
- Los videos v1 (modo `clips`) siguen saliendo idénticos; se probó re-renderizando el 015 cuadro por cuadro.

## 8. Publicación
- **Primera línea de la descripción:** el gancho con la palabra clave.
- **Hashtags:** 3–5 específicos. Sirven como etiqueta y no hacen crecer el video. Fuentes:
  - Instagram limita a 5 desde dic-2025 y Mosseri dice que no dan alcance; Metricool encontró -31.7%.
  - TikTok: +4 a +11%, solo correlación (Buffer, Metricool, SocialCrawl).
  - YouTube: muestra 3 arriba del título.
  - Detalle en `investigacion/10_buenas_practicas_medios_2026.md`.
- **La palanca real:** decir la palabra clave en los primeros 3 s, escribirla en el título o gancho y ponerla en la primera línea de la descripción.
- **Portada:** el primer cuadro del video (título, gancho y pose) ya funciona como portada.
- Siguen igual la nota de transparencia y la firma del psicólogo en la descripción (`reglas_contenido.md` §4).

## 9. Piloto v2 (10–15 videos)
- **Mezcla:** mitad largos y mitad cortos. Los temas se toman de los informes 08 y 11, de los que más se buscan: apego, sobrepensar, callarse cuando algo duele, madurar muy rápido, explotar con quien más quieres y para qué sirve un psicólogo.
- **Qué comparamos:**
  - tipo de gancho (4 tipos);
  - largo frente a corto;
  - con y sin la línea "manual";
  - temas de pareja frente a temas personales.
- **Métricas** de cada video, a las 48 h y a los 7 días, anotadas en `contenido/metricas_v2.md`:
  - vistas;
  - retención a 3 s;
  - % de reproducción completa;
  - (guardados + compartidos) por cada 1000 vistas, con meta ≥ 20;
  - seguidores ganados por cada 1000 vistas;
  - **género y edad de la audiencia**, para confirmar el público femenino.
- **Cierre del piloto:** se analizan los datos, se decide qué se queda y qué se cambia, y se escribe la **v3** en `docs/versiones.md`.

### 9.1 Primera prueba: remakes de Shorts v1 con el mismo audio (desde el 11-dic-2026)
- **Qué es:** se toman los 3 Shorts v1 con más vistas (014, 013 y 009) y se rehacen en collage v2 **con el mismo audio**. Las carpetas son `contenido/v2_r014_…`, `v2_r013_…` y `v2_r009_…`.
- **Por qué con el mismo audio:** así solo cambia el formato (fondo claro, collage, caja del gancho, subtítulos arriba, voz desde el cuadro 0). Si el remake rinde más, sabemos que fue por el formato y no por el guion.
- **Cómo se publica:**
  - como Short nuevo, sin borrar el original;
  - a una hora parecida a la del original;
  - con la palabra clave al inicio del título.
- **Qué se compara** con el original, a las 48 h y a los 7 días:
  - vistas;
  - **% de vistas frente a deslizados** (Studio → Analytics del Short), que mide el primer cuadro;
  - % visto promedio;
  - guardados y compartidos.
- **Qué falta para publicarlos:** las poses de Gemini. Mientras tanto, los videos usan recortes provisionales (`personaje/biblioteca_poses/_provisional/`) y tarjetas grises para las poses pendientes.
- **Después:** los videos largos (55–75 s) con guiones nuevos son la segunda parte del piloto. Estos remakes son cortos porque el audio original es corto.

## 10. Riesgos y cómo los cuidamos
| Riesgo | Mitigación |
|---|---|
| YouTube no monetiza contenido repetitivo hecho con plantilla | Guion propio y distinto en cada video, voz humana, composición y elementos diferentes en cada escena, y variedad de temas |
| Que Gemini dibuje distinto a La Observadora entre poses | Se generan todas las poses en una misma sesión con la ficha y la referencia; las que no cumplan los rasgos se descartan |
| Que el humor trivialice temas delicados | Sin humor en crisis, duelo, autolesión ni abuso; el psicólogo revisa |
| Que la plantilla se vea monótona | Rotar los tipos de elemento y probar variantes en el piloto |
