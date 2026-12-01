# Taller 5. Redes neuronales feedforward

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
- `material_original/Taller.md`: guía original del repositorio fuente.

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

- Exactitud de entrenamiento durante la última época, con dropout: **86.70 %**.
- Exactitud de prueba final: **79.54 %**, es decir 7 954 de 10 000 imágenes.
- SSE medio por imagen en prueba: **0.407262**.
- Exactitud de entrenamiento al evaluar sin dropout: **91.50 %**. Se informa por separado porque no es la misma métrica que el entrenamiento con dropout.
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


## Dependencias del taller

El entorno compartido `.venv` de la carpeta principal ya está preparado. Este taller también contiene un `requirements.txt` para instalar sus dependencias en otro entorno. Desde la carpeta de este taller:

```powershell
python -m pip install -r requirements.txt
```

El archivo HTML permite consultar el cuaderno ejecutado sin instalar Python ni Jupyter.
