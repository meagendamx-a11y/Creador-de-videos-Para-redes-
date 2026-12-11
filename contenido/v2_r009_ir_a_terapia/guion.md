# v2_r009_ir_a_terapia · remake v2 del 009

| Campo | Valor |
|---|---|
| Original | `contenido/009_terapia_mas_que_hablar/` · vistas en YouTube al 11-dic: 1,254 (0:28, publicado el 2-dic) |
| Audio | El mismo del original (`../009_terapia_mas_que_hablar/assets/voz.mp3`) |
| Formato | Corto · collage v2 · voz desde el cuadro 0 |
| Gancho en pantalla | "¿Ir a terapia es solo hablar?" |
| Estado | ⏳ Espera el lote 1 de poses de Gemini: las provisionales se ven borrosas. Con las poses nuevas se vuelve a renderizar |

## Qué es este video
Es un **remake** de un Short que ya se publicó en v1: tiene **el mismo audio** y el **formato v2 (collage)**. Así comparamos solo el formato y el primer cuadro, porque el guion y la voz no cambian. El diseño del experimento está en `docs/sistema_v2.md` §9.1.

## Antes de publicar
- [ ] Cambiar las poses provisionales (borrosas) por el lote 1 de Gemini (`personaje/biblioteca_poses/PROMPTS_POSES.md`) y volver a renderizar.
- [ ] Firma del psicólogo responsable (nombre y cédula): ⏳ pendiente. Mientras tanto se publica como los v1, sin línea de revisión.
- [ ] Publicar como **Short nuevo**, sin borrar el original, a una hora parecida a la del original.
- [ ] Anotar las métricas a las 48 h y a los 7 días en `contenido/metricas_v2.md`.

Para renderizar: `python3 produccion/editar.py contenido/v2_r009_ir_a_terapia/edicion.json`

## Guion visual
| Desde | Pose | Elementos |
|---|---|---|
| 0.0 s | observadora/02_pensativa | 💬 · caja del gancho |
| 3.6 s | observadora/04_escribiendo | lista "tus emociones / tus patrones / tus creencias" (aparece al decirlo) |
| 13.3 s | observadora/19_lupa | texto "lo que ya haces bien" · ✨ |
| 18.1 s | observadora/05_aja | 🧰 |
| 21.0 s | observadora/10_respira | 🤝 |

## Textos para publicar (YouTube)
La palabra clave va al inicio del título y en la primera línea de la descripción, y se usan 3 hashtags (ver `investigacion/12_estilos_subtitulos_captions_ai.md` y `docs/sistema_v2.md` §8).

**Título:** Ir a terapia: ¿es solo hablar de tus problemas? #Shorts

**Descripción:**
```
Ir a terapia: ¿crees que es solo sentarte a hablar de tus problemas? 🧠

Hablar es el inicio. En terapia también entiendes de dónde vienen tus emociones, reconoces patrones que se repiten y cuestionas creencias que ya no te sirven. Y descubres tus recursos: lo que ya haces bien.

Cada proceso es diferente, y vale la pena elegir con calma con quién hacerlo.

Contenido de divulgación. No sustituye una consulta profesional.
¿Quieres empezar? Encuentra psicólogos verificados en agendapsi.mx

#terapia #psicologia #saludmental
```
