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

## Ronda 2 · Videos nuevos: dibujos fijos frente a animados, y después el gancho (2 guiones, 6 videos)
Idea del fundador: **cada video nuevo se publica en parejas**, para que el tema sea el mismo y la comparación quede limpia.

- **Día 1 del guion:** se publica el mismo video nuevo en dos versiones, con el mismo audio y el mismo diseño de pantalla:
  - una con **dibujos fijos** (collage);
  - otra con el personaje **animado por Gemini**.
  - Se suben a horas distintas (mañana y tarde) y el orden se alterna entre guiones, para que la hora no favorezca siempre a la misma versión.
- **Día 2 del guion:** se publica el mismo video con **otro gancho**. Solo se vuelve a grabar la primera frase y se cambia la caja amarilla. Va en la versión de dibujos fijos y se compara contra la del día 1.
- Cada comparación cambia **una sola cosa**: primero el movimiento y luego el gancho.
- **Riesgo:** el mismo audio el mismo día puede repartirse el público y una versión le puede quitar vistas a la otra. Por eso se alterna el orden y se mira sobre todo el "% vistas vs. deslizados" y el % visto, además de las vistas.
- **Qué falta:**
  - **Claude:** 2 guiones de unos 60 s, con 2 ganchos cada uno; prompts de clips para Gemini; que el modo collage acepte `"clip"` en lugar de `"pose"`, probando que la v1 no cambie.
  - **Fundador:** aprobar los guiones; grabar las voces y las frases alternativas del gancho; generar en Gemini las poses y unos 5 clips por guion.

## Ronda 3 · Largo frente a corto y tipos de gancho (con el formato ganador)
- Mitad de 55–75 s y mitad de 20–30 s.
- Se rotan los 4 tipos de gancho de `docs/sistema_v2.md` §5.
- Al terminar se analizan las 3 rondas y se escribe la **v3** en `docs/versiones.md`.

---

## Calendario: del jueves 10 al viernes 18 de diciembre de 2026
| Día | Publicar | Claude | Fundador |
|---|---|---|---|
| Jue 10 | **Remake 014** + **Remake 013** (separados unas horas) | Lote 1 importado (`produccion/importar_pose.py`) y remakes renderizados | Programa los 3 remakes |
| Vie 11 | **Remake 009** (ir a terapia) | Escribe los 2 guiones nuevos, con 2 ganchos cada uno, y los prompts de clips | Aprueba los guiones y genera las poses |
| Sáb 12 | — | Agrega clips al modo collage (con prueba de la v1). Anota las 48 h del 014 | Graba las voces y genera los clips del guion 1 |
| Dom 13 | **Nuevo 1 · fijo** (mañana) + **Nuevo 1 · animado** (tarde) | Renderiza y anota las métricas | Publica |
| Lun 14 | **Nuevo 1 · gancho B** (fijo) | Renderiza el guion 2 | Genera los clips del guion 2 |
| Mar 15 | **Nuevo 2 · animado** (mañana) + **Nuevo 2 · fijo** (tarde) | Anota las métricas | Publica |
| Mié 16 | **Nuevo 2 · gancho B** (fijo) | Anota las métricas | Publica |
| Jue 17 | — | Prepara el análisis | Pasa las métricas a 48 h |
| Vie 18 | — | **Análisis:** remakes frente a originales, fijo frente a animado, gancho A frente a gancho B | Decide el formato y los ganchos |

- El viernes 18 se decide con las **48 h**, porque es la única medida que tendrán todos los videos. Las de 7 días se anotan la semana siguiente para confirmar.
- **Ajuste del 10-dic:** los remakes no se publican con las poses provisionales, porque son recortes de unos 200 px y se ven borrosos (el fundador los rechazó). Ese mismo día llegó el lote 1 de Gemini y se mantuvo el calendario original: jueves, viernes y sábado.

- **Ajuste del 10-dic (fundador):** el 014 y el 013 salen el jueves y el 009 el viernes. Textos y portadas en `contenido/PUBLICACION_remakes_v2.md`.
