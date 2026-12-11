# 12 · Estilos de subtítulos y edición en captions.ai (11-dic-2026)

**Fuente:** captions.ai. Se leyeron estas páginas el 11-dic-2026:
- `/`
- `/features`
- `/styles`
- `/features/edit-with-ai`
- `/features/add-captions-to-videos`
- `/features/create-clips`

Las capturas se guardaron solo para estudio local en `investigacion/referencias_visuales/captions_ai/`, que no se versiona.

**Pregunta:** ¿qué tipo de diseño le ponen estas herramientas a los videos cortos y qué nos sirve para el formato v2?

## Qué ofrecen
- **AI Edit:** más de 40 "estilos" de edición completos, agrupados en categorías: Featured, Trending, Bold, Business, Educational, Entertainment, Lifestyle, Minimal, Motivation y Polished. Algunos ejemplos:
  - **Chalk:** garabatos y flechas dibujadas a mano.
  - **Sketch** y **Paper II:** aspecto de papel o dibujo.
  - **Evo:** caja de subtítulo translúcida y redondeada.
  - **Bloom:** suave y luminoso.
  - **Impact II** y **Volt:** mucho contraste y energía.
- **Estilos de subtítulo** (dicen tener más de 100). Los representativos:
  - **Cove:** texto sans y la palabra clave en serif itálica.
  - **Energy:** caja blanca tipo píldora, con la palabra clave en negritas.
  - **M81:** mayúsculas blancas gruesas y la palabra clave dentro de una caja de color (morado).
  - **Arion Pink:** cajas tipo sticker, inclinadas.
  - **"Bold stack"** (el ejemplo de la portada): líneas en cajas blancas apiladas, con la palabra clave en cian.
- **Extras automáticos:** emojis, zooms, b-roll, efectos de sonido, transiciones y una palabra gigante de fondo detrás de la persona (por ejemplo "MOISTURIZE").

## Patrones comunes
1. **La palabra clave siempre se distingue** del resto del subtítulo: por color, caja, itálica o tamaño. Casi nunca es todo el texto igual.
2. **Mezcla de pesos o de fuentes** en una misma línea (sans + serif itálica, o normal + negrita).
3. **Cajas** detrás del texto para que se lea sobre cualquier fondo.
4. **Elementos "hechos a mano"** (flechas, círculos, subrayados) en los estilos educativos.

## Qué tan fuerte es la evidencia
**Débil.** captions.ai no publica datos de retención por estilo. Sus cifras son de marketing:
- "la mayoría del video social se ve sin sonido";
- 20 M de usuarios y 4.7 en la App Store.

Sirve como **catálogo de lo que hoy se ve en el feed**, no como prueba de qué funciona mejor. Lo que sí está medido sigue siendo el informe 11: las cuentas constantes usan subtítulos pequeños, arriba y con pocos cortes.

## Qué tomamos para la v2
- ✅ **Ya lo tenemos:**
  - caja del gancho (fondo amarillo, como el estilo "caja" de M81 y Energy);
  - karaoke suave con palabras clave en color (`#D9480F`);
  - flechas que se dibujan solas (en la línea del estilo Chalk).
- ⏸ **Posible variable para una prueba posterior** (no se mezcla con la prueba actual, para no cambiar dos cosas a la vez):
  - **Subtítulo "clave":** la palabra clave en una caja de color o un poco más grande, al estilo M81 o Bold stack.
  - **Mezcla de pesos:** la palabra clave en negrita o itálica.
- ❌ **No lo tomamos:**
  - Zooms, transiciones y efectos de sonido automáticos, porque van en contra de "pocos cortes y movimiento continuo" (informe 11).
  - La palabra gigante de fondo. Ya la probamos en el 015 y tapaba el dibujo.
  - Estilos de color "golden hour" y similares, porque se alejan de la paleta constante del canal.

## Hashtags y palabras clave (recordatorio)
El mayor efecto viene de la **palabra clave dicha, escrita en pantalla y puesta en la primera línea del texto**. Los hashtags pesan poco, así que usamos 3 en YouTube y como máximo 5 en Instagram. Ver `docs/sistema_v2.md` §8.
