# Historial de versiones del sistema de contenido

El canal es un **sistema que va mejorando por versiones**: probamos, medimos, aprendemos y ajustamos. Cada versión anota:
1. Qué hacíamos.
2. Qué funcionó y qué no.
3. Por qué cambiamos.

Cuando un documento de reglas cambia, la versión anterior queda aquí resumida y completa en el historial de git.

---

## v1 · nov–dic 2026 (videos 001–016)

### Qué hacíamos
- **Personaje:** El Observador por defecto. La Observadora solo cuando se pedía (008, 014).
- **Video:** clips de Gemini (Veo) de 8–30 s por escena; Claude recortaba, ajustaba la velocidad, sincronizaba con la voz y unía tomas con fundidos.
- **Duración:** 12–33 s (la mayoría, alrededor de 20 s).
- **Edición:** `editar.py` en modo `clips`:
  - pausa de 0.6 s antes de la voz;
  - títulos por sección arriba;
  - subtítulos abajo (y≈1450, Nunito 78);
  - música que baja cuando hay voz.
- **Guion:** gancho → validación → explicación → acción → remate, en 20–30 s (`formula_guion.md` v1).
- **Portadas:** fotograma del video con dos cajas de texto (oscura y amarilla).

### Qué aprendimos
- ✅ **El personaje es reconocible y constante**, y la cadena voz clonada → Gemini → edición automática funciona.
- ✅ **La zona segura de subtítulos** (170 px por lado, arriba de la descripción) evita que los tape la app.
- ⚠️ **Generar clips de video por cada escena cuesta y da cortes raros** (el 014 necesitó fundidos y recortes cuadro por cuadro).
- ⚠️ **20 s no alcanzan** para la estructura que hace que un video se guarde y se comparta (frase que nombra, el porqué con concepto, paralelo y cierre).
- ❌ **La pausa de 0.6 s va en contra de la evidencia:** todas las cuentas constantes arrancan hablando en el cuadro 0.
- ❌ **El primer cuadro tenía el título pequeño.** La prueba del 015 con caja de gancho grande se ve mucho más fuerte.
- ❌ **La regla de "un cambio cada 1.5–2 s" y las palabras clave gigantes no se sostienen:** las cuentas que mejor rinden tienen pocos cortes y subtítulos pequeños, y las palabras gigantes tapaban el dibujo.
- ⚠️ **Métricas reales de la v1 (YouTube Shorts, al 11-dic-2026):**
  - 014: 1,403 vistas
  - 010: 1,287
  - 013: 1,259
  - 009: 1,254
  - 012: ≈1,200
  - 008: 420

  Todos tienen 0 comentarios. **Se estancan en ≈1.2–1.4 mil sin importar el tema**: ninguno pasó del grupo de prueba inicial. Faltan la retención y el "vistas vs. deslizados" para saber si falla el primer cuadro o el resto del video. Detalle en `contenido/metricas_v2.md`.

### Por qué cambiamos
La investigación de diciembre (informes 08–11) midió **qué cuentas rinden parejo** y cómo están hechas: 60–75 s, un mundo visual fijo, voz desde el segundo 0, collage o movimiento continuo y un guion que te nombra.

---

## v2 · desde el 11-dic-2026 (en prueba)

Manual completo: `docs/sistema_v2.md`.

### Qué cambia
| Tema | v1 | v2 |
|---|---|---|
| Protagonista | El Observador | **La Observadora**, un poco más neutra. El Observador aparece en escenas de pareja |
| Formato visual | Clips de Gemini por escena | **Collage** sobre fondo claro con poses reutilizables, stickers, flechas, globos y listas (patrón de @focaexplica, con identidad propia) |
| Duración | ~20 s | **Mitad 55–75 s** (largos) y **mitad 20–30 s** (cortos para probar ganchos) |
| Inicio | 0.6 s de pausa | **Voz en el cuadro 0**, título fijo con el tema y pregunta gancho en caja amarilla los primeros 3 s |
| Subtítulos | Abajo, Nunito 78, palabra clave en amarillo | **Arriba, bajo el título**, Nunito 64, karaoke suave y palabra clave en naranja |
| Ritmo | "Un cambio cada 1.5–2 s" | Un elemento nuevo cada ~3 s, con zoom lento y sin cortes bruscos |
| Tono | Cálido | Cálido **con un toque de humor** (nunca en temas de crisis) |
| Costo por video | Varios clips de Gemini | Poses generadas una vez y video armado con código: **casi cero por video** |
| Métrica guía | Sin definir | **(Guardados + compartidos)/1000**, con meta ≥ 20 |

### Hipótesis que el piloto debe confirmar o descartar
1. Los videos largos con collage rinden más (vistas, guardados y compartidos) que los v1 de 20 s.
2. La voz en el cuadro 0 con caja de gancho mejora la retención a 3 s.
3. La Observadora conecta mejor con el público, que según el fundador es mayoritariamente femenino; lo confirmaremos con las estadísticas de audiencia.
4. Alguno de los 4 tipos de gancho rinde claramente mejor que los demás.

### Cómo cerramos la v2
Con 10–15 videos publicados y medidos (`contenido/metricas_v2.md`), anotamos aquí qué funcionó, qué no y qué cambia en la **v3**.
