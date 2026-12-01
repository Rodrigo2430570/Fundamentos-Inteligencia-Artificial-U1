"""Carga de fuentes locales o resultados orgánicos de Serper."""

import json
import os
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class Fuente:
    titulo: str
    url: str
    extracto: str
    aplicacion: str = ""


def cargar_catalogo(ruta: Path) -> tuple[str, list[Fuente]]:
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    return datos["tema"], [Fuente(**entrada) for entrada in datos["fuentes"]]


def buscar_serper(tema: str) -> list[Fuente]:
    clave = os.environ.get("SERPER_API_KEY", "").strip()
    if not clave:
        raise ValueError("Define SERPER_API_KEY para consultar Serper.")

    consulta = json.dumps({"q": tema, "gl": "mx", "hl": "es", "num": 5})
    peticion = Request(
        "https://google.serper.dev/search",
        data=consulta.encode("utf-8"),
        headers={"X-API-KEY": clave, "Content-Type": "application/json"},
    )
    try:
        with urlopen(peticion, timeout=20) as respuesta:
            resultados = json.load(respuesta).get("organic", [])
    except HTTPError as error:
        raise RuntimeError(f"Serper devolvió HTTP {error.code}. Revisa el acceso y los créditos.") from error
    except (URLError, TimeoutError) as error:
        raise RuntimeError("La consulta a Serper falló. Revisa la conexión.") from error

    fuentes = {}
    for resultado in resultados:
        url = resultado.get("link", "")
        direccion = urlsplit(url)
        titulo = resultado.get("title", "").strip()
        extracto = resultado.get("snippet", "").strip()
        if direccion.scheme in {"http", "https"} and direccion.netloc and titulo and extracto:
            fuentes.setdefault(url, Fuente(titulo, url, extracto[:500]))
    if not fuentes:
        raise RuntimeError("Serper no devolvió resultados con título, enlace y fragmento.")
    return list(fuentes.values())[:5]
