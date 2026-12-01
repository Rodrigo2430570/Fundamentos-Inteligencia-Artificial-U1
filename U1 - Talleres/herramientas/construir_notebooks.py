from pathlib import Path
import re
import nbformat as nbf

ROOT=Path(__file__).resolve().parents[1]

def md(text):return nbf.v4.new_markdown_cell(text)
def code(text):return nbf.v4.new_code_cell(text.strip())
def write(folder,cells):
    nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'python3','display_name':'Python Talleres IA','language':'python'}})
    nbf.write(nb,ROOT/folder/'taller_resuelto.ipynb')

setup='''from pathlib import Path
import sys,json
BASE=Path.cwd()
sys.path.insert(0,str(BASE))
from IPython.display import display,Image,Markdown
'''

fuzzy=ROOT/'02_Logica_Difusa'
guide=(fuzzy/'material_original/Taller-Difuso.md').read_text(encoding='utf8').split('## Código completo')[0]
sections=[('## Ejercicio 1:', '1. Unión, intersección y complemento'),('### Paso 2.1:', '2. Librerías'),('### Paso 2.2:', '3. Variables lingüísticas'),('### Paso 2.3:', '4. Reglas de inferencia'),('### Paso 2.4:', '5. Caso principal'),('### Paso 2.5:', '6. Interpretación gráfica')]
cells=[md('# Taller realizado: lógica difusa\nSe siguen los dos ejercicios de la guía compartida y se completan el reto y la regla opcional.'),code(setup+'\n%matplotlib inline\nOUT=BASE/"resultados"\nOUT.mkdir(exist_ok=True)')]
for marker,title in sections:
    part=guide.split(marker,1)[1]
    block=re.search(r'```python\n(.*?)```',part,re.S).group(1)
    block=block.replace('plt.savefig("propina.png")','plt.savefig(OUT/"propina.png",dpi=170,bbox_inches="tight")')
    cells += [md('## '+title),code(block)]
cells += [md('## 7. Reto: completar los cuatro casos y agregar una regla\nLas referencias se comprueban mediante una tolerancia de 0.01 puntos porcentuales.'),code('''from taller import calcular
casos=[(2,3,10.84),(5,5,12.67),(9,9,16.81),(2,9,13.06)]
for c,s,ref in casos:
    resultado,_,_=calcular(c,s)
    adicional,_,_=calcular(c,s,True)
    assert abs(resultado-ref)<0.01
    print(f'Comida {c}; servicio {s}: {resultado:.2f}%; con regla extra {adicional:.2f}%')'''),md('## 8. Respuesta y conclusión\nCon comida 2 y servicio 9 se activan a la vez las reglas de propina baja y alta. La agregación y el centroide producen un valor intermedio: 13.06 %. La regla extra resulta redundante porque su activación nunca supera la regla de servicio regular. Una pertenencia difusa no es una probabilidad.'),code('display(Image(filename=str(OUT/"superficie.png")))')]
write('02_Logica_Difusa',cells)

cells=[md('# Taller realizado: visión por computadora\nAdaptación local en Python solicitada por el usuario. Conserva el objetivo, las tres clases, las seis condiciones de prueba y el reentrenamiento del video. Usa un MLP con características de color; no reproduce MobileNet ni Teachable Machine.'),code(setup),md('## 1. Preparar y separar los ejemplos\nSe conservan los originales. Dos fotos de prueba duplicadas se excluyen del entrenamiento; se reservan otras dos capturas por clase. Quedan 39 capturas de entrenamiento. Se generan aumentos para completar 20 ejemplos por clase; no se presentan como 60 capturas independientes.'),code('''from preparar_imagenes import main as preparar
preparar()
display(Image(filename=str(BASE/'datos/contacto_entrenamiento.jpg')))'''),md('## 2. Representar una imagen\nSe recorta al centro y se redimensiona a 224 × 224. Se combinan 432 valores RGB de una cuadrícula 12 × 12 con 32 frecuencias HSV. El escalado se ajusta usando solo entrenamiento.'),code('''from taller import extraer_caracteristicas,entrenar,evaluar
ejemplo=next((BASE/'datos/preparado_inicial/naranja').glob('*.jpg'))
vector=extraer_caracteristicas(ejemplo)
print('Dimensión:',vector.shape)'''),md('## 3. Entrenar las tres clases\nRed 464 → 64 ReLU → 3 salidas. Semilla fija 42. Se guarda el modelo inicial para comparar.'),code('''inicial,archivos=entrenar(BASE/'datos/preparado_inicial')
print('Clases:',inicial.classes_,'; imágenes:',len(archivos))'''),md('## 4. Anticipar y registrar las seis pruebas\nPara cada fruta se prueban el fondo habitual, otro fondo y menos luz. La anticipación es la etiqueta visible, no una votación de público que no ocurrió.'),code('''pruebas=sorted((BASE/'datos/pruebas').glob('*.jpeg'))
antes=evaluar(inicial,pruebas)
for r in antes:print(r['archivo'],r['real'],'->',r['prediccion'],r['porcentaje'],'%',r['acierto'])'''),md('## 5. Añadir variación y reentrenar\nLa práctica incluye cambios de brillo y tres fondos sintéticos. Las máscaras se calculan de las capturas de entrenamiento. Ninguna de las seis fotos de prueba ni sus versiones aumentadas se incorpora al entrenamiento.'),code('''reentrenado,archivos2=entrenar(BASE/'datos/preparado_mejorado')
despues=evaluar(reentrenado,pruebas)
print('Muestras aumentadas:',len(archivos2))
for a,b in zip(antes,despues):print(a['archivo'],a['prediccion'],'->',b['prediccion'],b['porcentaje'],'%')'''),md('## 6. Evaluar escenas reservadas\nEstas seis capturas se apartaron antes de entrenar. Son distintas tomas de las mismas frutas; no prueban generalización a frutas o cámaras nuevas.'),code('''reserva=sorted((BASE/'datos/reserva_final').rglob('*.jpg'))
final=evaluar(reentrenado,reserva)
for r in final:print(r['archivo'],r['real'],r['prediccion'],r['acierto'])
display(Image(filename=str(BASE/'resultados/seis_pruebas.png')))'''),md('## 7. Conclusión\nConsulta README.md y resultados/metricas.json para las mediciones. Más datos aumentados no garantizan mejores predicciones. Las seis condiciones se reutilizan para diagnóstico y comparación; no constituyen una estimación independiente de la exactitud general. Los porcentajes softmax requieren calibración antes de interpretarse como probabilidades de acierto.')]
cells=[md(c.source.replace('180 imágenes','360 imágenes')) if c.cell_type=='markdown' else c for c in cells]
write('01_Vision_por_Computadora',cells)

cells=[md('# Taller realizado: procesamiento de lenguaje natural\nCódigo reconstruido de los fotogramas del video, minutos 12:00 a 16:50. Se mantienen sus listas y reglas en pln_original.py. La práctica ampliada está separada en taller.py.'),code(setup),md('## 1. Diccionarios de polaridad\nSe asigna +1 a palabras positivas y -1 a negativas. El ejemplo práctico no entrena un modelo ni usa un etiquetador gramatical.'),code('''from pln_original import palabras_positivas,palabras_negativas,conectores_de_contraste,tokenizar,analizar_sentimiento
print('Positivas:',palabras_positivas)
print('Negativas:',palabras_negativas)
print('Contraste:',conectores_de_contraste)'''),md('## 2. Normalizar y tokenizar\nEl código del video convierte a minúsculas, quita seis signos y divide por espacios.'),code('''frase='Me encantó esta clase, fue muy divertida'
print(tokenizar(frase))'''),md('## 3. Reglas y ejemplos de la demostración\nDespués de pero o aunque, el peso de cada término pasa de 1 a 2. El signo total determina la clase.'),code('''for frase in ['Me encantó esta clase, fue muy divertida','La clase estuvo aburrida y terrible','La clase estuvo divertida pero el contenido fue aburrido']:
    print(frase,'->',analizar_sentimiento(frase))'''),md('## 4. Examinar limitaciones del código original\nNo detecta negación; split separa sin embargo en dos tokens. No se borra esta limitación del original para poder observarla.'),code('''for frase in ['No fue buena','buena sin embargo aburrida','No me gustó la película']:
    print(frase,'->',analizar_sentimiento(frase))'''),md('## 5. Práctica adicional\nSe reconocen negadores, tildes y el conector compuesto sin embargo. La ventana de negación abarca hasta tres tokens y se corta con puntuación o contraste. Son reglas didácticas, no comprensión semántica.'),code('''from taller import analizar_mejorado,main
metricas=main()
print(metricas)
print(json.dumps(analizar_mejorado('No fue buena pero el final fue excelente'),ensure_ascii=False,indent=2))'''),md('## 6. Conclusión\nNo conviene eliminar sin criterio palabras como no o pero: cambian el sentido. Los puntajes no son porcentajes de confianza. El sarcasmo del ejemplo Qué bien, otra vez se cayó el sistema continúa siendo una limitación. Las etiquetas de la práctica son manuales y no forman un corpus representativo.')]
write('04_Procesamiento_de_Lenguaje_Natural',cells)

neural=ROOT/'05_Redes_Neuronales'
guide=(neural/'material_original/Taller.md').read_text(encoding='utf8')
cells=[md('# Taller realizado: red neuronal feedforward desde cero\nFuente: DiegoRIbarra/TallerSaid. Se siguen sus 23 celdas, con 1 000 imágenes de entrenamiento, 100 épocas y 10 000 de prueba. Se corrige la gráfica de exactitud de prueba y se vectoriza únicamente la evaluación para acelerar la ejecución.'),code(setup+'\n%matplotlib inline\nimport numpy as np\nfrom threadpoolctl import threadpool_limits\nlimite_hilos=threadpool_limits(limits=1)\nOUT=BASE/"resultados"\nOUT.mkdir(exist_ok=True)')]
for n in range(1,24):
    pattern=rf'### Celda {n}:([^\n]*)\n(.*?)(?=### Celda \d+:|\n## |\n### 🔬|\Z)'
    match=re.search(pattern,guide,re.S)
    if not match:raise ValueError(n)
    block=re.search(r'```python\n(.*?)```',match.group(2),re.S).group(1)
    if n==1:
        block+='\nfilename=[[key,str(BASE/"datos"/name)] for key,name in filename]'
    if n==2:
        block='''from urllib import request
base_url="https://ossci-datasets.s3.amazonaws.com/mnist/"
for key,path in filename:
    if not Path(path).exists():
        request.urlretrieve(base_url+Path(path).name,path)
    print(Path(path).name,Path(path).stat().st_size,'bytes')'''
    if n==22:
        start=block.index('    # Evaluate on the test set:')
        end=block.index('    # Store test set losses',start)
        block=block[:start]+'''    # Misma inferencia sin dropout, vectorizada para las 10 000 imágenes.
    salidas_prueba=relu(test_images @ weights_1) @ weights_2
    test_loss=float(np.sum((test_labels-salidas_prueba)**2))
    test_accurate_predictions=int(np.sum(salidas_prueba.argmax(axis=1)==test_labels.argmax(axis=1)))

'''+block[end:]
    if n==23:
        block=block.replace('y_test_accuracy = [store_training_accurate_pred[i]/ float(len(training_images)) for i in range(len(store_training_accurate_pred))]','y_test_accuracy = [v / float(len(test_images)) for v in store_test_accurate_pred]')
        block=block.replace('plt.show()','plt.savefig(OUT/"aprendizaje_notebook.png",dpi=170,bbox_inches="tight")\nplt.show()')
    cells += [md(f'## Celda {n}: {match.group(1).strip()}'),code(block)]
cells += [md('## 24. Inferencia: índice 42 y cinco imágenes al azar\nLa salida contiene puntuaciones lineales sin softmax. argmax selecciona un dígito; no se interpreta la puntuación como una probabilidad.'),code('''def predecir_digito(vector):
    puntuaciones=relu(vector @ weights_1) @ weights_2
    return int(puntuaciones.argmax()),puntuaciones
indices=[42]+np.random.RandomState(42).choice(len(test_images),5,replace=False).tolist()
fig,axes=plt.subplots(1,6,figsize=(13,3))
for ax,idx in zip(axes,indices):
    pred,puntos=predecir_digito(test_images[idx])
    ax.imshow(test_images[idx].reshape(28,28),cmap='gray');ax.set_title(f'Pred: {pred} / real: {y_test[idx]}');ax.axis('off')
    if idx==42:print('Puntuaciones para índice 42:',puntos)
plt.tight_layout();plt.show()
assert np.isfinite(weights_1).all() and np.isfinite(weights_2).all()
print('Exactitud final:',store_test_accurate_pred[-1]/len(test_images))'''),md('## 25. Imagen externa y preguntas de evaluación\nEl script taller.py incluye cargar_imagen para una imagen propia. El ejemplo guardado con fondo blanco es una transformación de test[42], no un dibujo nuevo.\n\n1. La red aprende a clasificar dígitos manuscritos del 0 al 9.\n2. Escoge la neurona de salida con la puntuación más alta mediante argmax.\n\nLa guía tiene una errata: la gráfica de prueba tomaba los aciertos de entrenamiento. Aquí usa los aciertos reales de prueba. La actualización de dropout se mantiene igual que en la fuente para reproducir sus resultados; no se presenta como una derivación corregida del gradiente.')]
write('05_Redes_Neuronales',cells)
print('Notebooks creados para visión, lógica difusa, PLN y red neuronal.')
