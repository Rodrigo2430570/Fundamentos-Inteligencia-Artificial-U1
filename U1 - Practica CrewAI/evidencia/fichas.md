> Ejecución: CrewAI con respuestas de prueba, sin modelo generativo. Fuentes: catálogo local.

# Fichas de investigación

### [1] Gemma 3 — ficha técnica de Google

**Evidencia.** La variante Gemma 3 de 1B admite texto como entrada y salida. Las variantes de 4B, 12B y 27B también admiten imágenes como entrada.

**Aplicación propuesta.** Si el ejercicio consiste en resumir apuntes de texto, 1B es un candidato inicial. Si se van a interpretar imágenes de apuntes, la modalidad cambia y hay que elegir una variante compatible.

### [2] Qwen3-0.6B — ficha del equipo Qwen

**Evidencia.** La ficha describe una variante de 0.6 mil millones de parámetros con un contexto de 32 768 tokens y modos con y sin razonamiento.

**Aplicación propuesta.** Se puede probar en la clasificación de preguntas cortas por tema. Conviene medir cuántas etiquetas coinciden con una clave revisada por el equipo.

### [3] SmolLM3-3B — ficha del equipo de Hugging Face

**Evidencia.** SmolLM3 tiene 3 mil millones de parámetros. Su ficha incluye al español entre los seis idiomas con soporte nativo y publica detalles de entrenamiento.

**Aplicación propuesta.** Es un candidato para comparar resúmenes en español. La evaluación puede revisar si cada resumen conserva las ideas principales del texto original.

## Referencias

- [1] Gemma 3 — ficha técnica de Google — <https://gemma.ai/models/gemma-3/>
- [2] Qwen3-0.6B — ficha del equipo Qwen — <https://huggingface.co/Qwen/Qwen3-0.6B>
- [3] SmolLM3-3B — ficha del equipo de Hugging Face — <https://huggingface.co/HuggingFaceTB/SmolLM3-3B>
