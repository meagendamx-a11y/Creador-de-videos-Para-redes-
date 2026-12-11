# v2_r014_peleas_de_pareja · remake v2 del 014

| Campo | Valor |
|---|---|
| Original | `contenido/014_apego_en_discusion/` · vistas en YouTube al 11-dic: 1,403 (0:21, publicado el 9-dic) |
| Audio | El mismo del original (`../014_apego_en_discusion/assets/voz.mp3`) |
| Formato | Corto · collage v2 · voz desde el cuadro 0 |
| Gancho en pantalla | "¿Hablarlo ya o irte un rato?" |
| Estado | ⏳ Espera el lote 1 de poses de Gemini: las provisionales se ven borrosas. Con las poses nuevas se vuelve a renderizar |

## Qué es este video
Es un **remake** de un Short que ya se publicó en v1: tiene **el mismo audio** y el **formato v2 (collage)**. Así comparamos solo el formato y el primer cuadro, porque el guion y la voz no cambian. El diseño del experimento está en `docs/sistema_v2.md` §9.1.

## Antes de publicar
- [ ] Cambiar las poses provisionales (borrosas) por el lote 1 de Gemini (`personaje/biblioteca_poses/PROMPTS_POSES.md`) y volver a renderizar.
- [ ] Firma del psicólogo responsable (nombre y cédula): ⏳ pendiente. Mientras tanto se publica como los v1, sin línea de revisión.
- [ ] Publicar como **Short nuevo**, sin borrar el original, a una hora parecida a la del original.
- [ ] Anotar las métricas a las 48 h y a los 7 días en `contenido/metricas_v2.md`.

Para renderizar: `python3 produccion/editar.py contenido/v2_r014_peleas_de_pareja/edicion.json`

## Guion visual
| Desde | Pose | Elementos |
|---|---|---|
| 0.0 s | observadora/02_pensativa (espejo) + observador/02_pensativo, espalda con espalda | 💬 🚪 · caja del gancho |
| 4.4 s | observadora/06_preocupada | globo "¿y si se va y ya no vuelve?" · 💔 |
| 8.1 s | observador/02_pensativo | globo "si me quedo, exploto" · 🌋 |
| 11.8 s | observadora/06_preocupada + observador/02_pensativo, de frente | texto "mismo miedo, mismo deseo" |
| 14.8 s | observadora/04_escribiendo | chat "necesito 20 min y luego regreso a hablar" · ⏱️ |

## Textos para publicar (YouTube)
La palabra clave va al inicio del título y en la primera línea de la descripción, y se usan 3 hashtags (ver `investigacion/12_estilos_subtitulos_captions_ai.md` y `docs/sistema_v2.md` §8).

**Título:** Peleas de pareja: ¿hablarlo ya o irte un rato? #Shorts

**Descripción:**
```
Peleas de pareja: uno quiere hablarlo YA y el otro necesita irse un rato. 💬

Quien persigue siente que, si el otro se va, lo pierde. Quien se aleja siente que, si se queda, va a explotar. Los dos buscan lo mismo: sentirse a salvo.

Prueben una pausa con hora de regreso: "Necesito veinte minutos… y luego regreso a hablar."

Contenido de divulgación. No sustituye una consulta profesional.
¿Quieres hablar con un psicólogo? Encuentra profesionales verificados en agendapsi.mx

#pareja #apego #psicologia
```
