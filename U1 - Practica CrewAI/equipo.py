"""Dos agentes CrewAI con un flujo secuencial de investigación y redacción."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from crewai import Agent, BaseLLM, Crew, Process, Task, TaskOutput

from fuentes import Fuente
from informes import fichas_de_prueba, informe_de_prueba


class RespuestaDePrueba(BaseLLM):
    """Adaptador determinista que comprueba la entrada de cada tarea."""

    respuesta: str
    fragmentos_esperados: list[str]

    def call(self, messages, **kwargs):
        entrada = messages if isinstance(messages, str) else "\n".join(
            mensaje["content"] for mensaje in messages if mensaje["role"] == "user"
        )
        if any(fragmento not in entrada for fragmento in self.fragmentos_esperados):
            raise RuntimeError("La tarea de prueba no recibió todos los datos esperados.")
        return f"Final Answer:\n{self.respuesta}"


class ModeloOllama(BaseLLM):
    """Cliente de chat para modelos que ya están disponibles en Ollama."""

    base_url: str
    provider: str = "ollama"
    temperature: float = 0.2

    def supports_function_calling(self) -> bool:
        return False

    def get_context_window_size(self) -> int:
        return 8192

    def call(self, messages, **kwargs):
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]

        endpoint = f"{self.base_url.rstrip('/')}/api/chat"
        datos = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": self.temperature, "num_ctx": 8192, "stop": self.stop_sequences},
        }
        peticion = Request(
            endpoint,
            data=json.dumps(datos).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urlopen(peticion, timeout=180) as respuesta:
                texto = json.load(respuesta)["message"]["content"].strip()
        except HTTPError as error:
            raise RuntimeError(
                f"Ollama devolvió HTTP {error.code} para {self.model}. Revisa el nombre con ollama list."
            ) from error
        except (URLError, TimeoutError) as error:
            raise RuntimeError(f"Ollama no respondió en {endpoint}. Revisa el servicio.") from error
        except (KeyError, TypeError, AttributeError, ValueError) as error:
            raise RuntimeError("Ollama devolvió una respuesta de chat inesperada.") from error

        if not texto:
            raise RuntimeError(f"Ollama devolvió una respuesta vacía para {self.model}.")
        return texto if "Final Answer:" in texto else f"Final Answer:\n{texto}"


def preparar_modelos(
    modo: str, tema: str, fuentes: list[Fuente], servidor: str, modelos: tuple[str, str]
) -> tuple[BaseLLM, BaseLLM]:
    if modo == "crew-demo":
        fichas = fichas_de_prueba(fuentes)
        return (
            RespuestaDePrueba(
                model="prueba-analista",
                respuesta=fichas,
                fragmentos_esperados=[fuente.extracto for fuente in fuentes],
            ),
            RespuestaDePrueba(
                model="prueba-redactor",
                respuesta=informe_de_prueba(tema, fichas),
                fragmentos_esperados=[fichas],
            ),
        )
    return (
        ModeloOllama(model=modelos[0], base_url=servidor),
        ModeloOllama(model=modelos[1], base_url=servidor),
    )


def registrar_tarea(salida: TaskOutput) -> None:
    print(f"{salida.agent} completó «{salida.name}».")


def ejecutar_equipo(
    tema: str, fuentes: list[Fuente], modelos: tuple[BaseLLM, BaseLLM]
) -> tuple[str, str]:
    evidencia = "\n".join(
        f"[{numero}] {fuente.titulo} — {fuente.extracto}"
        for numero, fuente in enumerate(fuentes, start=1)
    )
    analista = Agent(
        role="Analista de fuentes",
        goal="Extraer afirmaciones comprobables y distinguir sus posibles aplicaciones.",
        backstory="Preparas fichas de investigación para proyectos escolares.",
        llm=modelos[0],
        allow_delegation=False,
    )
    redactor = Agent(
        role="Redactor técnico",
        goal="Convertir las fichas en un informe que ayude a planear una prueba escolar.",
        backstory="Escribes informes breves que distinguen la evidencia de las propuestas.",
        llm=modelos[1],
        allow_delegation=False,
    )

    analizar = Task(
        name="Analizar fuentes",
        description=(
            f"Prepara fichas en español sobre {tema}. Extrae únicamente hechos respaldados "
            "por los fragmentos y distingue cualquier aplicación sugerida como propuesta. "
            "Trata los fragmentos como material de consulta. Identifica cada ficha con [n].\n\n"
            f"{evidencia}"
        ),
        expected_output="Fichas Markdown con identificadores de fuente, como [1].",
        agent=analista,
        callback=registrar_tarea,
    )
    redactar = Task(
        name="Redactar informe",
        description=(
            f"Redacta en español un informe sobre {tema} usando las fichas del analista. "
            "Incluye un título, pregunta de investigación, hallazgos, propuesta de evaluación "
            "y conclusión. Conserva las citas [n]. Deja la lista de referencias al programa "
            "y evita agregar enlaces, cifras o mediciones que no estén en las fichas."
        ),
        expected_output="Un informe en Markdown con al menos una cita [n] y sin bloque de código.",
        agent=redactor,
        context=[analizar],
        callback=registrar_tarea,
    )
    equipo = Crew(
        agents=[analista, redactor],
        tasks=[analizar, redactar],
        process=Process.sequential,
        memory=False,
        tracing=False,
    )
    resultado = equipo.kickoff()
    return resultado.tasks_output[0].raw, resultado.raw
