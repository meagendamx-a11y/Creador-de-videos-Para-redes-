# Estado de los videos

Cada carpeta contiene `guion.md` (texto para ElevenLabs y publicación), `prompts_gemini.md` (cómo pedir el video a la IA), `edicion.json` (configuración del editor), `assets/` (voz y clips), `render/` (video final) y `publicacion/` (miniatura de YouTube y portada vertical para IG/TikTok; guía en `docs/guia_miniaturas.md`). Textos de publicación y calendario: `PUBLICACION_semana1.md`.
Para editar: `python3 produccion/editar.py contenido/<carpeta>/edicion.json`

## v2 (desde el 11-dic-2026): formato collage con La Observadora
Manual: `docs/sistema_v2.md`. Cada carpeta v2 lleva `guion.md` (voz, guion visual y textos para publicar), `edicion.json` con `"modo": "collage"`, `assets/voz.mp3` y `render/`. Las métricas se anotan en `metricas_v2.md`.

| # | Tema | Formato | Gancho | Audio | Video final |
|---|---|---|---|---|---|
| v2_r014 | Peleas de pareja (remake del 014) | corto, 19 s | 3 · situación | el del 014 | 🧪 vista previa (poses provisionales) |
| v2_r013 | Dormir con ruido (remake del 013) | corto, 15 s | 1 · pregunta | el del 013 | 🧪 vista previa (poses provisionales) |
| v2_r009 | Ir a terapia (remake del 009) | corto, 28 s | 1 · pregunta | el del 009 | 🧪 vista previa (poses provisionales) |

Los remakes `v2_r…` usan el mismo audio del Short v1 para medir solo el efecto del formato (ver `docs/sistema_v2.md` §9.1).

## v1 (nov–dic 2026): clips de Gemini con El Observador
| # | Tema | Duración | Audio | Clips | Video final |
|---|---|---|---|---|---|
| 001 | Ensayan conversaciones en su cabeza (v2) | 27 s | ✅ | ✅ (regadera, espejo, recámara) | ✅ |
| 002 | Para quien siempre dice "estoy bien" | 15 s | ✅ | ✅ | ✅ |
| 003 | ¿No puedes dormir? Respiración práctica | 26 s | ✅ | ✅ | ✅ |
| 004 | Las personas que prefieren estar solas | 17 s | ✅ | ✅ | ✅ |
| 005 | ¿Psicólogo o psiquiatra? (sin recorte) | 19 s | ✅ | ✅ | ✅ |
| 006 | ¿Por qué te falta el aire cuando estás nervioso? | 33 s | ✅ | ✅ (A, B, C) | ✅ |
| 007 | TDAH en adultos: lo que se confunde con flojera | ~30 s | ✅ El fundador lo tiene | ⏳ (prompts listos) | ⏳ |
| 008 | La ley del hielo: pausa o castigo (con La Observadora) | 32 s | ✅ | ✅ (una toma de 30 s) | ✅ |
| 009 | Ir a terapia es más que hablar | 27 s | ✅ | ✅ (una toma de 20 s) | ✅ |
| 010 | ¿Qué es un enfoque terapéutico? | 23 s | ✅ | ✅ (vertical nativo, inicio y final en fijo) | ✅ |
| 011 | Ansiedad: técnica 5-4-3-2-1 | 18 s | ✅ | ✅ (1 clip, sincronizado por acción) | ✅ |
| 012 | Para quien se exige demasiado | 12 s | ✅ | ✅ | ✅ |
| 013 | Las personas que necesitan ruido para dormir | 14 s | ✅ | ✅ | ✅ |
| 014 | Apego en una discusión (hablarlo ya o irte un rato) | 20 s | ✅ | ✅ | ✅ |
| 015 | Sobrepensar de noche | 20 s | ✅ | ✅ | ✅ |
| 016 | Diciembre con una silla vacía | 20.5 s | ✅ | ✅ | ✅ |

Pendiente general: el nombre y la cédula del psicólogo para las descripciones.

Temas descartados por el fundador: autismo en mujeres (delicado), primera sesión de terapia (no convenció el enfoque), personas que piden perdón por todo.

## Siguiente paso (v2, 11-dic-2026)
1. El fundador revisa los 3 remakes (vista previa) y aprueba o corrige el look.
2. El fundador genera la biblioteca de poses en Gemini (`personaje/biblioteca_poses/PROMPTS_POSES.md`). Claude las revisa, las guarda y vuelve a renderizar los remakes.
3. Se publican los remakes y se miden contra el original (`metricas_v2.md`). Mientras tanto: el primer video largo v2 con guion nuevo.
4. Piloto de 10–15 videos con métricas en `metricas_v2.md`.

*Pendientes v1 que siguen disponibles si el fundador los pide: 007 (TDAH) y el guion 4 ("callarte cuando algo te duele", que en v2 conviene rehacer como video largo).*
