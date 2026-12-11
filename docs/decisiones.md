# Registro de decisiones

Formato: fecha · decisión · por qué · estado.

| Fecha | Decisión | Por qué | Estado |
|---|---|---|---|
| 2026-11-18 | El canal **no** menciona a Agenda PSI en el contenido. El puente es indirecto: link en la bio y temas como costo, cómo elegir psicólogo y la primera sesión | Una plataforma como protagonista rinde poco (un competidor tiene una mediana de 675 vistas). La gente desconfía de la venta | ✅ Decidido |
| 2026-11-18 | Presupuesto mínimo: primero producción gratuita (vector por código), proveedores pagados solo si hace falta | Indicación del fundador | ✅ Decidido |
| 2026-11-18 | Personaje **tipo persona estilizada**, no animal ni objeto | Preferencia del fundador. Que el personaje sea "alguien" ayuda a que la gente se identifique | ✅ Decidido |
| 2026-11-18 | Se descartan Brote, Gota, Piedrita, Nube, Ajolote y los demás animales u objetos | Muy simples para el fundador. Además Psych2Go ya tiene el brote en la cabeza y Pictoline el cerebro con cara | ✅ Decidido |
| 2026-11-18 | El acabado debe ser pulido: líneas de color, degradado suave, sombra interna, luz y escenario | La primera exploración se veía "demasiado simple". La prueba `pulido.png` mostró que el vector gratis puede verse profesional | ✅ Decidido |
| 2026-11-18 | Investigar a fondo antes de diseñar: 6 agentes y Apify (USD 3.74) | Diseñar con evidencia | ✅ Hecho |
| 2026-11-18 | El personaje es guía de ficción; el conocimiento lo firma un psicólogo real con cédula | Política de YouTube del 16-jul-2026 sobre personajes de IA y salud | ✅ Decidido |
| 2026-11-18 | ~~Dirección "Mechón"~~ **descartada por el fundador** (no le gustó). Antes: Dirección de personaje recomendada: **"Mechón"** (rasgo firma que también expresa la emoción) + paleta mexicana + acabado hecho a mano | Benchmark visual (informe 06): solo 3 de 6 direcciones pasan la prueba de silueta; ningún personaje humano del benchmark tiene un rasgo que identifique y exprese a la vez | ❌ Descartado |
| 2026-11-18 | Material de terceros fuera del repo (`.gitignore`) | Derechos de autor | ✅ Hecho. ⚠️ Aún queda en el historial; limpiarlo requiere force push y la aprobación del fundador |

| 2026-11-18 | **Personaje oficial: "El Observador" (The Observer · Simple, generado con Gemini).** Ficha en `personaje/observer/README.md` | Lo eligió el fundador. Es abrazable y calmado (la lógica de Baymax), es "alguien" universal y cuenta historias con el cuerpo y objetos | ✅ Decidido |
| 2026-11-18 | Reparto: Claude hace diseño, guiones y revisión; **Gemini genera el video** a partir de la referencia canónica | Indicación del fundador | ✅ Decidido |
| 2026-11-18 | **Video: empezar con Gemini** (suscripción barata) y guardar las alternativas: Kling, Seedance, Runway, Higgsfield | El personaje nació en Gemini, tiene créditos diarios y la función "Ingredients" para la consistencia. Ver `docs/herramientas_video.md` | ✅ Decidido |
| 2026-11-18 | Flujo de video: imagen fija por escena → imagen a video (Gemini) → Claude arma voz, subtítulos, música y miniatura | Controlar la consistencia antes de gastar en video | ✅ Decidido |
| 2026-11-18 | **Voz: ElevenLabs Starter, clonación instantánea de la voz del fundador.** Texto → audio listo. Opcional: Claude genera el audio vía API si se guarda la clave con el formulario seguro | El fundador quiere solo pasar texto y recibir el audio | ✅ Decidido |
| 2026-11-18 | **Música:** piano suave o ambient, volumen bajo, de la biblioteca de YouTube o de las bibliotecas de TikTok/IG. El fundador descarga las pistas; Claude indica el estilo | Gratis y con bajo riesgo de reclamos. Guardar la licencia de cada pista | ✅ Decidido |
| 2026-11-18 | **Edición: Claude** (clips + voz + música + subtítulos + textos + miniatura). El fundador aprueba guion, imágenes y el video final | Reparto acordado | ✅ Decidido |
| 2026-11-18 | **Elenco:** **El Observador** es el personaje por defecto (neutro, o hombre cuando haga falta). **La Observadora** se usa solo cuando el fundador pida un personaje mujer. Mismo estilo; solo cambian el pelo y la ropa | Indicación del fundador. Las escenas de pareja rinden mucho (informe 07) | 🔁 Reemplazado en v2: La Observadora es la protagonista |
| 2026-11-18 | **Formato de edición fijo** (aprobado con el video 001): 9:16 a pantalla completa, recorte centrado en la persona, personaje subido ~340 px, franja inferior desenfocada para los subtítulos, títulos en caja amarilla arriba, firma al pie, música que baja cuando hay voz. Script: `produccion/editar.py` | Aprobado por el fundador | 🔁 v1 (modo `clips`, sigue disponible). En v2 se usa el modo `collage` |
| 2026-11-18 | **Sin firma en pantalla.** El crédito del psicólogo (nombre y cédula) va solo en la descripción del video | Preferencia visual del fundador. La descripción sigue cumpliendo con mostrar al experto detrás | ✅ Decidido |
| 2026-11-18 | Música: biblioteca compartida en `audio/musica/` con registro obligatorio de licencias (`LICENCIAS.md`). Primera pista: "Calma Suave", generada con ElevenLabs Music | Evitar reclamos de derechos | ✅ Decidido |
| 2026-11-19 | **Nombre del canal: "Psicología Cotidiana"** (corrección del fundador; antes se había anotado "La Psicotidiana" por error). Frase: "Psicología para la vida de todos los días." | Transmite "psicología del día a día, para todos" de forma clara | ✅ Decidido · ⚠️ YouTube rechazó el nombre al crear el canal y propone el identificador @psicologiacotidiana-m9f (el limpio parece reservado). Alternativas: canal de marca, nombre temporal y cambio posterior, o variante (@psicologiacotidianamx libre) |
| 2026-11-19 | Identidad visual: foto de perfil `marca/perfil_1080_cerrado.png`, banner `marca/banner_youtube_Psicologia_Cotidiana_2560x1440.png`, azul cielo `#CFE6F5`, título navy `#2E3A55` con "Cotidiana" en azul `#3F7FB5`, tipografía Nunito | Contraste y diferenciación (sin verde salvia) | ✅ Decidido |
| 2026-11-19 | **Canal de YouTube creado: "Psicología del día a día"** (@psicologiacotidianamx-t7z). La marca visual (banner) se queda como **"Psicología Cotidiana · Psicología para la vida de todos los días"**. Descripciones en `marca/DESCRIPCION_CANAL.md` | Decisión del fundador; YouTube bloqueó "Psicología Cotidiana" como nombre de canal | ✅ Decidido · pendiente: corregir los acentos de "día" en el nombre y buscar un identificador más limpio |
| 2026-11-21 | **Pausa inicial de 0.6 s** antes de la voz en todos los videos nuevos (desde el 006). El 001–005 no se modifican | Al hacer scroll, la gente se pierde las primeras palabras | 🔁 Reemplazado en v2 (voz en el cuadro 0); sigue en los videos v1 |

## v2 · 11-dic-2026 (ver `docs/versiones.md` y `docs/sistema_v2.md`)

| Fecha | Decisión | Por qué | Estado |
|---|---|---|---|
| 2026-12-11 | El canal funciona **por versiones**: se prueban 10–15 videos, se miden y se escribe la siguiente versión en `docs/versiones.md` | Indicación del fundador: un buen sistema desde el principio, mejorado con datos | ✅ Decidido |
| 2026-12-11 | **Formatos: mitad largos de 55–75 s y mitad cortos de 20–30 s** para probar ganchos | Las cuentas constantes publican de 60 a 75 s (informe 11). Los cortos sirven de laboratorio barato | ✅ Decidido por el fundador |
| 2026-12-11 | **Protagonista: La Observadora**, un poco más neutra pero femenina. El Observador aparece en escenas de pareja | El público de salud mental es mayoritariamente femenino según el fundador; se confirmará con las estadísticas de audiencia | ✅ Decidido por el fundador · reemplaza la decisión "Elenco" del 18-nov |
| 2026-12-11 | **Formato visual collage** (patrón de @focaexplica, con identidad propia): fondo claro, poses reutilizables, stickers, flechas, globos y listas | Fue la opción que eligió el fundador; @focaexplica tiene una mediana de 226k y 32.7 guardados+compartidos por cada 1000 vistas | ✅ Decidido por el fundador · reemplaza el "Formato de edición fijo" en la v2 |
| 2026-12-11 | La serie se titula con **el tema** ("APEGO EVITATIVO"). Línea "(manual para…)" solo cuando suene natural | Los personajes ya identifican el canal | ✅ Decidido por el fundador |
| 2026-12-11 | **Tono cálido con un toque de humor**, sin humor en temas de crisis | Indicación del fundador | ✅ Decidido |
| 2026-12-11 | **Primer cuadro:** voz en el cuadro 0, título fijo con el tema y pregunta gancho en caja amarilla durante los primeros 3 s | Todas las cuentas constantes arrancan hablando. La prueba del 015 mejoró mucho el primer cuadro | ✅ Decidido por el fundador |
| 2026-12-11 | **Subtítulos** (los elige Claude a partir de las referencias): arriba, bajo el título, Nunito 64, karaoke suave, palabra clave en naranja | Las referencias usan subtítulos pequeños en el tercio medio-alto; abajo los tapa la app | ✅ Decidido (delegado por el fundador) |
| 2026-12-11 | Se descartan las **palabras gigantes** y la regla de "un cambio cada 1.5–2 s" | Tapaban el dibujo (prueba del 015). Las cuentas constantes cortan poco y retienen con movimiento continuo | ✅ Decidido |
| 2026-12-11 | **Biblioteca de poses** generada una sola vez con Gemini (`personaje/biblioteca_poses/`) y modo collage en el editor (`produccion/collage.py`) | Baja el costo por video a casi cero y mantiene la consistencia | ✅ Aprobado por el fundador |
| 2026-12-11 | **Hashtags: 3–5 específicos**, como etiqueta. La palanca real es la palabra clave dicha en voz, escrita en pantalla y puesta en la primera línea de la descripción | Instagram: neutros o negativos. TikTok: +4 a +11% (correlación). YouTube: 3 arriba del título (informe 10) | ✅ Decidido |
| 2026-12-11 | **Métrica guía: (guardados + compartidos)/1000**, con meta ≥ 20. Se registra en `contenido/metricas_v2.md` | Es la señal que más premian las plataformas; las referencias están entre 22 y 40 | ✅ Decidido |
| 2026-12-11 | **Poses fijas, sin movimiento del personaje.** Solo se animan los elementos (globos, listas, emojis, chat, flechas) y el zoom lento de la escena. Se probó una "respiración" hecha por código (respiración, vaivén y asentir); queda disponible con `"vida": true`. No se usa video de Gemini | El fundador comparó lado a lado y eligió sin movimiento. Ventajas: gratis, el personaje siempre igual, sin cortes | ✅ Decidido por el fundador |
| 2026-12-10 | **Se elimina la línea "(manual para…)"** debajo del título. Queda solo el título con el tema | Al fundador no le gusta | ✅ Decidido por el fundador · reemplaza la regla de "línea manual opcional" |

## Pendientes de decisión del fundador
- Si El Observador lleva un acento distintivo (bufanda, color) para diferenciarse de Baymax y del muñeco de stock. Ver `personaje/observer/variantes.png`.
- Psicólogo responsable de firmar y revisar los guiones.
- Si se limpia el historial de git de imágenes de terceros.
- Consultar a un abogado si el aviso de publicidad de COFEPRIS aplica cuando se promocionen citas.
