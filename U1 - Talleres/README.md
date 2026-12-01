# Fundamentos de Inteligencia Artificial - Talleres

Los cinco talleres están organizados en sus propias carpetas. Cada uno incluye su guía, código, cuaderno ejecutado, versión HTML y resultados.

| Taller | Guía | Cuaderno para lectura |
|---|---|---|
| Visión por computadora | [README](01_Vision_por_Computadora/README.md) | [Abrir taller](01_Vision_por_Computadora/taller_resuelto.html) |
| Lógica difusa | [README](02_Logica_Difusa/README.md) | [Abrir taller](02_Logica_Difusa/taller_resuelto.html) |
| Algoritmos evolutivos | [README](03_Algoritmos_Evolutivos/README.md) | [Abrir taller](03_Algoritmos_Evolutivos/taller_resuelto.html) |
| Procesamiento de lenguaje natural | [README](04_Procesamiento_de_Lenguaje_Natural/README.md) | [Abrir taller](04_Procesamiento_de_Lenguaje_Natural/taller_resuelto.html) |
| Redes neuronales | [README](05_Redes_Neuronales/README.md) | [Abrir taller](05_Redes_Neuronales/taller_resuelto.html) |

## Ejecutar las prácticas

El entorno `.venv` está preparado en esta computadora. Desde esta carpeta, por ejemplo:

```powershell
.\.venv\Scripts\python.exe .\02_Logica_Difusa\taller.py
.\.venv\Scripts\python.exe -m notebook .
```

Cada taller contiene su propio `requirements.txt` para instalar sus dependencias en otro entorno. Las instrucciones específicas están en su README.

Los archivos de soporte y el ejecutor conjunto están en `herramientas/soporte/`.

Los datos originales necesarios, modelos y resultados permanecen dentro de cada taller. Las imágenes aumentadas de visión se regeneran al ejecutar `taller.py` o el cuaderno completo. Las fuentes se enlazan en las guías de cada taller.
