# 11 · Cuentas constantes de psicología en TikTok (dic-2026)

Fecha: 11-dic-2026. Esta investigación es la base del **sistema v2** (`docs/sistema_v2.md`).
**Leyenda:** [V] dato medido · [I] inferencia o juicio.

## Pregunta
¿Qué hacen las cuentas de psicología en español que rinden **parejo**, y no solo las que tuvieron un video viral suelto?

## Método
- **Datos de las cuentas** [V]
  - Últimos 15 videos de 8 cuentas, sacados con Apify (`clockworks~tiktok-scraper`, USD 0.45).
  - Las cuentas se eligieron entre las que salieron arriba en las búsquedas del informe 10.
  - Datos crudos: `datos/tendencias_2026_12/tiktok_cuentas_ref_raw.json`.
- **Métrica principal** [V]
  - **Mediana** de vistas de esos 15 videos (no el máximo).
  - También se midió la mediana de **(guardados + compartidos) por cada 1000 vistas**.
- **Análisis de videos** [V]
  - Se descargaron 4 de los videos más vistos, solo para estudio local (en `.gitignore`).
  - Se transcribieron con faster-whisper.
  - Los cortes de escena se detectaron con ffmpeg (umbral 0.25).
  - Se tomaron fotogramas en varios segundos.
- **Límites**
  - Son 15 videos por cuenta, de una sola plataforma.
  - Las vistas dependen de la antigüedad del video.
  - La relación entre estilo y rendimiento es correlacional.

## Resultados por cuenta [V]
| Cuenta | Seguidores | Mediana de vistas | Mín.–máx. | Duración | (Guard.+comp.)/1000 |
|---|---|---|---|---|---|
| @psicologo_nicolassalcedo | 184k | **1,200,000** | 7k–6.9M | 71 s | **39.6** |
| @wise.ish110 | 264k | 310,200 | 53k–3.9M | 67 s | 22.8 |
| @situacciones | 468k | 302,900 | 69k–2.0M | 65 s | 21.7 |
| @focaexplica | 461k | 226,400 | 30k–1.5M | 61 s | 32.7 |
| @ironicamente.cuerda | 571k | 49,900 | 4k–8.3M | 299 s | 34.4 |
| @vinklx | 76k | 19,700 | 3k–1.2M | 76 s | 34.7 |
| @kitparaelcorazon | 834k | 8,630 | 3k–375k | 67 s | 13.6 |
| @mentalillos | 314k | 5,978 | 2k–678k | 75 s | 26.1 |

**Cómo es cada sistema visual** [V, visto en las portadas y los fotogramas]
- **Salcedo:**
  - personas 2D planas sin rostro en escenas cotidianas (pareja, familia, amigos), con luz de atardecer y la misma paleta;
  - zoom lento;
  - pantalla dividida con etiquetas ("amor | apego");
  - subtítulos pequeños arriba.
- **wise.ish:**
  - una sola figura naranja con aureola (el "tú") sobre fondo negro;
  - el concepto en 2 palabras grandes en naranja;
  - íconos que aparecen.
- **focaexplica:**
  - siempre la misma foca con moño, recortada sobre fondo blanco;
  - collage tipo meme: stickers, flechas rojas, globos y listas;
  - serie con nombre fijo ("X, explicado con focas (manual para…)");
  - tono con humor y dato real.
- **situacciones:**
  - imagen neón y 1 palabra;
  - serie "Según la psicología…".
- **kitparaelcorazon y mentalillos:**
  - estilo variable y títulos gritones;
  - **tienen muchos seguidores, pero rinden poco por video**.

## Estructura de los videos analizados [V]
| Video | Duración | Cortes | Primeros 3 s |
|---|---|---|---|
| Salcedo (6.9M) | 67 s | 7 (uno cada ~10 s) | "Si alguien está realmente enamorado de ti, su mayor miedo es hacerte daño…" |
| Salcedo (6.4M) | 67 s | 5 (uno cada ~13 s) | "Estar con una persona que tuvo que madurar muy rápido puede verse así." |
| wise.ish (3.9M) | 70 s | casi ninguno | "Según la psicología, las personas que permanecen en silencio cuando algo les molesta o les duele…" |
| focaexplica (1.5M) | 61 s | 18 (uno cada ~3.4 s, collage) | "La fase folicular, explicado con focas. Si notas que tu foca hoy se despertó con una sonrisa…" |

**Patrones**
1. **La voz arranca en el segundo 0** con una frase que **nombra a quien mira**, o a alguien cercano. [V]
2. **Sigue la misma estructura:** frase de identidad → giro o contraste → por qué, con un concepto con nombre ("retirada emocional", "apego") → una frase paralela fácil de recordar ("Una quiere protegerte, la otra retenerte") → validación → cierre que regresa al inicio. [V]
3. **El ritmo visual no depende de cortes de cámara.** Viene de movimiento continuo: zoom lento, íconos y stickers que aparecen y pantalla dividida. [V] Esto corrige la regla v1 de "un cambio cada 1.5–2 s dentro de la toma".
4. **Subtítulos pequeños** (1–3 palabras), en el tercio medio-alto. Ninguna cuenta usa palabras gigantes. [V]
5. **Se comparte lo que habla de otra persona** ("estar con alguien que…"): la gente se lo manda a esa persona. En Instagram los envíos son la señal principal (Mosseri; ver informe 10). [I]
6. **Lo que más distingue a las cuentas constantes es un mundo visual que se reconoce en la portada**, más que lo bonito del dibujo. [I, coincide con el informe 06]

## Duración en las búsquedas (informe 10, 84 TikToks) [V]
| Duración | Mediana de vistas | Videos en la muestra |
|---|---|---|
| 15–30 s | 1.7k | 4 (muestra pequeña) |
| 30–60 s | 584k | 12 |
| 60–120 s | 461k | 45 |

## Implicaciones (aplicadas en el sistema v2)
- Formato principal de 55–75 s y cortos de 20–30 s **solo para probar ganchos**.
- Patrón tipo collage (como @focaexplica) con nuestra protagonista fija, **La Observadora**.
- Voz desde el cuadro 0, título fijo con el tema, pregunta gancho en los primeros 3 s y subtítulos discretos.
- Se mide **(guardados + compartidos)/1000** con una meta de ≥ 20 (referencias: 22–40).
