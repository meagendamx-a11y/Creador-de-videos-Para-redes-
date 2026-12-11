# Biblioteca de poses (sistema v2)

Son las poses de **La Observadora** (la protagonista), **El Observador** y las escenas de **pareja**, siempre sobre fondo blanco. Se generan **una sola vez** con Gemini (`PROMPTS_POSES.md`) y se reutilizan en todos los videos del formato collage (`docs/sistema_v2.md`).

## Estructura
```
biblioteca_poses/
  observadora/01_neutral.png … 20_sentada_banco.png
  observador/01_neutral.png … 06_explica.png
  pareja/01_abrazo.png … 04_espalda_con_espalda.png
```
Además existe `_provisional/`: son recortes de nuestras hojas de referencia, solo para vistas previas. No se publican con ellas.

**Orden en que el editor busca una pose:**
1. la carpeta del video;
2. `biblioteca_poses/`;
3. `biblioteca_poses/_provisional/`;
4. si no la encuentra, dibuja una **tarjeta gris "pose pendiente"** y avisa en la consola.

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
| La Observadora | 9 (02, 04, 05, 06, 10, 11, 18, 19, 20) | 20 |
| El Observador | 1 (la 04) | 6 |
| Pareja | 1 (01 abrazo; falta guardar 02 discuten) | 4 |

Provisionales, solo para vista previa:
- observadora: 02, 04, 05, 06, 10 y 19
- observador: 02 y 05

**Cómo importar una pose:** `python3 produccion/importar_pose.py <imagen> <grupo/nombre>`. Vuelve transparente el fondo blanco (el del video es crema), incluidos los huecos encerrados, y recorta.

**Observaciones del lote 1:** la 05 (ajá) trae pestañas y rubor, y el abrazo trae rubor; la ficha los prohíbe, así que conviene volver a generarlas. Algunas poses traen cuello de tortuga en lugar de cuello redondo.
