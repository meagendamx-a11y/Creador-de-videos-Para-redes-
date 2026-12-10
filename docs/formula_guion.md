# Fórmula de guion (v1 · diciembre de 2026)

Basada en `investigacion/09_ganchos_y_formatos_ig.md`. Complementa `reglas_contenido.md`, que sigue mandando: ficción, sin diagnósticos y protocolo de crisis.

## Plantilla (20–30 s)
| Bloque | Duración | Qué hace | Ejemplo |
|---|---|---|---|
| **1. Gancho** | 0–3 s | Nombra a la persona o su dolor en la **primera sílaba**. Usa la palabra que la gente busca | "¿Por qué la persona con apego evitativo no te busca?" |
| **2. Validación** | 3–6 s | Quita la culpa o normaliza. Sin diagnosticar | "No es que no le importes." |
| **3. Explicación** | 6–15 s | Una sola idea con base, dicha en simple, de preferencia con una metáfora visual | "Para su sistema nervioso, la cercanía se siente como peligro…" |
| **4. Acción** | 15–24 s | Una cosa concreta que se pueda hacer hoy | "Dale espacio con hora de regreso." |
| **5. Remate** | últimos 2–3 s | Cierra el círculo del gancho o invita a enviarlo con un motivo | "Envíaselo a quien siempre se aleja." |

## Reglas del gancho
- La voz empieza en el cuadro 0. El texto de la portada ya aparece en el primer cuadro.
- El clip ya trae movimiento en el primer cuadro (pedirlo en el prompt de Gemini: "action starts at frame 0").
- Máximo 12 palabras.
- Fórmulas preferidas:
  - "Las personas que…"
  - "¿Por qué [situación de todos los días]?"
  - Un contraste: "Con X eres así. Con Y, asá. ¿Por qué?"
  - Un número con promesa: "3 cosas…"
  - POV con humor
- Prohibido: promesas falsas, alarmismo ("el síntoma más peligroso…" sin sustento) y "si no me sigues, no me vuelves a ver".

## Ritmo visual (prompt de Gemini)
- Un cambio visible cada 1.5–2 s dentro de la toma: un gesto, un ícono o un cambio de luz.
- Al menos una **metáfora visual** por video (un jardinero, un candado, una tormenta, un tigre).
- Al editar, poner 1–3 **palabras clave gigantes** en los momentos fuertes.

## Publicación
- Primera línea de la descripción: la misma pregunta del gancho, con la palabra que se busca.
- Máximo 5 hashtags: 3–4 específicos del tema y 1 general (#psicologia).
- Para el comentario fijado, una pregunta que se conteste con una palabra o una historia corta.
- Portada: promesa honesta en 2–5 palabras y un fotograma del momento más expresivo.

## Subtítulos y zonas seguras (1080×1920)
- Los subtítulos son obligatorios. Mucha gente ve sin sonido, o con sonido pero leyendo a la vez.
- Zonas que tapa la interfaz de Instagram y TikTok:
  - Barra superior: y < 190.
  - Botones laterales: x > 940 entre y 820 y 1590.
  - Usuario y descripción: y > 1590.
- El editor ya lo respeta:
  - Títulos desde y=190.
  - Subtítulos con base en y≈1450 (`subs_margen` 470) y 170 px por lado (`subs_lados`), así que nunca pasan de x=910.
  - Si una línea no cabe, se parte en dos.
- Antes de entregar, revisar un fotograma con la línea más larga contra estas zonas.

## Ganchos "¿Por qué…?" (tendencia observada)
- "¿Por qué huyes justo cuando la relación va bien?"
- "¿Por qué te alejas justo cuando más te quieren?"
- "¿Por qué desconfías aunque no te hayan dado motivos?"
- "¿Por qué la persona con apego evitativo no te busca?"
- "¿Por qué con extraños eres amable y con tu pareja explotas?"
