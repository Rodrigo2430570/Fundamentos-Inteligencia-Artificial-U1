> Ejecución: CrewAI con respuestas de prueba, sin modelo generativo. Fuentes: catálogo local.

# Modelos de IA pequeños para proyectos educativos

## Pregunta de investigación

¿Qué modelo conviene evaluar primero para resumir material de clase o clasificar preguntas en español con recursos limitados?

## Hallazgos

### [1] Gemma 3 — ficha técnica de Google

**Evidencia.** La variante Gemma 3 de 1B admite texto como entrada y salida. Las variantes de 4B, 12B y 27B también admiten imágenes como entrada.

**Aplicación propuesta.** Si el ejercicio consiste en resumir apuntes de texto, 1B es un candidato inicial. Si se van a interpretar imágenes de apuntes, la modalidad cambia y hay que elegir una variante compatible.

### [2] Qwen3-0.6B — ficha del equipo Qwen

**Evidencia.** La ficha describe una variante de 0.6 mil millones de parámetros con un contexto de 32 768 tokens y modos con y sin razonamiento.

**Aplicación propuesta.** Se puede probar en la clasificación de preguntas cortas por tema. Conviene medir cuántas etiquetas coinciden con una clave revisada por el equipo.

### [3] SmolLM3-3B — ficha del equipo de Hugging Face

**Evidencia.** SmolLM3 tiene 3 mil millones de parámetros. Su ficha incluye al español entre los seis idiomas con soporte nativo y publica detalles de entrenamiento.

**Aplicación propuesta.** Es un candidato para comparar resúmenes en español. La evaluación puede revisar si cada resumen conserva las ideas principales del texto original.

## Propuesta de evaluación

1. Preparar diez preguntas de clase con etiquetas acordadas y dos textos con una lista de ideas principales, usando materiales sin datos personales.
2. Ejecutar cada modelo con las mismas instrucciones y registrar aciertos de clasificación, ideas conservadas en los resúmenes, tiempo de respuesta y memoria máxima.
3. Empezar con un candidato pequeño que acepte la modalidad requerida y comparar sus resultados con los de otro modelo en el mismo equipo.

## Conclusión

Las fichas permiten elegir candidatos por modalidad, tamaño e idioma. Queda pendiente medir el desempeño en los ejercicios y en el equipo de la práctica.

## Referencias

- [1] Gemma 3 — ficha técnica de Google — <https://gemma.ai/models/gemma-3/>
- [2] Qwen3-0.6B — ficha del equipo Qwen — <https://huggingface.co/Qwen/Qwen3-0.6B>
- [3] SmolLM3-3B — ficha del equipo de Hugging Face — <https://huggingface.co/HuggingFaceTB/SmolLM3-3B>
