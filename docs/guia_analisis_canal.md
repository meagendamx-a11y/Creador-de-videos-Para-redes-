# Guía para analizar un canal y diseñar su sistema de contenido

Este es el método que seguimos en este repo, del 1 al 11 de diciembre de 2026, para pasar de "hacer videos" a tener un **sistema** de contenido basado en evidencia. Sirve para cualquier canal de videos cortos. Abajo hay un **prompt listo para copiar** en otra sesión de Claude Code.

---

## Qué aprendimos aquí (para no repetir errores)
- **Las cuentas que rinden parejo** (no las de un solo viral) comparten un patrón:
  - la voz arranca en el segundo 0;
  - la primera frase nombra a quien mira;
  - duran 60–75 s;
  - tienen pocos cortes y movimiento continuo;
  - los subtítulos son pequeños y van en el tercio superior;
  - el mundo visual se reconoce en la portada.
- **Lo que no funcionó:**
  - las palabras gigantes en pantalla (tapan el dibujo);
  - la regla de "un cambio cada 1.5 s";
  - medio segundo de silencio al inicio;
  - las imágenes de baja resolución.
- **Los hashtags pesan poco.** Lo que funciona es la palabra clave dicha en la voz, escrita en pantalla y puesta en la primera línea del texto.
- **Mide la consistencia:** la mediana de vistas por cuenta y (guardados + compartidos)/1000, no el video más visto.
- **Prueba una variable por comparación.** Por ejemplo, el mismo audio con dos formatos, o el mismo guion con dos ganchos. Mide a las 48 h y a los 7 días.
- **Versiona el sistema:**
  - se prueban 10–15 videos;
  - se analizan;
  - se escribe la versión siguiente en `docs/versiones.md`.

---

## Prompt para copiar en la otra sesión
Rellena lo que va entre corchetes y pégalo como primer mensaje.

```
Quiero que diseñes, con evidencia, el SISTEMA de contenido de mi canal: qué videos crear, con qué ganchos,
qué títulos, qué temas, qué edición y cómo medir. No quiero ajustes sueltos; quiero un sistema que luego
probemos por versiones.

## Contexto
- Canal: [NOMBRE] · Nicho: [NICHO] · Público: [PÚBLICO, PAÍS, EDAD] · Plataformas: [YouTube Shorts / TikTok / Reels]
- Objetivo del canal: [p. ej. llevar gente a mi negocio sin publicidad directa]
- Cómo produzco hoy: [voz IA / mi cara / personaje / stock / editor que uso]
- Presupuesto para Apify: tope de [US$3]. Apify ya está conectado en este entorno (api.apify.com, lo inyecta
  el proxy). Nunca me pidas claves por chat; si falta una credencial, usa request_credential.
- Videos de referencia que me gustan (analízalos a fondo): [4–5 LINKS]
- Mis videos publicados y sus métricas: [LINKS + vistas, % visto vs. deslizado, % visto promedio, likes,
  compartidos, guardados] (si no las tengo, dime cuáles sacar de YouTube Studio / TikTok Studio / Insights).

## Cómo quiero que trabajes
- Responde en español. Ve paso a paso, con el mínimo presupuesto. Primero lee el repo (README, CLAUDE.md, docs).
- Cada afirmación lleva una etiqueta: [V] verificado con datos que tú mediste, o [I] inferencia. Cita la fuente.
- El material de terceros (videos, miniaturas, fotogramas) se usa solo para estudio local: ponlo en una carpeta
  ignorada por git y no lo versiones.
- Antes de un cambio grande al repo, explícame las opciones y espera mi aprobación. Haz commit y push por bloques.

## Fase 1 · Mis videos de referencia (los 4–5 links)
Para cada uno:
- Descárgalo con `yt-dlp --js-runtimes node`.
- Transcríbelo con marcas de tiempo por palabra (faster-whisper).
- Detecta los cortes de escena con ffmpeg (`select='gt(scene,0.25)'`).
- Saca fotogramas a 0 s, 1 s, 3 s y cada 10 s.

Mide:
- duración y palabras por minuto;
- la frase exacta de los primeros 3 s y su tipo de gancho;
- la estructura del guion por bloques: gancho → giro → por qué → ejemplo → cierre;
- cortes por minuto y tipo de movimiento: zoom, stickers, b-roll o cara;
- tamaño y posición de los subtítulos, qué texto aparece en pantalla y la paleta de color;
- música y efectos de sonido, el CTA y el título y la descripción originales.

Entrégalo como una tabla comparativa, más "qué tienen en común" y "qué los distingue".

## Fase 2 · Tendencias con Apify (respeta el tope de presupuesto)
- **Antes de correr cada actor**, verifica en la Apify Store su nombre y su precio por resultado. Estima el costo y avísame.
- **Qué buscar:** 3–5 búsquedas o hashtags del nicho, más los perfiles de las cuentas de referencia y de 5–10 competidores. Por ejemplo, TikTok con `clockworks/tiktok-scraper`, y actores equivalentes para Instagram Reels y YouTube.
- **Calcula por cuenta:**
  - mediana de vistas;
  - (guardados + compartidos)/1000;
  - seguidores;
  - frecuencia de publicación y duración típica.
- **Separa** las "cuentas constantes" (mediana alta) de las que tienen "un viral suelto".
- **De las 3–4 cuentas constantes:** descarga 2–3 videos y analízalos como en la fase 1.
- **Demanda de búsqueda:**
  - el autocompletado de Google en suggestqueries.google.com;
  - el de YouTube;
  - pytrends.

  Sirve para saber qué temas y qué palabras busca la gente.
- **Guarda los datos crudos** en `investigacion/datos/` y escribe un informe numerado en `investigacion/`.

## Fase 3 · Síntesis: el sistema v1 (documento `docs/sistema_v1.md`)
1. **Formatos:** duraciones y mezcla, por ejemplo mitad largos de 55–75 s y mitad cortos de 20–30 s para probar ganchos.
2. **Ganchos:**
   - 4 tipos con 3 ejemplos cada uno, escritos para mi nicho;
   - la regla de que la voz arranque en el segundo 0;
   - cómo se ve el primer cuadro.
3. **Fórmula de guion:** bloques con sus segundos y su número de palabras, más una lista de muletillas de IA prohibidas, como "no es X, es Y".
4. **Títulos y textos:**
   - los patrones de título que funcionan en mi nicho;
   - la palabra clave al inicio;
   - la primera línea de la descripción;
   - de 3 a 5 hashtags.
5. **Temas:** una lista de 20, ordenada por demanda de búsqueda y por rendimiento en las cuentas constantes.
6. **Edición:**
   - zonas seguras en 1080×1920: la barra de arriba, los botones de la derecha y la descripción de abajo;
   - el estilo, el tamaño y la posición de los subtítulos;
   - el ritmo, el tipo de movimiento, la paleta y las tipografías;
   - un guion visual (tabla de tiempo, imagen y texto en pantalla) que acompañe cada guion.
7. **Portadas y miniaturas:** plantilla y zonas seguras (recorte 3:4 de la cuadrícula del perfil).
8. **Publicación:** horarios y frecuencia.
9. **Métricas y metas:**
   - % vistas vs. deslizados, que mide el primer cuadro;
   - % visto promedio;
   - (guardados + compartidos)/1000;
   - seguidores/1000.
10. **Riesgos:** reglas de la plataforma, monetización y temas sensibles.

Si en el repo hay prompts para generar imágenes o videos (Gemini, etc.), reescríbelos conforme al sistema y ponlos en un archivo.

## Fase 4 · Plan de pruebas
- **Diseña rondas** en las que cada comparación cambie UNA sola cosa: formato viejo frente a nuevo con el mismo audio, el mismo guion con dos ganchos, o largo frente a corto.
- **Arma un calendario** de 1–2 semanas.
- **Usa una plantilla** de métricas a 48 h y a 7 días.
- **Regla de decisión:** una opción gana con al menos 30% más vistas sin perder retención; si empatan, se elige la opción más barata.
- **Crea `docs/versiones.md`** para registrar qué probamos, qué aprendimos y qué cambia en la versión siguiente.

## Entregables al final de cada fase
- Un resumen corto en el chat: hallazgos, qué propones y qué necesitas que yo decida.
- Los documentos en el repo, con commit y push.
- Que no avances a la fase siguiente sin mi visto bueno.
```

---

## Consejos al usarlo
- **Pasa tus métricas reales** desde el inicio, aunque sean pocas. Sin línea base no se puede comparar.
- **Elige referencias del mismo formato** que puedes producir. Si no vas a salir a cámara, no elijas solo cuentas de gente hablando.
- **Si el presupuesto de Apify se acaba,** se puede seguir con yt-dlp y el autocompletado, que son gratis, aunque con menos datos.
- **Cuida la calidad de las imágenes:** genéralas en alta resolución (al menos 1024 px) y en una biblioteca reutilizable. Las imágenes chicas se ven feas en el video.
