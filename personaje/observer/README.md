# Personaje oficial: "El Observador" (The Observer · Simple)

**Decisión del fundador (18-nov-2026):** nuestro personaje es el concepto *The Observer (Simple)* generado con Gemini. Así se ve en la referencia:
- `referencia_gemini_conceptos_observer.jpg`: hoja de expresiones y poses (pensativo, curioso con lupa, empático, asombrado, confundido, reflexivo con libreta). **Es la referencia canónica.**
- `referencia_gemini_12_conceptos.jpg`: primera hoja de 12 conceptos. Es el #10.

## Elenco v2 (decisión del fundador, 11-dic-2026)
| Personaje | Uso | Referencia |
|---|---|---|
| **La Observadora** | **Protagonista** de todos los videos v2 | `referencia_gemini_observadora.jpg` y la biblioteca `personaje/biblioteca_poses/observadora/` |
| **El Observador** | En escenas de pareja, o cuando el tema pide un personaje hombre | `referencia_gemini_conceptos_observer.jpg` y `personaje/biblioteca_poses/observador/` |

> En la v1 (18-nov) era al revés: El Observador era el personaje por defecto. Ver `docs/versiones.md`.

La Observadora tiene el mismo cuerpo y estilo que El Observador (blanco cálido, línea gris suave, ojos de punto separados, cejas cortas). En la v2 es **un poco más neutra, pero femenina**:
- **bob a la altura del mentón con fleco corto**;
- **suéter liso color avena** (`#E9DFCF`);
- **sin pestañas marcadas ni rubor**;
- sin bufanda.

Ficha para Gemini: `personaje/biblioteca_poses/PROMPTS_POSES.md`.
**Regla:** comparten proporciones, colores, línea y estilo de cara. Solo cambian el pelo y la ropa.

## Por qué este personaje
| Razón | Evidencia (ver `investigacion/`) |
|---|---|
| Es "alguien" sin edad, género ni etnia: cualquiera se ve reflejado | La gente premia sentirse identificada y validada (informe 03). SilverCloud y Headspace diseñan así (01, 06) |
| Transmite calma y cuidado, tipo "abrazable" (la misma lógica de diseño que Baymax) | Encaja con el tono de salud mental; ayuda a reducir el estigma |
| Cuenta la historia con el cuerpo y un objeto (lupa, libreta, flor), sin depender del texto | Las miniaturas que mejor funcionan muestran un personaje con una emoción y un objeto que cuenta el tema (02) |
| "Observador" coincide con el formato ganador: "La psicología de las personas que…" | Hueco en Shorts en español (02, 04) |
| Formas simples: se anima por código, es consistente y gratis | La consistencia es lo que hace que la gente regrese (06) |
| Un solo personaje fijo que no "muta" | Lo que delata contenido de IA genérica es el personaje que cambia (06) |

## Rasgos canónicos (no cambiar sin aprobación)
- Cabeza redonda **separada** del cuerpo, del mismo color. Cuerpo suave tipo pera. Brazos largos y blandos. Piernas cortas con pies redondeados.
- Color base blanco cálido `#FBF8F3`, sombra `#D9D4CC`. Línea gris tinta `#4A4A5C`, delgada y suave.
- Cara: **dos ojos de punto separados**, cejas cortas que hacen casi toda la expresión, boca mínima. Sin nariz, sin pelo, sin ropa (salvo accesorios de escena).
- Personalidad: curioso, observador, empático, algo torpe. **Es un guía de ficción; nunca se presenta como psicólogo.**
- Recursos visuales propios: lupa (observar), burbuja de pensamiento, libreta.

## Riesgos y cómo los cuidamos
| Riesgo | Mitigación |
|---|---|
| Que lo confundan con **Baymax** (Disney/Marvel) | Nunca unir los ojos con una línea. Cabeza separada del cuerpo, nunca un globo. Con cejas y expresión. No es robot |
| Que se vea como el muñeco blanco genérico de stock, o como la cabeza redonda de TheOdd1sOut o Casi Creativo | Personalidad y recursos fijos (lupa, libreta), un estilo de línea propio y, si hace falta, un acento de color distintivo. **Pendiente de decidir:** `variantes.png` muestra opciones como B (bufanda) o un color suave |
| Que Gemini lo dibuje distinto en cada video | Usar siempre la imagen canónica como referencia y la ficha de abajo. Revisar cada pieza contra los rasgos canónicos |

## Reparto del trabajo
- **Claude:** diseño (hoja de modelo, versión vectorial, escenarios, miniaturas, guía de estilo), guiones y revisión de consistencia.
- **Gemini:** generación de video y animación a partir de la referencia canónica (`PROMPTS_GEMINI.md`).
