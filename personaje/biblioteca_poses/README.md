# Biblioteca de poses (sistema v2)

Son las poses de **La Observadora** (la protagonista), **El Observador** y las escenas de **pareja**, siempre sobre fondo blanco. Se generan **una sola vez** con Gemini (`PROMPTS_POSES.md`) y se reutilizan en todos los videos del formato collage (`docs/sistema_v2.md`).

## Estructura
```
biblioteca_poses/
  observadora/01_neutral.png … 20_sentada_banco.png
  observador/01_neutral.png … 06_explica.png
  pareja/01_abrazo.png … 04_espalda_con_espalda.png
```
En `edicion.json` se llaman sin la extensión: `"pose": "observadora/03_telefono"`.

## Reglas
- **Una pose por imagen**, cuerpo completo, fondo blanco liso y sin texto, marco ni sombra en el piso.
  - El editor quita el fondo blanco conectado al borde. Por eso **el contorno del personaje debe estar cerrado**: si no, el blanco del cuerpo también se borraría.
  - El editor agrega la sombra del piso.
- Antes de guardar una pose, Claude la revisa contra los rasgos canónicos (`personaje/observer/README.md`): ojos de punto separados, sin nariz, misma línea y proporciones.
- Si falta una pose para un guion, se agrega aquí con el siguiente número y su prompt en `PROMPTS_POSES.md`. Nunca se genera una imagen suelta solo para un video.
- Son imágenes propias (las generamos nosotros), así que se versionan en el repo.

## Estado
| Grupo | Generadas | Total |
|---|---|---|
| La Observadora | 0 | 20 |
| El Observador | 0 | 6 |
| Pareja | 0 | 4 |
