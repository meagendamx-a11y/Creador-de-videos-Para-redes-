# v2_r014_peleas_de_pareja · remake v2 del 014

| Campo | Valor |
|---|---|
| Original | `contenido/014_apego_en_discusion/` · vistas en YouTube al 11-dic: 1,403 (0:21, publicado el 9-dic) |
| Audio | El mismo del original (`../014_apego_en_discusion/assets/voz.mp3`) |
| Formato | Corto · collage v2 · voz desde el cuadro 0 |
| Gancho en pantalla | "¿Hablarlo ya o irte un rato?" |
| Estado | 🧪 Vista previa con poses provisionales; no publicar todavía |

## Qué es este video
Es un **remake** de un Short que ya se publicó en v1: tiene **el mismo audio** y el **formato v2 (collage)**. Así comparamos solo el formato y el primer cuadro, porque el guion y la voz no cambian. El diseño del experimento está en `docs/sistema_v2.md` §9.1.

## Antes de publicar
- [ ] Reemplazar las poses provisionales y las pendientes (tarjetas grises) por las de la biblioteca generada en Gemini y volver a renderizar.
- [ ] Firma del psicólogo responsable (nombre y cédula): ⏳ pendiente.
- [ ] Publicar como **Short nuevo**, sin borrar el original, a una hora parecida a la del original.
- [ ] Anotar las métricas a las 48 h y a los 7 días en `contenido/metricas_v2.md`.

Para renderizar: `python3 produccion/editar.py contenido/v2_r014_peleas_de_pareja/edicion.json`

## Guion visual
| Desde | Pose | Elementos |
|---|---|---|
| 0.0 s | pareja/02_discuten ⚠ pendiente | 💬 🚪 · caja del gancho |
| 4.4 s | observadora/06_preocupada (provisional) | globo "¿y si se va y ya no vuelve?" · 💔 |
| 8.1 s | observador/04_brazos_cruzados ⚠ pendiente | globo "si me quedo, exploto" · 🌋 |
| 11.8 s | pareja/01_abrazo ⚠ pendiente | texto "mismo miedo, mismo deseo" |
| 14.8 s | observadora/04_escribiendo (provisional) | chat "necesito 20 min y luego regreso a hablar" · ⏱️ |

## Textos para publicar (YouTube)
La palabra clave va al inicio del título y en la primera línea de la descripción, y se usan 3 hashtags (ver `investigacion/12_estilos_subtitulos_captions_ai.md` y `docs/sistema_v2.md` §8).

**Título:** Peleas de pareja: ¿hablarlo ya o irte un rato? #Shorts

**Descripción:**
```
Peleas de pareja: uno quiere hablarlo YA y el otro necesita irse un rato. 💬

Quien persigue siente que, si el otro se va, lo pierde. Quien se aleja siente que, si se queda, va a explotar. Los dos buscan lo mismo: sentirse a salvo.

Prueben una pausa con hora de regreso: "Necesito veinte minutos… y luego regreso a hablar."

Contenido de divulgación. No sustituye una consulta profesional.
Revisó: [psicólogo/a, cédula — pendiente]
¿Quieres hablar con un psicólogo? Encuentra profesionales verificados en agendapsi.mx

#pareja #apego #psicologia
```
