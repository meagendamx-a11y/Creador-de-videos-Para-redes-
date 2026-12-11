# v2_r013_dormir_con_ruido · remake v2 del 013

| Campo | Valor |
|---|---|
| Original | `contenido/013_ruido_para_dormir/` · vistas en YouTube al 11-dic: 1,259 (0:15, publicado el 27-nov) |
| Audio | El mismo del original (`../013_ruido_para_dormir/assets/voz.mp3`) |
| Formato | Corto · collage v2 · voz desde el cuadro 0 |
| Gancho en pantalla | "¿No duermes sin un ruidito de fondo?" |
| Estado | 🧪 Vista previa con poses provisionales; no publicar todavía |

> ⚠ El audio original dice "No es manía: es tu forma de sentirte seguro", que se parece a la muletilla prohibida "no es X, es Y". Se deja igual para que la prueba sea limpia (mismo audio). En la versión larga v2 se reescribe.

## Qué es este video
Es un **remake** de un Short que ya se publicó en v1: tiene **el mismo audio** y el **formato v2 (collage)**. Así comparamos solo el formato y el primer cuadro, porque el guion y la voz no cambian. El diseño del experimento está en `docs/sistema_v2.md` §9.1.

## Antes de publicar
- [ ] Reemplazar las poses provisionales y las pendientes (tarjetas grises) por las de la biblioteca generada en Gemini y volver a renderizar.
- [ ] Firma del psicólogo responsable (nombre y cédula): ⏳ pendiente.
- [ ] Publicar como **Short nuevo**, sin borrar el original, a una hora parecida a la del original.
- [ ] Anotar las métricas a las 48 h y a los 7 días en `contenido/metricas_v2.md`.

Para renderizar: `python3 produccion/editar.py contenido/v2_r013_dormir_con_ruido/edicion.json`

## Guion visual
| Desde | Pose | Elementos |
|---|---|---|
| 0.0 s | observadora/18_acostada ⚠ pendiente | 🌀 🌙 · caja del gancho |
| 3.6 s | observadora/02_pensativa (provisional) | lista "portazo / perro / claxon" · texto "lo constante tapa lo repentino" |
| 7.4 s | observadora/05_aja (provisional) | 🧠 · texto "predecible = tranquilo" |
| 9.6 s | observadora/10_respira (provisional) | 😴 |

## Textos para publicar (YouTube)
La palabra clave va al inicio del título y en la primera línea de la descripción, y se usan 3 hashtags (ver `investigacion/12_estilos_subtitulos_captions_ai.md` y `docs/sistema_v2.md` §8).

**Título:** Dormir con ruido: por qué no duermes sin un ventilador #Shorts

**Descripción:**
```
Dormir con ruido: ¿no puedes dormir sin un ventilador o un ruidito de fondo? 🌀

Un sonido constante tapa los ruidos repentinos que te despiertan y le da a tu cerebro algo predecible.

Si dormir te cuesta seguido, hablarlo con un profesional ayuda.

Contenido de divulgación. No sustituye una consulta profesional.
Revisó: [psicólogo/a, cédula — pendiente]
¿Quieres hablar con un psicólogo? Encuentra profesionales verificados en agendapsi.mx

#dormir #insomnio #psicologia
```
