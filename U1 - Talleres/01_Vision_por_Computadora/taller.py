"""Clasificador local de tres clases; adaptación autorizada del taller visual."""
from pathlib import Path
import csv
import json
import joblib
import numpy as np
from PIL import Image,ImageOps
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits

BASE=Path(__file__).resolve().parent
OUT=BASE/'resultados'
CLASES=['fondo','limon','naranja']

def extraer_caracteristicas(path):
    im=ImageOps.fit(Image.open(path).convert('RGB'),(224,224))
    rgb=np.asarray(im.resize((12,12)),dtype=np.float64)/255
    hsv=np.asarray(im.convert('HSV'),dtype=np.float64)/255
    # Distribuciones de color y estructura espacial, definidas antes de evaluar.
    hist=[]
    for channel,bins in [(0,16),(1,8),(2,8)]:
        h,_=np.histogram(hsv[:,:,channel],bins=bins,range=(0,1))
        hist.extend(h/h.sum())
    return np.r_[rgb.ravel(),hist]

def leer_entrenamiento(folder):
    files=[];labels=[]
    for clase in CLASES:
        for p in sorted((folder/clase).glob('*.jpg')):
            files.append(p);labels.append(clase)
    return np.array([extraer_caracteristicas(p) for p in files]),np.array(labels),files

def entrenar(folder):
    x,y,files=leer_entrenamiento(folder)
    model=make_pipeline(StandardScaler(),MLPClassifier(hidden_layer_sizes=(64,),activation='relu',solver='adam',alpha=.01,max_iter=1200,random_state=42,tol=1e-6))
    with threadpool_limits(limits=1):model.fit(x,y)
    return model,files

def evaluar(model,files):
    x=np.array([extraer_caracteristicas(p) for p in files])
    probs=model.predict_proba(x)
    rows=[]
    for p,ps in zip(files,probs):
        real=p.parent.name if p.parent.name in CLASES else ('naranja' if 'Naranja' in p.name else 'limon')
        pred=str(model.classes_[ps.argmax()])
        rows.append({'archivo':p.name,'real':real,'prediccion':pred,'porcentaje':round(float(ps.max())*100,4),'acierto':pred==real,**{'p_'+str(c):round(float(v),8) for c,v in zip(model.classes_,ps)}})
    return rows

def main():
    from preparar_imagenes import main as preparar
    preparar()
    OUT.mkdir(exist_ok=True)
    tests=sorted((BASE/'datos/pruebas').glob('*.jpeg'))
    first,files1=entrenar(BASE/'datos/preparado_inicial')
    improved,files2=entrenar(BASE/'datos/preparado_mejorado')
    before=evaluar(first,tests);after=evaluar(improved,tests)
    rows=[]
    for a,b in zip(before,after):
        rows.append({'prueba':a['archivo'],'anticipacion':a['real'],'modelo_inicial':a['prediccion'],'porcentaje_inicial':a['porcentaje'],'acierto_inicial':a['acierto'],'modelo_mejorado':b['prediccion'],'porcentaje_mejorado':b['porcentaje'],'acierto_mejorado':b['acierto']})
    with (OUT/'tabla_seis_pruebas.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    reserva=sorted((BASE/'datos/reserva_final').rglob('*.jpg'))
    final=evaluar(improved,reserva)
    with (OUT/'prueba_final_reservada.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=final[0]);w.writeheader();w.writerows(final)
    joblib.dump(first,OUT/'modelo_inicial.joblib')
    joblib.dump(improved,OUT/'modelo_mejorado.joblib')
    fig,axes=plt.subplots(2,3,figsize=(12,8))
    for ax,p,a,b in zip(axes.ravel(),tests,before,after):
        ax.imshow(Image.open(p));ax.axis('off')
        ax.set_title(p.stem.replace('Prueba_','').replace('_',' ')+'\n'+f"Inicial: {a['prediccion']} {a['porcentaje']:.1f}%\nMejorado: {b['prediccion']} {b['porcentaje']:.1f}%",fontsize=9)
    fig.tight_layout();fig.savefig(OUT/'seis_pruebas.png',dpi=160);plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,model,title in zip(axes,[first,improved],['Inicial: 60 imágenes','Reentrenado: 360 imágenes']):
        ax.plot(model[-1].loss_curve_);ax.set(xlabel='Iteración',ylabel='Pérdida',title=title)
    fig.tight_layout();fig.savefig(OUT/'entrenamiento.png',dpi=170);plt.close(fig)
    result={'metodo':'MLP local 464 -> 64 ReLU -> 3 softmax; características RGB y HSV; no equivale al modelo MobileNet de Teachable Machine','semilla':42,'imagenes_iniciales':len(files1),'imagenes_mejoradas':len(files2),'capturas_independientes_entrenamiento':39,'imagenes_reservadas':len(reserva),'inicial':before,'mejorado':after,'reserva_final':final,'exactitud_inicial':sum(r['acierto'] for r in before)/len(before),'exactitud_mejorada':sum(r['acierto'] for r in after)/len(after),'exactitud_reserva':sum(r['acierto'] for r in final)/len(final),'advertencia':'Los porcentajes son salidas softmax del clasificador, no probabilidades calibradas de acierto. El conjunto es pequeño y solo contiene dos frutas físicas.'}
    (OUT/'metricas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps({k:result[k] for k in ['exactitud_inicial','exactitud_mejorada','exactitud_reserva']},indent=2))
    return result

if __name__=='__main__':main()
