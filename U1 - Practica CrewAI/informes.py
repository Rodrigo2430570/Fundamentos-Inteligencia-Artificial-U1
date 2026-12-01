"""Respuestas de prueba y referencias verificables de los informes."""

import re

from fuentes import Fuente


def fichas_de_prueba(fuentes: list[Fuente]) -> str:
    return "\n\n".join(
        f"### [{identificador}] {fuente.titulo}\n\n"
        f"**Evidencia.** {fuente.extracto}\n\n"
        f"**Aplicación propuesta.** {fuente.aplicacion}"
        for identificador, fuente in enumerate(fuentes, start=1)
    )


def informe_de_prueba(tema: str, fichas: str) -> str:
    return (
        f"# {tema}\n\n"
        "## Pregunta de investigación\n\n"
        "¿Qué modelo conviene evaluar primero para resumir material de clase o clasificar "
        "preguntas en español con recursos limitados?\n\n"
        "## Hallazgos\n\n"
        f"{fichas}\n\n"
        "## Propuesta de evaluación\n\n"
        "1. Preparar diez preguntas de clase con etiquetas acordadas y dos textos con una lista "
        "de ideas principales, usando materiales sin datos personales.\n"
        "2. Ejecutar cada modelo con las mismas instrucciones y registrar aciertos de clasificación, "
        "ideas conservadas en los resúmenes, tiempo de respuesta y memoria máxima.\n"
        "3. Empezar con un candidato pequeño que acepte la modalidad requerida y comparar "
        "sus resultados con los de otro modelo en el mismo equipo.\n\n"
        "## Conclusión\n\n"
        "Las fichas permiten elegir candidatos por modalidad, tamaño e idioma. "
        "Queda pendiente medir el desempeño en los ejercicios y en el equipo de la práctica."
    )


def con_referencias(texto: str, fuentes: list[Fuente]) -> str:
    ids = list(dict.fromkeys(int(numero) for numero in re.findall(r"\[(\d+)\]", texto)))
    if not ids or any(numero < 1 or numero > len(fuentes) for numero in ids):
        raise RuntimeError("El resultado debe citar identificadores de fuentes válidos, como [1].")
    referencias = []
    for numero in ids:
        fuente = fuentes[numero - 1]
        referencias.append(f"- [{numero}] {fuente.titulo} — <{fuente.url}>")
    return f"{texto.strip()}\n\n## Referencias\n\n" + "\n".join(referencias) + "\n"
