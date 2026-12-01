# Taller 4. Procesamiento de lenguaje natural

Se reconstruyó el analizador mostrado en el video, conservando los diccionarios y las reglas. Se verificaron los ejemplos de la demostración y se desarrolló una práctica adicional.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: explicación y ejecuciones paso a paso.
- `pln_original.py`: código del video reconstruido a partir de fotogramas, con entrada interactiva. Se sustituyeron los emojis de salida por etiquetas de texto.
- `taller.py`: práctica ampliada y análisis por argumento `--texto`.
- `resultados/practica_sentimientos.csv`: 17 frases, etiquetas manuales y resultados de ambas versiones.
- `resultados/trazas.json`: tokens y aportes de cada palabra en la versión ampliada.
- `material_original/`: PDF de referencia. El video se consulta mediante el enlace incluido al final.

## Desarrollo según el video

1. Diccionarios de palabras positivas y negativas.
2. Conversión a minúsculas, limpieza de seis signos y división por espacios.
3. Puntaje +1 o -1 por palabra reconocida.
4. Después de pero o aunque, aporte +2 o -2.
5. Clasificación: positivo si el total es mayor que 0, negativo si es menor y neutral si es 0.
6. Bucle interactivo hasta escribir salir.

| Ejemplo de la demostración | Puntaje | Resultado |
|---|---|---|
| Me encantó esta clase, fue muy divertida | 2 | Positivo |
| La clase estuvo aburrida y terrible | -2 | Negativo |
| La clase estuvo divertida pero el contenido fue aburrido | -1 | Negativo |

## Práctica adicional

Se evaluaron **17 frases** con etiquetas manuales, incluyendo negación, mayúsculas, tildes omitidas, contraste, neutralidad y sarcasmo. El original acertó **9/17** y la versión ampliada **16/17**. Se conservó el fallo de sarcasmo para mostrar un límite real.

La versión ampliada reconoce sin embargo como una unidad y aplica una ventana de negación de hasta tres tokens, cortada por puntuación o conectores. Por ejemplo, No fue buena pasa de positivo a negativo y No estuvo mal pasa de negativo a positivo. Se normalizan tildes y se amplía un pequeño léxico.

## Diferencias y límites

La lista original contiene sin embargo, pero split lo divide en sin y embargo; el original no puede reconocer ese conector compuesto. También ignora no y no detecta negación. Estas limitaciones se conservan en `pln_original.py` y se abordan únicamente en la práctica ampliada.

La presentación menciona lematización y POS tagging en el pipeline conceptual. El código práctico del video no los implementa; no se afirma que el analizador los realice. Tampoco entrena un modelo ni genera embeddings. En análisis de sentimiento no conviene eliminar negadores o conectores como simples palabras de relleno.

Los puntajes no son porcentajes de confianza. Las etiquetas de estos 17 ejemplos son didácticas; el 16/17 no representa rendimiento sobre un corpus real. Sarcasmo, contexto, alcance de negación y vocabulario fuera del diccionario siguen siendo limitaciones.

## Ejecución desde la raíz

```powershell
.\.venv\Scripts\python.exe .\04_Procesamiento_de_Lenguaje_Natural\taller.py
.\.venv\Scripts\python.exe .\04_Procesamiento_de_Lenguaje_Natural\pln_original.py
.\.venv\Scripts\python.exe .\04_Procesamiento_de_Lenguaje_Natural\taller.py --texto "No fue buena pero el final fue excelente"
```

Video: https://drive.google.com/file/d/1si7A6_cD1pRyD2fqhNFNH5gsTO10-am1/view

PDF: https://drive.google.com/file/d/1OCAwzfiBZ2-xGn5qK71oUP2En4JjIqYa/view

Código visible: aproximadamente 12:00-15:40. Pruebas en terminal: aproximadamente 15:40-16:50. El código se reconstruyó revisando los fotogramas del video fuente.


## Dependencias del taller

El entorno compartido `.venv` de la carpeta principal ya está preparado. Este taller también contiene un `requirements.txt` para instalar sus dependencias en otro entorno. Desde la carpeta de este taller:

```powershell
python -m pip install -r requirements.txt
```

El archivo HTML permite consultar el cuaderno ejecutado sin instalar Python ni Jupyter.
