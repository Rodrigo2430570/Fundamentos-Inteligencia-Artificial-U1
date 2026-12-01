"""Reproducción del FFNN MNIST de DiegoRIbarra/TallerSaid, con evaluación vectorizada."""
from pathlib import Path
import csv
import gzip
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image,ImageOps
from threadpoolctl import threadpool_limits

BASE=Path(__file__).resolve().parent
OUT=BASE/'resultados'

def cargar_datos():
    datos=[]
    for name,offset in [('train-images-idx3-ubyte.gz',16),('train-labels-idx1-ubyte.gz',8),('t10k-images-idx3-ubyte.gz',16),('t10k-labels-idx1-ubyte.gz',8)]:
        with gzip.open(BASE/'datos'/name,'rb') as f:
            raw=f.read()
        a=np.frombuffer(raw,dtype=np.uint8,offset=offset)
        datos.append(a.reshape(-1,784) if offset==16 else a)
    assert datos[0].shape==(60000,784) and datos[2].shape==(10000,784)
    return datos

def one_hot_encoding(labels,dimension=10):
    return (labels[...,None]==np.arange(dimension)[None]).astype(np.float64)

def relu(x):
    return np.maximum(x,0)

def predecir_digito(vector,w1,w2):
    scores=relu(np.asarray(vector)@w1)@w2
    return int(np.argmax(scores)),scores

def cargar_imagen(path,invertir=True):
    img=Image.open(path).convert('L').resize((28,28))
    if invertir: img=ImageOps.invert(img)
    return np.asarray(img).reshape(784)/255.0

def main(epochs=100):
    OUT.mkdir(exist_ok=True)
    x_train,y_train,x_test,y_test=cargar_datos()
    train=x_train[:1000]/255.0
    test=x_test/255.0
    labels=one_hot_encoding(y_train[:1000])
    targets=one_hot_encoding(y_test)
    np.random.seed(1)
    w1=.2*np.random.random((784,100))-.1
    w2=.2*np.random.random((100,10))-.1
    historial=[]
    with threadpool_limits(limits=1):
        for ep in range(epochs):
            loss=0.;correct=0
            for x,y in zip(train,labels):
                l1=relu(x@w1)
                mask=np.random.randint(0,2,size=l1.shape)
                l1*=mask*2
                l2=l1@w2
                loss+=np.sum((y-l2)**2)
                correct+=int(l2.argmax()==y.argmax())
                d2=y-l2
                # Se conserva la actualización original para reproducir la guía.
                d1=(w2@d2)*(l1>=0)*mask
                w1+=.005*np.outer(x,d1)
                w2+=.005*np.outer(l1,d2)
            scores=relu(test@w1)@w2
            test_loss=float(np.sum((targets-scores)**2)/len(test))
            test_acc=float(np.mean(scores.argmax(axis=1)==y_test))
            row={'epoca':ep+1,'sse_medio_entrenamiento':float(loss/len(train)),'exactitud_entrenamiento_dropout':correct/len(train),'sse_medio_prueba':test_loss,'exactitud_prueba':test_acc}
            historial.append(row)
            if ep%10==0 or ep==epochs-1:print(row,flush=True)
    np.savez_compressed(OUT/'modelo_mnist.npz',weights_1=w1,weights_2=w2)
    with (OUT/'historial.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=historial[0]);writer.writeheader();writer.writerows(historial)
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    for key,label in [('sse_medio_entrenamiento','Entrenamiento'),('sse_medio_prueba','Prueba')]:axes[0].plot([r[key] for r in historial],label=label)
    for key,label in [('exactitud_entrenamiento_dropout','Entrenamiento con dropout'),('exactitud_prueba','Prueba sin dropout')]:axes[1].plot([r[key] for r in historial],label=label)
    axes[0].set(ylabel='SSE medio por imagen',xlabel='Época (desde 0)',title='Error cuadrático')
    axes[1].set(ylabel='Exactitud',xlabel='Época (desde 0)',title='Clasificación de dígitos',ylim=(0,1))
    for ax in axes:ax.legend();ax.grid(alpha=.2)
    fig.tight_layout();fig.savefig(OUT/'aprendizaje.png',dpi=170);plt.close(fig)
    pred=scores.argmax(axis=1)
    matrix=np.zeros((10,10),dtype=int)
    np.add.at(matrix,(y_test,pred),1)
    np.savetxt(OUT/'matriz_confusion.csv',matrix,fmt='%d',delimiter=',')
    fig,ax=plt.subplots(figsize=(7,6));im=ax.imshow(matrix,cmap='Blues')
    for i in range(10):
        for j in range(10):ax.text(j,i,str(matrix[i,j]),ha='center',va='center',fontsize=7,color='white' if matrix[i,j]>matrix.max()/2 else 'black')
    ax.set(xticks=range(10),yticks=range(10),xlabel='Predicción',ylabel='Etiqueta real',title='MNIST: 10 000 imágenes de prueba');fig.colorbar(im,ax=ax);fig.tight_layout();fig.savefig(OUT/'matriz_confusion.png',dpi=170);plt.close(fig)
    indices=[42]+np.random.RandomState(42).choice(len(test),5,replace=False).tolist()
    fig,axes=plt.subplots(1,6,figsize=(13,3))
    rows=[]
    for ax,i in zip(axes,indices):
        p,score=predecir_digito(test[i],w1,w2)
        rows.append({'indice':i,'real':int(y_test[i]),'prediccion':p,'puntuaciones':score.tolist()})
        ax.imshow(test[i].reshape(28,28),cmap='gray');ax.set_title(f'Pred: {p} / real: {y_test[i]}',color='green' if p==y_test[i] else 'red');ax.axis('off')
    fig.tight_layout();fig.savefig(OUT/'predicciones.png',dpi=170);plt.close(fig)
    # Ejemplo externo reproducible: copia MNIST con fondo blanco para probar el preprocesado.
    ejemplo=OUT/'ejemplo_externo_fondo_blanco.png'
    Image.fromarray((255-x_test[42].reshape(28,28)).astype('uint8')).resize((280,280)).save(ejemplo)
    ext,_=predecir_digito(cargar_imagen(ejemplo),w1,w2)
    m={'arquitectura':[784,100,10],'muestras_entrenamiento':1000,'muestras_prueba':10000,'epocas':epochs,'semilla':1,'tasa_aprendizaje':.005,'dropout':.5,'ultima_epoca':historial[-1],'exactitud_entrenamiento_sin_dropout':float(np.mean((relu(train@w1)@w2).argmax(axis=1)==y_train[:1000])),'predicciones':rows,'ejemplo_externo':{'origen':'Copia transformada de MNIST test[42]; no es un dibujo propio','prediccion':ext,'real':int(y_test[42])}}
    (OUT/'metricas.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
    return m

if __name__=='__main__':main()
