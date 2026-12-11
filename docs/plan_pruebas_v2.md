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

## Ronda 2 · ¿Ayuda el movimiento? Las mismas 3 escenas, animadas con Gemini (3 videos)
**Pregunta:** con el mismo audio, el mismo guion visual y el mismo diseño de pantalla, ¿el personaje animado rinde más que el fijo?

- **B:** los mismos 3 remakes de la ronda 1, pero cada pose fija se reemplaza por un clip corto de Gemini del personaje haciendo esa misma acción.
- **Se comparan tres versiones del mismo audio:**
  - el original v1, con clips de Gemini y diseño viejo;
  - la versión A, de la ronda 1: collage con poses fijas;
  - la versión B: collage con clips animados.
- **Qué falta:**
  - **Claude:** que el modo collage acepte `"clip"` en lugar de `"pose"` en una escena, y probar que la v1 no cambie.
  - **Fundador:** generar 14 clips en Gemini (5 para el 014, 4 para el 013 y 5 para el 009). Claude escribe los prompts.
- **Riesgo:** es el mismo audio por tercera vez. Quien ya lo vio puede deslizarlo, y eso castiga un poco a B. Por eso B se publica en el mismo orden que A (014, 013, 009) y se compara cada B con su A.
- **Lectura:**
  - Si B gana por mucho, el movimiento vale la pena y se usan clips en las escenas clave.
  - Si empatan, nos quedamos con las poses fijas porque son gratis y más rápidas.

## Ronda 3 · Largo frente a corto y tipos de gancho (con el formato ganador)
- Mitad de 55–75 s y mitad de 20–30 s.
- Se rotan los 4 tipos de gancho de `docs/sistema_v2.md` §5.
- Al terminar se analizan las 3 rondas y se escribe la **v3** en `docs/versiones.md`.

---

## Calendario: semana del 11 al 18 de diciembre de 2026
| Día | Publicar | Claude | Fundador |
|---|---|---|---|
| Vie 11 | **A · 014** (peleas de pareja) | Ajusta los 3 remakes para que no salgan tarjetas grises y escribe los 14 prompts de clips | Publica el 014-A. Empieza las poses en Gemini |
| Sáb 12 | **A · 013** (dormir con ruido) | Agrega clips al modo collage (con prueba de la v1). Revisa las poses nuevas y vuelve a renderizar | Publica. Genera los clips del 014-B (5) |
| Dom 13 | **A · 009** (ir a terapia) | Arma el 014-B. Anota las 48 h del 014-A | Publica. Genera los clips del 013-B (4) y del 009-B (5) |
| Lun 14 | **B · 014** | Arma el 013-B y el 009-B | Publica. Pasa las métricas a 48 h del 013-A |
| Mar 15 | **B · 013** | Anota las métricas | Publica |
| Mié 16 | **B · 009** | Anota las métricas | Publica |
| Jue 17 | — | Escribe los 3 guiones nuevos de la ronda 3 | Pasa las métricas de los 6 videos |
| Vie 18 | — | **Análisis**: original frente a A frente a B, todos a 48 h. Decisión sobre el formato | Revisa y decide |

- El viernes 18 se decide con las **48 h**, porque es la única medida que tendrán los 6 videos. Las de 7 días se anotan la semana siguiente para confirmar.
- Las poses son la misma biblioteca para A y para B. Si un día no están listas, se usan las provisionales y se anota en `metricas_v2.md`.
