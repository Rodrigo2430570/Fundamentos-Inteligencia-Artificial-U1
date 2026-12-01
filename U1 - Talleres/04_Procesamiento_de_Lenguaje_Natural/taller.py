"""Práctica de sentimientos: reproducir la demostración y examinar sus límites."""
from pathlib import Path
import argparse
import csv
import json
import re
import unicodedata
from pln_original import analizar_sentimiento,tokenizar,palabras_positivas,palabras_negativas

BASE=Path(__file__).resolve().parent
OUT=BASE/'resultados'

def normalizar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD',texto.casefold()) if unicodedata.category(c)!='Mn')

LEXICO={normalizar(w):1 for w in palabras_positivas}
LEXICO.update({normalizar(w):-1 for w in palabras_negativas})
LEXICO.update({'gusto':1,'gusta':1,'recomendable':1,'increibles':1,'excelentes':1,'pesima':-1,'decepcion':-1})

def analizar_mejorado(texto):
    # Se conservan negadores y conectores. Eliminar estas stopwords alteraría el sentido.
    tokens=re.findall(r'sin\s+embargo|[a-zñ]+|[.!?;,:]',normalizar(texto))
    puntaje=0;factor=1;negacion=0;detalle=[]
    for t in tokens:
        if t in '.,!?:;':negacion=0;continue
        if t in {'pero','aunque','sin embargo'}:
            factor=2;negacion=0;continue
        if t in {'no','nunca','jamas'}:
            negacion=3;continue
        if t in LEXICO:
            aporte=LEXICO[t]*factor*(-1 if negacion else 1)
            detalle.append({'token':t,'polaridad':LEXICO[t],'peso':factor,'negado':bool(negacion),'aporte':aporte})
            puntaje+=aporte
            negacion=0
        elif negacion:negacion-=1
    return {'sentimiento':'POSITIVO' if puntaje>0 else 'NEGATIVO' if puntaje<0 else 'NEUTRAL','puntaje':puntaje,'tokens':tokens,'detalle':detalle}

CASOS=[
    ('Me encantó esta clase, fue muy divertida','POSITIVO','demostracion_video'),
    ('La clase estuvo aburrida y terrible','NEGATIVO','demostracion_video'),
    ('La clase estuvo divertida pero el contenido fue aburrido','NEGATIVO','demostracion_video'),
    ('La clase fue mala pero el profesor fue excelente','POSITIVO','contraste'),
    ('La clase fue buena aunque el final fue horrible','NEGATIVO','contraste'),
    ('La sesión comienza a las ocho','NEUTRAL','neutral'),
    ('No fue buena','NEGATIVO','negacion'),
    ('No estuvo mal','POSITIVO','negacion'),
    ('La película fue buena sin embargo aburrida','NEGATIVO','conector_compuesto'),
    ('INCREIBLE Y GENIAL','POSITIVO','tildes_y_mayusculas'),
    ('No me gustó la película','NEGATIVO','negacion'),
    ('El servicio fue pesimo','NEGATIVO','tildes'),
    ('La película fue buena pero no fue divertida','NEGATIVO','contraste_y_negacion'),
    ('No es mala, es excelente','POSITIVO','puntuacion'),
    ('Ni buena ni mala','NEUTRAL','equilibrio'),
    ('','NEUTRAL','vacio'),
    ('Qué bien, otra vez se cayó el sistema','NEGATIVO','sarcasmo_limitacion'),
]

def main():
    OUT.mkdir(exist_ok=True)
    rows=[]
    for texto,esperado,categoria in CASOS:
        base,puntos=analizar_sentimiento(texto)
        mejorado=analizar_mejorado(texto)
        rows.append({'texto':texto,'categoria':categoria,'esperado_manual':esperado,'original':base,'puntaje_original':puntos,'mejorado':mejorado['sentimiento'],'puntaje_mejorado':mejorado['puntaje'],'acierto_original':base==esperado,'acierto_mejorado':mejorado['sentimiento']==esperado})
        print(repr(texto),'->',base,puntos,'| mejorado:',mejorado['sentimiento'],mejorado['puntaje'])
    with (OUT/'practica_sentimientos.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    ejemplos={texto:analizar_mejorado(texto) for texto,_,_ in CASOS}
    (OUT/'trazas.json').write_text(json.dumps(ejemplos,ensure_ascii=False,indent=2),encoding='utf8')
    datos={'casos':len(rows),'aciertos_original':sum(r['acierto_original'] for r in rows),'aciertos_mejorado':sum(r['acierto_mejorado'] for r in rows),'casos_demostracion':3,'advertencia':'Casos didácticos con etiquetas manuales; no constituyen una evaluación representativa de lenguaje natural. El sarcasmo sigue fallando. Los puntajes no son porcentajes de confianza.'}
    (OUT/'metricas.json').write_text(json.dumps(datos,ensure_ascii=False,indent=2),encoding='utf8')
    assert all(r['acierto_original'] for r in rows[:3])
    assert analizar_mejorado('No fue buena')['sentimiento']=='NEGATIVO'
    assert analizar_mejorado('buena sin embargo aburrida')['puntaje']==-1
    return datos

if __name__=='__main__':
    p=argparse.ArgumentParser(description='Analizador de sentimientos del taller y práctica adicional.')
    p.add_argument('--texto',help='Analizar una frase sin interacción.')
    args=p.parse_args()
    if args.texto is not None:
        print('Original:',analizar_sentimiento(args.texto))
        print('Mejorado:',json.dumps(analizar_mejorado(args.texto),ensure_ascii=False,indent=2))
    else:main()
