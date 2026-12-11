# Memoria del proyecto para Claude

## Contexto
- El fundador de **Agenda PSI** (agendapsi.mx) conecta pacientes con psicólogos verificados en México.
- Este repo es para crear un **canal de divulgación psicológica con personaje animado** que atraiga público hacia la plataforma **sin publicidad directa**.
- Responde siempre en **español**.
- Estilo de trabajo del fundador:
  - Va paso a paso.
  - Quiere un enfoque práctico, con cambios mínimos y la solución más simple que funcione.
  - Antes de diseñar quiere evidencia y buenas referencias.
  - Quiere el **mínimo presupuesto**: primero lo que puede hacer Claude gratis, y si no alcanza, proveedores externos.

## Antes de trabajar, lee
1. `docs/versiones.md`: **en qué versión del sistema vamos (hoy, v2 en prueba)**, qué aprendimos en la anterior y qué hipótesis estamos probando.
2. `docs/sistema_v2.md`: el manual vigente (formatos, personaje, diseño de pantalla, producción en modo collage, publicación y piloto).
3. `docs/decisiones.md`: lo ya decidido. No lo reabras sin una razón nueva.
4. `docs/reglas_contenido.md`: reglas obligatorias para todo guion o video.
5. `docs/formula_guion.md`: cómo escribir guion, gancho y guion visual (v2).
6. `docs/plan_de_trabajo.md` y `docs/plan_pruebas_v2.md`: en qué etapa y en qué ronda de pruebas vamos.
7. Evidencia: `investigacion/00_SINTESIS.md` y los informes 08–11 (el 11 es la base de la v2).

## Cómo evoluciona el sistema
El canal mejora **por versiones**: se prueba un sistema con 10–15 videos, se miden en `contenido/metricas_v2.md`, se analizan y se escribe la siguiente versión en `docs/versiones.md`. Si un cambio contradice la versión vigente, se propone al fundador con evidencia y se registra; no se aplica en silencio.

## Canal
Canal de YouTube: **Psicología del día a día** (@psicologiacotidianamx-t7z). Marca/banner: **Psicología Cotidiana**. Descripciones: `marca/DESCRIPCION_CANAL.md`.
**Psicología Cotidiana** (identificador por confirmar: @psicologiacotidiana parece reservado; alternativa @psicologiacotidianamx) · "Psicología para la vida de todos los días." Archivos de marca en `marca/`.

## Personajes (v2)
**La Observadora** es la protagonista: un poco más neutra, pero femenina. **El Observador** aparece en escenas de pareja o cuando el tema lo pide. Ficha y rasgos canónicos en `personaje/observer/README.md`. Nunca unir los ojos con una línea (evita el parecido con Baymax).
- Las poses salen de la **biblioteca** `personaje/biblioteca_poses/` (generada una vez con Gemini, prompts en `PROMPTS_POSES.md`) y se reutilizan. Claude revisa cada pose nueva contra los rasgos canónicos antes de guardarla.
- Formato v2: **collage** sobre fondo claro (`produccion/collage.py`), con la voz desde el cuadro 0. La v1 (clips de Gemini, `personaje/observer/PROMPTS_GEMINI.md`) queda disponible en el modo `clips`.

## Reglas no negociables
- **El personaje es un guía de ficción y nunca se presenta como psicólogo.**
  - YouTube no monetiza a personajes de IA que dan consejos de salud.
  - Los guiones los firma un psicólogo real con cédula.
- Sin guiones con muletillas de IA ("no es esto, sino aquello", etc.).
- Nada de convertir en enfermedad los rasgos normales, ni de diagnosticar.
- En temas de crisis, siempre poner la Línea de la Vida (800 911 2000) y el 911.
- Un personaje y un estilo constantes. Evitar la estética de "IA genérica" (3D pulido, pseudo-Ghibli, sepia).
- **Secretos:**
  - Nunca escribirlos en archivos ni pedirlos por chat. Se usa `request_credential`.
  - Apify ya está configurado en el entorno, en `api.apify.com`, inyectado por el proxy.
- **Material de terceros** (miniaturas, fotogramas) solo para estudio local. No se versiona.
- No tocar `.env` ni credenciales. Cambios grandes o de lógica de negocio: explicar las opciones y esperar aprobación.

## Flujo de git
- Rama de trabajo: `claude/brave-hawking-0mrvb8`.
- Hacer commit y push al terminar cada bloque. No crear PR salvo que se pida.

## Pipeline técnico disponible (gratis)
- **Personaje en SVG generado por código:** ver `personaje/exploracion/*.html` y `helpers.js`.
- **Render:** Playwright y Chromium (preinstalados) producen fotogramas; ffmpeg los convierte a MP4 1080×1920.
- **Editor:** `python3 produccion/editar.py contenido/<carpeta>/edicion.json`. Tiene dos modos: `"modo": "collage"` (v2) y `clips` (v1, el predeterminado). Si cambias el editor, re-renderiza un video v1 y compáralo con PSNR para confirmar que no cambió.
- **Investigación:** `yt-dlp --js-runtimes node` (si YouTube pide verificación anti-bot, ir más lento o agregar `--ignore-no-formats-error` para comentarios), `pytrends` y el autocompletado de Google en `suggestqueries.google.com`.
