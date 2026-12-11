# Plan de pruebas v2 (desde el 11-dic-2026)

**Idea central:** en cada ronda se cambia **una sola cosa** y se compara con datos. Si se cambian varias cosas a la vez, no sabemos cuál funcionó.

**Dónde:** YouTube Shorts, que es donde ya hay datos de la v1. Los mismos videos pueden subirse a TikTok, pero la decisión se toma con YouTube.

**Cómo publicar:**
- 1 video por día;
- a la misma hora de siempre;
- si la ronda tiene dos opciones, se alternan (A, B, A, B…).

**Qué se anota de cada video** en `contenido/metricas_v2.md`, a las 48 h y a los 7 días:

| Métrica | Dónde está en YouTube Studio | Qué nos dice |
|---|---|---|
| Vistas | Lista de Shorts | Alcance |
| % que lo vio frente a % que lo deslizó | Analytics del Short → "Vistas vs. deslizados" | Si el **primer cuadro** atrapa |
| % visto promedio | Analytics del Short → Retención | Si el **resto del video** sostiene |
| Me gusta, compartidos y suscriptores | Analytics del Short | Si la gente lo valora |

**Cómo se decide:**
- Una opción **gana** si su mediana de vistas a 7 días es al menos 30% mayor y su retención no empeora.
- Si la diferencia es menor, se considera **empate** y nos quedamos con la opción más barata.
- Con 3 videos por opción, la evidencia es una pista y no una prueba. Si el resultado está muy cerrado, se repite la ronda con 3 videos más.

---

## Ronda 1 · Formato nuevo frente al viejo (3 videos, ya preparados)
**Pregunta:** con el mismo audio, ¿el formato collage v2 rinde más que el v1?

| Remake v2 | Contra el original v1 | Vistas del original |
|---|---|---|
| `contenido/v2_r014_peleas_de_pareja` | 014 | 1,403 |
| `contenido/v2_r013_dormir_con_ruido` | 013 | 1,259 |
| `contenido/v2_r009_ir_a_terapia` | 009 | 1,254 |

- **Qué cambia:** fondo claro, poses fijas, caja del gancho, subtítulos arriba y voz desde el cuadro 0.
- **Qué falta:** las poses de Gemini (`personaje/biblioteca_poses/PROMPTS_POSES.md`). Claude las revisa y vuelve a renderizar.
- **Costo:** $0, aparte de generar las poses una sola vez.
- **Lectura:**
  - Si los remakes ganan, el formato v2 sirve.
  - Si pierden, el diseño v1 estaba aportando algo y la ronda 2 nos dirá si era el movimiento.

## Ronda 2 · ¿Ayuda el movimiento? Poses fijas frente a animación de Gemini (6 videos nuevos)
**Pregunta:** con el mismo diseño de pantalla, ¿el personaje animado rinde más que el fijo?

- **6 guiones nuevos** de unos 60 s, con temas de la misma familia (pareja y emociones).
  - **A, 3 videos:** collage con poses fijas.
  - **B, 3 videos:** las mismas escenas, pero cada pose se reemplaza por un clip corto de Gemini con el personaje moviéndose.
  - El título, la caja del gancho, los subtítulos, la voz y la música son iguales en A y en B. Solo cambia si el personaje se mueve.
- **Qué falta:**
  - **Claude:** que el modo collage acepte un clip de video en lugar de una pose. Es un cambio pequeño en el editor y se prueba que la v1 no cambie.
  - **Fundador:** generar en Gemini los clips de los 3 videos B, unos 4–5 clips por video.
- **Costo:** los créditos de Gemini de esos clips.
- **Lectura:**
  - Si B gana por mucho, el movimiento vale la pena y los clips se usan en las escenas clave.
  - Si empatan, nos quedamos con las poses fijas porque son gratis y más rápidas.

## Ronda 3 · Largo frente a corto y tipos de gancho (con el formato ganador)
- Mitad de 55–75 s y mitad de 20–30 s.
- Se rotan los 4 tipos de gancho de `docs/sistema_v2.md` §5.
- Al terminar se analizan las 3 rondas y se escribe la **v3** en `docs/versiones.md`.

---

## Calendario aproximado
| Semana | Qué pasa |
|---|---|
| 1 | Poses de Gemini → renderizar y publicar la ronda 1. Claude escribe los 6 guiones de la ronda 2 y prepara el editor. |
| 2 | Clips de Gemini para los videos B → publicar la ronda 2 (alternando A y B). Se leen los 7 días de la ronda 1. |
| 3 | Se leen los resultados de la ronda 2 → ronda 3 con el formato ganador. |
| 4 | Análisis y escritura de la v3. |
