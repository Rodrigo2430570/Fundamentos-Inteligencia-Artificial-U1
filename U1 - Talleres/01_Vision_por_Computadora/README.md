# Taller 1. Visión por computadora

Se desarrolla el clasificador de naranja, limón y fondo de la presentación y del video fuente enlazado en esta guía. Por indicación del usuario se implementó **localmente en Python**. Los archivos no se cargaron en Teachable Machine. Esta adaptación usa características de color y una red MLP; sus porcentajes no se comparan directamente con los del modelo del video.

## Archivos para revisar

- `taller_resuelto.html`: cuaderno ejecutado, legible sin instalar Jupyter.
- `taller_resuelto.ipynb`: explicación y código paso a paso.
- `taller.py`: entrenamiento, evaluación, tablas y modelos guardados.
- `preparar_imagenes.py`: separación de datos y aumentos reproducibles. `taller.py` y el cuaderno lo ejecutan antes de entrenar; las carpetas de imágenes derivadas se regeneran automáticamente.
- `predecir.py`: clasificación de una imagen propia con el modelo guardado.
- `resultados/tabla_seis_pruebas.csv`: las seis pruebas solicitadas, antes y después.
- `resultados/prueba_final_reservada.csv`: seis capturas apartadas antes de entrenar.
- `resultados/modelo_inicial.joblib` y `modelo_mejorado.joblib`: modelos locales.
- `material_original/`: presentación de referencia. El video se consulta mediante el enlace de la fuente.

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

El modelo inicial acertó **4/6** escenas. Un primer experimento con brillo únicamente acertó **3/6**, por lo que se probó también variación de fondo. El modelo final acertó **6/6** escenas de diagnóstico y **6/6** capturas reservadas. Los porcentajes concretos figuran en el CSV y en `metricas.json`; no son resultados del video.

La toma de limón con fondo original obtuvo 55.59 % para limón, y la naranja con poca luz 60.12 % para naranja. Aunque ambas acertaron, muestran incertidumbre frente a fondo.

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


## Dependencias del taller

El entorno compartido `.venv` de la carpeta principal ya está preparado. Este taller también contiene un `requirements.txt` para instalar sus dependencias en otro entorno. Desde la carpeta de este taller:

```powershell
python -m pip install -r requirements.txt
```

El archivo HTML permite consultar el cuaderno ejecutado sin instalar Python ni Jupyter.
