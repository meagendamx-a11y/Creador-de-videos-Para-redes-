# Ganchos, estructura y formatos que funcionan · Instagram, diciembre de 2026

## Fuentes
- **4 videos de referencia** que compartió el fundador: el del antidepresivo y el jardinero, el de "flojos pero ambiciosos", el de "las personas que se enojan fácilmente" y el de "¿por qué los papás son tan celosos con sus hijas?". Se transcribieron y se analizaron sus fotogramas.
- **Apify, Instagram:**
  - 160 reels de 8 hashtags (#psicologia, #saludmental, #ansiedad, #terapia, #psicologo, #autoestima, #relacionessanas, #sobrepensar).
  - 115 reels recientes de 10 cuentas del nicho, comparados contra la mediana de cada cuenta (outliers).
  - Costo: $0.74.
- **Primeros 12 s transcritos y fotogramas** en 0, 1 y 3 s de los 14 reels recientes más vistos.
- Datos: `datos/tendencias_2026_12/ig_*`. Los videos de terceros quedan solo en local (`referencias_visuales/ig_videos/`, en .gitignore).

## 1. El primer segundo
Los 14 reels más vistos cumplen al menos 2 de estas 3 condiciones **en el cuadro 0**:

1. **Texto en pantalla que ya promete algo**: "4 años de terapia en menos de 60 s", "8 señales de que estás por colapsar", "10 cosas que parecen normales pero son respuestas a traumas", "FUNCIONA ASÍ (desde siempre)".
2. **Algo ya está en movimiento**: un ojo que se abre, alguien escribiendo en el espejo, el personaje gritando. Ninguno empieza quieto.
3. **La voz arranca en la primera sílaba**, sin silencio. La primera frase nombra a la persona o su problema: "Las personas que se enojan fácilmente…", "La psiquiatra me ha recetado un antidepresivo…", "Yo tratando de apagar mi mente…".

> Esto choca con nuestra regla actual de **0.6 s de silencio al inicio** (desde el 006). Ver la propuesta 1.

## 2. Fórmulas de gancho con más vistas
| Fórmula | Ejemplo real (vistas) | Versión para nosotros |
|---|---|---|
| **"Las personas que…" + explicación** | "Las personas que se enojan fácilmente…" (2.8 M; cuenta con mediana de 560 mil) | "Las personas con apego evitativo no te buscan porque…" |
| **Resumen con número** | "4 años de terapia en menos de 60 segundos" (9 M y una copia en portugués de 2.7 M) | "3 cosas que aprendí en terapia y nadie te dice" |
| **Pregunta que duele** | "¿Por qué te pasan siempre las mismas cosas?" (17 M; x8,300 sobre su mediana) | "¿Por qué te atraen las personas que no te buscan?" |
| **Contraste de la vida diaria** | "Al jefe le sonríes. A tu madre le contestas mal. ¿Por qué?" (2.2 M) | "Con extraños eres amable. Con tu pareja explotas. ¿Por qué?" |
| **POV con humor** | "Yo intentando dormir y mi cerebro sacando pendientes de hace 5 años" (6.5 M en 8 s) | POV de 8–10 s con El Observador |
| **Historia con metáfora** | Antidepresivo → un jardinero que riega neuronas (1.7 M; 85 s) | Explicar procesos lentos (terapia, duelo) con una sola metáfora visual |

**Lo que menos funcionó en las mismas cuentas:** frases sueltas sin tensión ("Deja de aparentar"), horóscopos psicológicos ("nacer en diciembre…") y llamadas a vender ("comenta HILOS").

## 3. La estructura de los 4 videos de referencia
| | Gancho (0–3 s) | Desarrollo | Cierre |
|---|---|---|---|
| **Enojo (52 s)** | Etiqueta de identidad + explicación del cuerpo ("sistema nervioso en peligro constante") | Causa (infancia) → lo que hay debajo (dolor, miedo, agotamiento). **Corte visual cada 1–1.5 s** y una palabra clave en pantalla | CTA de seguir. Débil y manipulador; **no copiar** |
| **Antidepresivo (85 s)** | Situación personal concreta + expectativa ("a ver por dónde me entra la felicidad") | Expectativa graciosa (confeti) → realidad (jardinero) → diario por días y semanas | **Remate con metáfora**: "la cabeza no es un interruptor, es un huerto". Cierra el círculo del inicio |
| **Papás celosos con sus hijas (59 s)** | Pregunta de la vida diaria + **bucle abierto**: "La ciencia tiene una respuesta y empieza el día en que ella nace" | Dato con número visible (frasco de testosterona con "−¼", "600+ hombres") → segundo estudio → causa evolutiva. Siluetas animadas; escena nueva cada 2–3 s; subtítulo con la palabra clave resaltada | Reencuadre que quita culpa ("no son celos de dueño…") + **límite sano** ("cuidarla no es encerrarla") + remate con humor para que lo envíen |
| **Flojos ambiciosos (7 min, YouTube)** | Título-identidad + personaje con nombre ("Este es Palitos") | Validación ("no estás roto") → 5 razones numeradas con un estudio cada una → pasos | Plan práctico. Es un formato largo para YouTube |

**Lo que comparten:**
1. Personaje constante (Palitos, el chico del suéter).
2. Una sola idea por video.
3. Validación antes de explicar ("no estás roto").
4. Base científica dicha en simple ("una psicóloga estudió esto…").
5. Ritmo visual alto: la imagen cambia cada 1–2 s.

## 4. Formato visual: lo que nos falta
- **Ritmo:** en nuestros videos la escena cambia cada 3–4 s; en los de referencia, cada 1–2 s. No hace falta cortar: dentro de una toma continua podemos pedirle a Gemini **una acción o un ícono nuevo cada 1.5–2 s**.
- **Palabra clave en pantalla grande:** ya tenemos subtítulos con resaltado. Falta **una palabra gigante en momentos clave** (como "NERVIOSO" o "ESTRECHA" en el video del enojo).
- **Metáforas visuales:** el jardinero en el cerebro, el tigre que representa el peligro, el cerebro con candado. Esto es justo lo que la animación hace mejor que un psicólogo hablando a cámara, y es nuestra ventaja.
- **Duración:** los reels de 15–30 s tuvieron la mediana más alta de la muestra (9.4 M, pero solo n=4). Los de 45–90 s con historia se guardan y se comparten mucho. Recomendación: **20–30 s por defecto** y un formato historia de **45–60 s** de vez en cuando.

## 5. Hashtags y SEO en Instagram
- **Límite de 5 hashtags por publicación** desde diciembre de 2025, según reportes de prensa. En la muestra, casi todos los posts recientes usan exactamente 5.
- **Los hashtags no dan alcance:** Mosseri dice que sirven para la búsqueda, no para distribuir. En la muestra, los reels con 0 hashtags tienen una mediana parecida a los que usan 4–7 (1.6 M frente a 1.5 M).
- **Lo que sí pesa** (Mosseri, 2025): **tiempo de visualización**, **"me gusta" por alcance** y **envíos por mensaje privado por alcance**. Los envíos son la señal más ligada al alcance fuera de los seguidores.
- **SEO práctico:**
  - La palabra que la gente busca va en la primera línea de la descripción, en el texto de pantalla y dicha en voz durante los primeros 3 s (Instagram transcribe el audio).
  - Usar 3–5 hashtags específicos del tema y no genéricos.

## 6. Implicaciones (resumen)
1. El gancho vive en el **cuadro 0**: texto con una promesa, movimiento y voz inmediata.
2. Guiones con fórmula: **gancho de identidad o pregunta → validación → 1 explicación con base → 1 acción concreta → remate**.
3. Pedirle a Gemini un cambio visual cada 1.5–2 s y metáforas visuales.
4. Optimizar para **que lo envíen**: cierres del tipo "envíaselo a quien…", con un motivo real y no por pedirlo nada más.
5. Portada con una **promesa honesta y específica**, al estilo MrBeast pero sin engañar: lo que dice la portada pasa en el video.
