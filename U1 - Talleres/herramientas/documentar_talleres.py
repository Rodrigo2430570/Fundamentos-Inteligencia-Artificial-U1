"""Genera guías y el índice a partir de mediciones reales, sin resultados simulados."""
from pathlib import Path
import json
import csv
import html
import hashlib
import importlib.metadata

ROOT=Path(__file__).resolve().parents[1]
FOLDERS=['01_Vision_por_Computadora','02_Logica_Difusa','03_Algoritmos_Evolutivos','04_Procesamiento_de_Lenguaje_Natural','05_Redes_Neuronales']
def read(folder,name='metricas.json'):
    return json.loads((ROOT/folder/'resultados'/name).read_text(encoding='utf8'))
def guardar(folder,texto):(ROOT/folder/'README.md').write_text(texto.strip()+'\n',encoding='utf8')

v=read(FOLDERS[0]);f=read(FOLDERS[1]);e=read(FOLDERS[2],'resultado_base.json');p=read(FOLDERS[3]);n=read(FOLDERS[4]);comparacion=read(FOLDERS[2],'comparacion.json')

guardar(FOLDERS[0],fr'''# Taller 1. Visión por computadora

Se desarrolla el clasificador de naranja, limón y fondo de la presentación y del video `Taller.mkv`. Por indicación del usuario se implementó **localmente en Python**. Los archivos no se cargaron en Teachable Machine. Esta adaptación usa características de color y una red MLP; sus porcentajes no se comparan directamente con los del modelo del video.

## Archivos para revisar

- `taller_resuelto.html`: cuaderno ejecutado, legible sin instalar Jupyter.
- `taller_resuelto.ipynb`: explicación y código paso a paso.
- `taller.py`: entrenamiento, evaluación, tablas y modelos guardados.
- `preparar_imagenes.py`: separación de datos y aumentos reproducibles.
- `predecir.py`: clasificación de una imagen propia con el modelo guardado.
- `resultados/tabla_seis_pruebas.csv`: las seis pruebas solicitadas, antes y después.
- `resultados/prueba_final_reservada.csv`: seis capturas apartadas antes de entrenar.
- `resultados/modelo_inicial.joblib` y `modelo_mejorado.joblib`: modelos locales.
- `material_original/`: presentación y video fuente, sin modificar.

## Pasos realizados

1. Se identificaron las clases naranja, limón y fondo y se descargaron las 47 capturas de entrenamiento y las seis pruebas proporcionadas.
2. Se detectó que `Limon8.jpeg` era una copia exacta de `Prueba_Limon_Original.jpeg` y `Naranja9.jpeg` de `Prueba_Naranja_Original.jpeg`; ambas se excluyeron del entrenamiento. Los originales permanecen conservados.
3. Se apartaron otras dos capturas por clase para la prueba final. Quedaron 39 capturas de entrenamiento: 14 de naranja, 12 de limón y 13 de fondo.
4. Se generaron reflejos para completar 20 ejemplos por clase: 60 imágenes en total. Son aumentos de 39 capturas, no 60 capturas independientes.
5. Cada imagen se recortó al centro y se redimensionó a 224 × 224. La representación contiene 432 valores RGB de una cuadrícula 12 × 12 y 32 frecuencias HSV: 464 características.
6. Se ajustó StandardScaler solo con entrenamiento y se entrenó una MLP 464 → 64 ReLU → 3 softmax, semilla 42, Adam, alpha 0.01 y máximo 1 200 iteraciones.
7. Se anticipó la clase visible de cada escena y se registraron las seis pruebas: ambas frutas con fondo habitual, fondo diferente y menos luz.
8. Se practicó el reentrenamiento agregando variaciones de brillo (0.45 y 1.35) y tres fondos sintéticos. Se obtuvieron 360 imágenes aumentadas. Las máscaras se calculan únicamente de las fotos de entrenamiento. No se incorporó ninguna foto de prueba.
9. Se repitieron las seis pruebas de diagnóstico y se evaluaron las seis capturas reservadas.

## Resultados medidos

El modelo inicial acertó **{sum(r['acierto'] for r in v['inicial'])}/6** escenas. Un primer experimento con brillo únicamente acertó **3/6**, por lo que se probó también variación de fondo. El modelo final acertó **{sum(r['acierto'] for r in v['mejorado'])}/6** escenas de diagnóstico y **{sum(r['acierto'] for r in v['reserva_final'])}/6** capturas reservadas. Los porcentajes concretos figuran en el CSV y en `metricas.json`; no son resultados del video.

La toma de limón con fondo original obtuvo {next(r['porcentaje'] for r in v['mejorado'] if r['archivo']=='Prueba_Limon_Original.jpeg'):.2f} % para limón, y la naranja con poca luz {next(r['porcentaje'] for r in v['mejorado'] if r['archivo']=='Prueba_Naranja_No_Luz.jpeg'):.2f} % para naranja. Aunque ambas acertaron, muestran incertidumbre frente a fondo.

## Conclusión y límites

El cambio de fondo y la iluminación modifican las características visuales. Variar únicamente el brillo no fue suficiente; ampliar fondos ayudó en estas escenas. La MLP inicial alcanzó el máximo de iteraciones y emitió una advertencia de convergencia: sus salidas se conservan como línea base, sin afirmar que sean óptimas.

Las seis escenas de diagnóstico se reutilizaron durante la corrección, como pide el taller. Por tanto, su 6/6 final no es una estimación independiente de generalización. La reserva contiene tomas distintas de las mismas frutas y la misma cámara. Para evaluar uso real faltan objetos físicos, cámaras, fondos y luces nuevos. Los aumentos sintéticos no sustituyen capturas independientes. Los porcentajes softmax no están calibrados.

## Ejecución desde la raíz del proyecto

```powershell
.\.venv\Scripts\python.exe .\01_Vision_por_Computadora\taller.py
.\.venv\Scripts\python.exe .\01_Vision_por_Computadora\predecir.py "ruta\a\foto.jpg"
```

## Correspondencia con la fuente

Presentación: diapositivas 19-26. Video: 0:00 objetivo, 0:58 clases, 1:25 captura o carga de archivos, 2:46 entrenamiento, 3:45 pruebas, 5:00 registro y conclusión. La carga de archivos ya preparados es una opción expresamente mostrada en el video. El uso de Python en lugar de Teachable Machine es la adaptación solicitada por el usuario.

Fuente: https://drive.google.com/drive/folders/1WSSlzgDc4H-jgxXX0omTpQEJ1h5TagLP
''')

tabla='\n'.join(f"| {r['comida']} | {r['servicio']} | {r['propina']:.2f} % | {r['con_regla_extra']:.2f} % |" for r in f['casos'])
guardar(FOLDERS[1],fr'''# Taller 2. Lógica difusa

Se completaron los ejercicios 1 y 2, los cuatro casos del reto y la regla extra de `Taller-Difuso.md`. Se usaron las mismas funciones de pertenencia y reglas Mamdani del material.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: desarrollo secuencial ejecutado.
- `taller.py`: versión ejecutable que genera todos los resultados.
- `resultados/tabla_propinas.csv`, `metricas.json`, `propina.png`, `funciones_pertenencia.png` y `superficie.png`.
- `material_original/`: guía, PDF y video, sin modificar.

## Desarrollo paso a paso

1. Operaciones: OR = max(0.8,0.4) = 0.8; AND = min(0.8,0.4) = 0.4; NOT = 1 - 0.8 = 0.2.
2. Entradas comida y servicio de 0 a 10, cada una con etiquetas mala, regular y buena mediante automf.
3. Salida propina de 0 a 25 con triángulos baja [0,0,13], media [0,13,25] y alta [13,25,25].
4. Reglas: servicio malo O comida mala → baja; servicio regular → media; servicio bueno O comida buena → alta.
5. Fuzzificación de comida 6.5 y servicio 9.8; evaluación, agregación y defuzzificación por centroide.
6. Resultado principal: **{f['caso_principal']:.2f} %**, coincidente con la guía.
7. Visualización del conjunto agregado y de la superficie de respuesta.

## Práctica y reto resueltos

| Comida | Servicio | Propina | Con regla extra |
|---|---|---|---|
{tabla}

La regla adicional es: comida regular Y servicio regular → propina media. En estos casos no cambia el resultado. Es redundante con la regla de servicio regular: min(pertenencia de comida regular, pertenencia de servicio regular) nunca supera la activación de servicio regular, y ambas tienen el mismo consecuente.

**Respuesta a la pregunta de la guía:** con comida mala y servicio excelente se activan simultáneamente las salidas baja y alta. El centroide del agregado produce un valor intermedio, 13.06 %, en vez de elegir un extremo.

## Conclusión

La lógica difusa combina grados de pertenencia y reglas lingüísticas para producir una salida numérica gradual. El porcentaje obtenido es una recomendación de propina; el grado de pertenencia no representa la probabilidad de que un evento ocurra. Se comprobaron las cinco referencias numéricas con una tolerancia de 0.01 puntos porcentuales.

## Ejecución desde la raíz

```powershell
.\.venv\Scripts\python.exe .\02_Logica_Difusa\taller.py
```

Fuente: https://drive.google.com/drive/folders/1zkCx00lqL4V8JGYRk_3F5uM6BKaFbdKQ

El video presenta el sistema de propinas al final y remite a la guía paso a paso; se realizó también el reto opcional.
''')

rows='\n'.join(f"| {r['poblacion']} | {r['mutacion']} | {r['exitos']}/10 | {r['generaciones_medias_exitos']:.2f} |" for r in comparacion)
guardar(FOLDERS[2],fr'''# Taller 3. Algoritmos evolutivos

Se reprodujeron las 15 secciones del notebook original y el resultado del video. Se añadió una práctica de sensibilidad con 50 ejecuciones independientes.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: notebook ejecutado, con la práctica adicional.
- `taller.py`: versión ejecutable del notebook y de los experimentos.
- `resultados/resultado_base.json`, `historial_fitness.csv`, `experimentos.csv` y `comparacion.json`.
- Figuras 01-04: laberinto, mejor recorrido, evolución del fitness y comparación de parámetros.
- `material_original/`: notebook fuente, PDF y video, sin modificar.

## Pasos realizados

1. Se fijó la semilla 42 y se definió el laberinto 10 × 10, inicio (1,1), meta (8,8).
2. Se representó cada individuo con 20 genes U, D, L o R.
3. Se simuló cada cromosoma, contabilizando intentos contra paredes.
4. BFS calculó una tabla de distancias hasta la meta; la distancia inicial mínima es 14.
5. El fitness premia progreso, penaliza intentos inválidos y agrega un bono de 1 000 por llegar.
6. Se creó una población de 60 individuos y se aplicó torneo de tamaño 3.
7. Se implementaron cruce de un punto y mutación de 0.05 por gen.
8. Se conservaron cuatro élites y se fijó un máximo de 80 generaciones, deteniendo al encontrar la meta.
9. Se ejecutó la evolución y se graficaron la solución y el fitness.

## Resultado de la reproducción

- Llegó a la meta: **{e['simulacion']['reached_goal']}**.
- Generaciones utilizadas: **{e['generations_used']}**, contando desde la generación 0 a la 12.
- Intentos de movimiento: **{e['simulacion']['steps_used']}**.
- Movimientos inválidos: **{e['simulacion']['invalid_moves']}**.
- Transiciones válidas: **{len(e['simulacion']['path'])-1}**; incluyen retrocesos.
- Fitness: **{e['best_fitness']} = 1 000 - 4**.
- Cromosoma: `{''.join(e['best_individual'])}`.

Se comprobó que todas las posiciones recorridas son transitables y que cada transición válida une celdas adyacentes.

## Práctica adicional: exploración y población

Se usaron las mismas semillas 0-9 para cada configuración; el resto de los parámetros permaneció fijo.

| Población | Mutación | Éxitos | Generaciones medias entre éxitos |
|---|---|---|---|
{rows}

Sin mutación solo 3 de 10 semillas llegaron a la meta. Con 0.05 llegaron las 10 y requirieron en promedio 11.7 generaciones. Elevar la mutación a 0.20 mantuvo 10 éxitos pero aumentó ese promedio a 18.7. La población 120 con tasa 0.05 redujo el promedio a 9.4 generaciones, a cambio de evaluar más individuos por generación. Estos promedios excluyen fallos y no equivalen a comparar tiempo total de cómputo.

## Conclusión

La selección, el cruce, la mutación y el elitismo produjeron una solución válida; no se obtuvo necesariamente la ruta óptima. BFS aporta una señal de distancia para el fitness y ya contiene información suficiente para resolver el laberinto de manera directa. Aquí se conserva ese diseño por fidelidad didáctica: el cromosoma se genera mediante evolución, no copiando una ruta BFS. Para resolver un laberinto conocido, BFS o A* son alternativas más directas.

## Ejecución desde la raíz

```powershell
.\.venv\Scripts\python.exe .\03_Algoritmos_Evolutivos\taller.py
```

Fuente: https://drive.google.com/drive/folders/1u_J97uD7UQFUqiCnntxm2dCc1CxhjnT0
''')

guardar(FOLDERS[3],fr'''# Taller 4. Procesamiento de lenguaje natural

Se reconstruyó el analizador mostrado en el video, conservando los diccionarios y las reglas. Se verificaron los ejemplos de la demostración y se desarrolló una práctica adicional.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: explicación y ejecuciones paso a paso.
- `pln_original.py`: código del video reconstruido a partir de fotogramas, con entrada interactiva. Se sustituyeron los emojis de salida por etiquetas de texto.
- `taller.py`: práctica ampliada y análisis por argumento `--texto`.
- `resultados/practica_sentimientos.csv`: 17 frases, etiquetas manuales y resultados de ambas versiones.
- `resultados/trazas.json`: tokens y aportes de cada palabra en la versión ampliada.
- `material_original/`: PDF y video, sin modificar.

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

Se evaluaron **{p['casos']} frases** con etiquetas manuales, incluyendo negación, mayúsculas, tildes omitidas, contraste, neutralidad y sarcasmo. El original acertó **{p['aciertos_original']}/17** y la versión ampliada **{p['aciertos_mejorado']}/17**. Se conservó el fallo de sarcasmo para mostrar un límite real.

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

Código visible: aproximadamente 12:00-15:40. Pruebas en terminal: aproximadamente 15:40-16:50. Los fotogramas `codigo_752.png`, `codigo_810.png` y `codigo_870.png` conservan la evidencia de reconstrucción. Las transcripciones automáticas pueden contener errores y no sustituyen esa revisión visual.
''')

guardar(FOLDERS[4],fr'''# Taller 5. Redes neuronales feedforward

Se completaron las 23 celdas del taller de MNIST desde cero, además de inferencia, visualizaciones y preguntas de evaluación. La implementación usa NumPy, sin TensorFlow ni PyTorch.

## Archivos para revisar

- `taller_resuelto.html`: cuaderno ejecutado con las 23 celdas y las inferencias.
- `taller_resuelto.ipynb`: versión editable en Jupyter.
- `taller.py`: entrenamiento reproducible y generación de resultados.
- `predecir.py`: clasificación de una imagen externa.
- `datos/`: los cuatro archivos MNIST y un manifiesto con fuentes y SHA-256.
- `resultados/modelo_mnist.npz`: matrices de pesos aprendidas.
- `resultados/historial.csv`: 100 épocas y sus métricas reales.
- `resultados/aprendizaje.png`, `matriz_confusion.png`, `predicciones.png` y sus datos.
- `material_original/`: copia del repositorio fuente, conservada.

## Desarrollo

1. Descarga de MNIST, lectura IDX con gzip y separación de 60 000 imágenes de entrenamiento y 10 000 de prueba.
2. Exploración de dimensiones, tipos, imágenes y etiquetas.
3. Uso de las primeras 1 000 imágenes para entrenamiento; normalización de píxeles entre 0 y 1 y etiquetas one-hot.
4. Semilla 1 e inicialización uniforme de pesos en [-0.1,0.1].
5. Red 784 → 100 ReLU → 10 puntuaciones lineales, dropout 0.5 durante entrenamiento, tasa 0.005 y 100 épocas.
6. Propagación, error cuadrático y actualización de pesos siguiendo la guía.
7. Evaluación de las 10 000 imágenes sin dropout, curvas de error/exactitud y matriz de confusión.
8. Inferencia del índice 42 y de cinco imágenes aleatorias reproducibles, incluyendo errores reales.
9. Preprocesamiento de una imagen externa: grises, 28 × 28, inversión opcional y vector normalizado.

## Resultados medidos

- Exactitud de entrenamiento durante la última época, con dropout: **{n['ultima_epoca']['exactitud_entrenamiento_dropout']*100:.2f} %**.
- Exactitud de prueba final: **{n['ultima_epoca']['exactitud_prueba']*100:.2f} %**, es decir 7 954 de 10 000 imágenes.
- SSE medio por imagen en prueba: **{n['ultima_epoca']['sse_medio_prueba']:.6f}**.
- Exactitud de entrenamiento al evaluar sin dropout: **{n['exactitud_entrenamiento_sin_dropout']*100:.2f} %**. Se informa por separado porque no es la misma métrica que el entrenamiento con dropout.
- Índice 42: etiqueta real 4; la red predice 7. Se conserva el error en la gráfica.

## Ajustes de la reproducción

Se conserva el algoritmo de actualización de la fuente para reproducir sus valores. La evaluación se vectoriza, sin cambiar el cálculo de las predicciones. Los datos se guardan en `datos/` y los resultados en `resultados/`.

Se corrige una errata de la celda 23: `y_test_accuracy` copiaba los aciertos de entrenamiento. Aquí se calcula a partir de `store_test_accurate_pred / len(test_images)`.

La guía escala las activaciones retenidas por dropout con 2, pero aplica solo la máscara al gradiente oculto. Ese detalle se preserva por fidelidad; para derivar el gradiente exacto de dropout invertido habría que incluir también su factor de escala. Los resultados se describen como reproducción del algoritmo publicado.

## Práctica de imagen externa

El archivo `ejemplo_externo_fondo_blanco.png` es una copia transformada de MNIST test[42] que comprueba la ruta de preprocesamiento; **no es un dibujo propio ni un ejemplo independiente**. `predecir.py` está preparado para cargar un dibujo del usuario. No se inventó una captura manual.

```powershell
.\.venv\Scripts\python.exe .\05_Redes_Neuronales\predecir.py "ruta\a\mi_numero.png"
# Agregar --fondo-negro si el archivo ya tiene fondo negro y trazo claro.
```

## Preguntas resueltas

1. **¿Qué aprende la red?** A clasificar imágenes de dígitos escritos a mano del 0 al 9.
2. **¿Cómo decide el número?** Calcula diez puntuaciones y elige la de mayor valor mediante argmax.

## Conclusión

La red aprendió patrones útiles con 1 000 ejemplos y obtuvo 79.54 % de exactitud en MNIST de prueba. Confunde algunos dígitos, como el 4 del índice 42 con un 7. El resultado está limitado a esta muestra y este algoritmo; no demuestra por sí mismo ausencia de sobreajuste ni que dropout sea la causa de una mejora. Las salidas lineales no son probabilidades. El error graficado es SSE medio por imagen (suma sobre las diez salidas), no MSE medio por componente.

## Repetir entrenamiento desde la raíz

```powershell
.\.venv\Scripts\python.exe .\05_Redes_Neuronales\taller.py
```

Fuente: https://github.com/DiegoRIbarra/TallerSaid

Commit consultado: `221534001cd5fd6e6e6d2f9ff197db7479d27c0f`.
''')

summary=[
('Visión por computadora','Clasificador local naranja, limón y fondo','4/6 inicial → 6/6 reentrenado; reserva 6/6','Seis escenas diagnósticas y seis capturas reservadas; mismas frutas y cámara.'),
('Lógica difusa','Propinas con inferencia Mamdani','19.85 %; cuatro casos del reto comprobados','Incluye operaciones difusas, gráficas y regla opcional.'),
('Algoritmos evolutivos','Escape de un laberinto por evolución','13 generaciones; fitness 996','Incluye 50 experimentos de población y mutación.'),
('Lenguaje natural','Analizador por diccionarios y reglas','3 ejemplos del video; práctica con 17 frases','Original 9/17, ampliado 16/17 en casos didácticos; falla sarcasmo.'),
('Redes neuronales','MNIST desde cero con NumPy','79.54 % en 10 000 imágenes de prueba','100 épocas, 1 000 imágenes para entrenar; se conservan errores reales.')]

readme='''# Fundamentos de Inteligencia Artificial - cinco talleres realizados

Cada taller tiene su propia carpeta con materiales originales, código, cuaderno ejecutado, práctica adicional y resultados. Abre `index.html` para navegar por las entregas o los archivos `taller_resuelto.html` de cada carpeta para leer los cuadernos sin instalar nada.

| Carpeta | Taller | Resultado principal |
|---|---|---|
'''
for folder,item in zip(FOLDERS,summary):readme+=f'| [{folder}]({folder}/README.md) | {item[0]} | {item[2]} |\n'
readme+=r'''
## Abrir y ejecutar

El entorno `.venv` ya está preparado en esta computadora. Desde esta carpeta:

```powershell
# Abrir Jupyter usando el entorno correcto, sin modificar políticas de PowerShell.
.\.venv\Scripts\python.exe -m notebook .

# Volver a ejecutar un taller.
.\.venv\Scripts\python.exe .\02_Logica_Difusa\taller.py

# Volver a ejecutar los cinco talleres y conservar logs.
.\ejecutar_todos.ps1
```

Para reconstruir el entorno en otro equipo con Python 3.14:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

`requirements.txt` contiene las dependencias de las prácticas. `requirements-lock.txt` registra todas las versiones usadas en esta ejecución. Los datos ya están guardados; las prácticas no necesitan Drive ni servicios de IA remotos para ejecutarse. Instalar dependencias o descargar MNIST por primera vez sí requiere conexión.

## Entregables de cada carpeta

- `README.md`: objetivo, pasos, resultados, práctica, respuestas, fuentes y límites.
- `taller_resuelto.ipynb`: cuaderno con código y salidas guardadas.
- `taller_resuelto.html`: versión de lectura sin Jupyter.
- `taller.py`: versión ejecutable.
- `resultados/`: métricas, tablas, figuras y modelos cuando aplica.
- `material_original/`: archivos compartidos, sin modificar.

## Adaptaciones documentadas

Visión se implementó en Python por preferencia expresa del usuario. Se corrigió una fuga de datos entre entrenamiento y pruebas y se distinguen capturas reales de aumentos sintéticos. La red MNIST conserva el algoritmo de la guía y corrige la gráfica de exactitud de prueba. PLN conserva una versión fiel al video y separa las mejoras de la práctica adicional. El ejemplo de imagen externa de MNIST es una transformación documentada, no un dibujo manual.

Las transcripciones automáticas de apoyo pueden contener errores. El código de PLN se reconstruyó con fotogramas del video. Los resultados de las prácticas son ejecuciones locales, no valores copiados de las demostraciones.

## Herramientas de reproducción

`herramientas/` conserva los scripts para preparar datos, generar cuadernos, ejecutarlos, revisar videos, documentar y verificar las entregas. No se incluyen enlaces temporales autenticados de descarga en el manifiesto de fuentes.
'''
(ROOT/'README.md').write_text(readme,encoding='utf8')

cards=[]
for i,(folder,(title,objective,result,limit)) in enumerate(zip(FOLDERS,summary),1):
    cards.append(f'''<article><span class="numero">0{i}</span><h2>{html.escape(title)}</h2><p>{html.escape(objective)}</p><strong>{html.escape(result)}</strong><p class="nota">{html.escape(limit)}</p><nav><a href="{folder}/taller_resuelto.html">Abrir taller ejecutado ↗</a><a href="{folder}/README.md">Guía y conclusiones</a><a href="{folder}/taller_resuelto.ipynb">Cuaderno Jupyter</a></nav></article>''')
page='''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cinco talleres · Fundamentos de IA</title><style>
*{box-sizing:border-box}body{margin:0;background:#f3f5f7;color:#18263b;font-family:Segoe UI,Arial,sans-serif}main{max-width:1120px;margin:auto;padding:50px 30px}header{padding:10px 0 28px;border-bottom:1px solid #cdd7df}header small{font-size:13px;letter-spacing:2px;color:#426473}h1{font-size:38px;line-height:1.12;max-width:760px;margin:15px 0}header p{max-width:740px;font-size:17px;line-height:1.6}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:25px}article{background:white;border:1px solid #dbe2e8;padding:24px;border-radius:12px}article:last-child{grid-column:1/-1}h2{margin:8px 0;font-size:24px}.numero{font-weight:700;color:#147567;font-size:14px}p{line-height:1.6}strong{display:block;color:#125e55;background:#ecf7f3;padding:10px 12px;border-radius:6px}.nota{font-size:14px;color:#56677b}nav{display:flex;gap:10px 18px;flex-wrap:wrap}a{color:#075b9b;text-decoration:none;font-size:14px;border-bottom:1px solid #b7cad8;padding-bottom:2px}footer{margin:24px 0;font-size:14px;color:#54677c;line-height:1.6}@media(max-width:720px){main{padding:25px 18px}h1{font-size:30px}.grid{grid-template-columns:1fr}article:last-child{grid-column:auto}}
</style><main><header><small>FUNDAMENTOS DE INTELIGENCIA ARTIFICIAL · UNIDAD 1</small><h1>Cinco talleres, con código y resultados</h1><p>Prácticas desarrolladas a partir de los materiales compartidos. Cada entrega conserva sus fuentes, explica los pasos y muestra los resultados de su ejecución local.</p></header><section class="grid">'''+''.join(cards)+'''</section><footer>Abre los talleres ejecutados para consultar el desarrollo, las salidas y las figuras. Los modelos y CSV están en la carpeta resultados de cada taller. Visión se adaptó a Python por indicación del usuario. Las limitaciones de las muestras pequeñas y de los ejemplos didácticos se detallan en cada guía.</footer></main></html>'''
(ROOT/'index.html').write_text(page,encoding='utf8')

# Inventario con referencias duraderas; no se conservan URLs autenticadas temporales.
sources=[]
for folder in FOLDERS:
    for path in sorted((ROOT/folder/'material_original').glob('*')):
        if path.is_file():sources.append({'taller':folder,'archivo':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
(ROOT/'fuentes_materiales.json').write_text(json.dumps({'archivos':sources,'repositorio_redes':'https://github.com/DiegoRIbarra/TallerSaid','commit':'221534001cd5fd6e6e6d2f9ff197db7479d27c0f','nota':'Las fuentes Drive se enlazan en los README de cada taller.'},ensure_ascii=False,indent=2),encoding='utf8')
packages=['numpy','matplotlib','scipy','scikit-fuzzy','networkx','scikit-learn','pillow','joblib','threadpoolctl','nbformat','nbclient','nbconvert','ipykernel','notebook']
(ROOT/'requirements.txt').write_text('\n'.join(f'{name}=={importlib.metadata.version(name)}' for name in packages)+'\n',encoding='utf8')
print('Documentación e índice generados.')
