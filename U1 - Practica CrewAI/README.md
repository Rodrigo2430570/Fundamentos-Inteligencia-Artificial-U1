# Práctica 05 · Investigación con CrewAI

**Fundamentos de Inteligencia Artificial · Unidad 1 · Universidad Politécnica de Victoria**

La práctica investiga qué modelos de IA pequeños pueden evaluarse en proyectos educativos. El ejemplo compara las fichas técnicas de Gemma 3, Qwen3-0.6B y SmolLM3-3B, y propone cómo medir su desempeño al resumir apuntes o clasificar preguntas en español.

## Flujo de trabajo

1. Se cargan tres fichas del catálogo local o hasta cinco resultados de Serper.
2. El **analista de fuentes** identifica los hallazgos, los vincula con citas numeradas y distingue las aplicaciones propuestas.
3. El **redactor técnico** recibe las fichas mediante `context=[analizar]` y las convierte en un informe con una propuesta de evaluación. `Process.sequential` ejecuta las tareas en ese orden.
4. El programa comprueba los identificadores de las citas, añade los enlaces tomados de las fuentes de entrada y guarda `fichas.md` e `informe.md` en `salidas/`, dentro de una carpeta por ejecución.

## Vista previa sin instalaciones

Abre una terminal en la carpeta de esta práctica y ejecuta el siguiente comando. Funciona con la biblioteca estándar de Python, usa el catálogo local y genera los dos archivos con respuestas preparadas.

```powershell
python main.py
```

## Demostración con CrewAI

Este modo ejecuta los dos agentes en CrewAI con un adaptador determinista. El adaptador comprueba que el analista recibió los fragmentos y que el redactor recibió las fichas de la primera tarea. No requiere Ollama, una clave ni un modelo descargado.

En Windows, crea el entorno con Python 3.12 desde PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py --modo crew-demo
```

En Linux, usa el intérprete `python3.12` para crear el entorno.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py --modo crew-demo
```

### Evidencia de la práctica

La demostración se ejecutó en Windows con Python 3.12 y CrewAI 1.15.22. Los archivos incluyen las citas y la modalidad usada. La salida de terminal registra el orden de las tareas.

- [Informe de investigación](evidencia/informe.md)
- [Fichas del analista](evidencia/fichas.md)
- [Salida de terminal](evidencia/ejecucion.txt)

## Ejecución con Ollama y Serper

Si ya tienes un servidor Ollama activo con los modelos disponibles, añade `--modo ollama`. El programa usa `http://localhost:11434`, `llama3.1` para el analista y `phi4-mini` para el redactor. Se pueden cambiar con `OLLAMA_URL`, `OLLAMA_MODELO_ANALISTA` y `OLLAMA_MODELO_REDACTOR`. Los modelos se seleccionan por el nombre que muestra `ollama list`.

```powershell
.\.venv\Scripts\python.exe main.py --modo ollama
```

Para consultar Serper, define `SERPER_API_KEY` en el entorno y agrega `--fuentes serper`. `--tema` permite cambiar la consulta en ese modo.

```powershell
.\.venv\Scripts\python.exe main.py --modo ollama --fuentes serper --tema "Modelos de IA pequeños para proyectos educativos"
```

En Linux, cambia el intérprete a `.venv/bin/python`. `--salida` permite elegir la carpeta donde se guardan las ejecuciones.

## Ejecución programada en Linux

`bash ejecutar.sh --modo crew-demo` prueba el lanzador que se puede usar desde `cron`. Escribe en `cron.log` y usa `flock` para mantener una sola ejecución del lanzador a la vez. El siguiente ejemplo usa el catálogo local y corre de lunes a viernes a las 8:00 al agregarlo al `crontab` de Linux con la ruta real del proyecto.

```cron
0 8 * * 1-5 /bin/bash "/ruta/05-practica-crewai/ejecutar.sh" --modo crew-demo
```

El tema, las fichas y la propuesta de evaluación se elaboraron para esta versión. La organización de la actividad se tomó de la [práctica de referencia de la unidad](https://github.com/cesar-upv/2430233_FUNDAMENTOS_IA_UNIDAD_1/tree/main/05-practica-crewai). [Documentación de CrewAI para el adaptador de modelo](https://docs.crewai.com/en/learn/custom-llm) · [API de Ollama](https://docs.ollama.com/api/chat) · [Serper](https://serper.dev/).
