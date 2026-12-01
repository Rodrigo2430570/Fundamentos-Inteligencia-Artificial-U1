"""Punto de entrada para la práctica de investigación."""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

from fuentes import buscar_serper, cargar_catalogo
from informes import con_referencias, fichas_de_prueba, informe_de_prueba


PROYECTO = Path(__file__).resolve().parent
MODOS = {
    "vista-previa": "Vista previa de Python",
    "crew-demo": "CrewAI con respuestas de prueba, sin modelo generativo",
    "ollama": "CrewAI con modelos de Ollama",
}


def main() -> int:
    argumentos = argparse.ArgumentParser(description="Genera fichas de investigación y un informe Markdown.")
    argumentos.add_argument("--modo", choices=MODOS, default="vista-previa")
    argumentos.add_argument("--fuentes", choices=["archivo", "serper"], default="archivo")
    argumentos.add_argument("--tema", help="Tema de la consulta cuando se usa Serper.")
    argumentos.add_argument("--salida", type=Path, default=PROYECTO / "salidas")
    opciones = argumentos.parse_args()

    if opciones.fuentes == "serper" and opciones.modo != "ollama":
        argumentos.error("--fuentes serper requiere --modo ollama.")
    if opciones.tema is not None and (opciones.fuentes != "serper" or not opciones.tema.strip()):
        argumentos.error("--tema requiere un texto y --fuentes serper.")

    try:
        tema, fuentes = cargar_catalogo(PROYECTO / "datos" / "fuentes.json")
        if opciones.fuentes == "serper":
            tema = opciones.tema.strip() if opciones.tema else tema
            fuentes = buscar_serper(tema)

        modo = MODOS[opciones.modo]
        origen = "catálogo local" if opciones.fuentes == "archivo" else "Serper"
        print(f"Tema: {tema}")
        print(f"Modo: {modo}.")
        print(f"Fuentes: {len(fuentes)} ({origen}).")

        if opciones.modo == "vista-previa":
            fichas = fichas_de_prueba(fuentes)
            informe = informe_de_prueba(tema, fichas)
        else:
            os.environ["OTEL_SDK_DISABLED"] = "true"
            os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
            try:
                from equipo import ejecutar_equipo, preparar_modelos
            except ModuleNotFoundError as error:
                if error.name != "crewai":
                    raise
                raise RuntimeError("Instala requirements.txt en un entorno de Python 3.11 o 3.12.") from error

            servidor = os.environ.get("OLLAMA_URL", "http://localhost:11434")
            modelos = (
                os.environ.get("OLLAMA_MODELO_ANALISTA", "llama3.1"),
                os.environ.get("OLLAMA_MODELO_REDACTOR", "phi4-mini"),
            )
            proveedores = preparar_modelos(opciones.modo, tema, fuentes, servidor, modelos)
            fichas, informe = ejecutar_equipo(tema, fuentes, proveedores)

        nota = f"> Ejecución: {modo}. Fuentes: {origen}.\n\n"
        fichas = nota + con_referencias(f"# Fichas de investigación\n\n{fichas}", fuentes)
        informe = nota + con_referencias(informe, fuentes)

        carpeta = opciones.salida / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        carpeta.mkdir(parents=True)
        (carpeta / "fichas.md").write_text(fichas, encoding="utf-8")
        (carpeta / "informe.md").write_text(informe, encoding="utf-8")
        print(f"Archivos: {carpeta / 'fichas.md'} y {carpeta / 'informe.md'}")
        return 0
    except (RuntimeError, OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
