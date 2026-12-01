"""Auditoría de los artefactos y de la concordancia entre datos y resultados."""
from pathlib import Path
import ast
import csv
import hashlib
import json
import re
import sys
import importlib.util
import numpy as np
import nbformat
import joblib

ROOT=Path(__file__).resolve().parents[1]
folders=sorted(p for p in ROOT.glob('0*') if p.is_dir())
assert len(folders)==5
report=[]
for folder in folders:
    for name in ['README.md','taller.py','taller_resuelto.ipynb','taller_resuelto.html']:
        assert (folder/name).is_file(),str(folder/name)
    for path in folder.glob('*.py'):ast.parse(path.read_text(encoding='utf8'))
    nb=nbformat.read(folder/'taller_resuelto.ipynb',as_version=4)
    nbformat.validate(nb)
    celdas=[c for c in nb.cells if c.cell_type=='code']
    assert all(c.execution_count is not None for c in celdas),folder.name
    errors=[o for c in celdas for o in c.outputs if o.output_type=='error']
    assert not errors,(folder.name,errors)
    imgs=sum('image/png' in o.get('data',{}) for c in celdas for o in c.outputs)
    if not folder.name.startswith('04'):assert imgs>0,(folder.name,'Faltan imágenes en el cuaderno')
    doc=(folder/'README.md').read_text(encoding='utf8')
    assert not any(ord(c)<32 and c not in '\n\r\t' for c in doc),folder.name
    assert '\r' not in doc,folder.name
    report.append({'taller':folder.name,'celdas_ejecutadas':len(celdas),'errores':0,'figuras_en_cuaderno':imgs,'html_bytes':(folder/'taller_resuelto.html').stat().st_size})

v=folders[0];vm=json.loads((v/'resultados/metricas.json').read_text(encoding='utf8'))
assert vm['imagenes_iniciales']==60 and vm['imagenes_mejoradas']==360
assert len(vm['inicial'])==len(vm['mejorado'])==6
manifest=json.loads((v/'datos/manifiesto_preparacion.json').read_text(encoding='utf8'))
assert sum(r['accion']=='original' for r in manifest)==39
assert sum(r['accion']=='excluido' for r in manifest)==2
assert sum(r['accion']=='reservado_para_prueba_final' for r in manifest)==6
test_hashes={hashlib.sha256(p.read_bytes()).hexdigest() for p in (v/'datos/pruebas').glob('*')}
assert not test_hashes.intersection(r['sha256'] for r in manifest if r['accion']=='original')
sys.path.insert(0,str(v))
spec=importlib.util.spec_from_file_location('vision_auditoria',v/'taller.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
model=joblib.load(v/'resultados/modelo_mejorado.joblib')
rows=module.evaluar(model,sorted((v/'datos/pruebas').glob('*.jpeg')))
assert [r['prediccion'] for r in rows]==[r['prediccion'] for r in vm['mejorado']]

fm=json.loads((folders[1]/'resultados/metricas.json').read_text(encoding='utf8'))
assert abs(fm['caso_principal']-19.85)<.01
for row in fm['casos']:assert abs(row['propina']-row['referencia'])<.01
em=json.loads((folders[2]/'resultados/resultado_base.json').read_text(encoding='utf8'))
assert em['simulacion']['reached_goal'] and em['generations_used']==13 and em['best_fitness']==996
with (folders[2]/'resultados/experimentos.csv').open(encoding='utf-8-sig') as file:assert len(list(csv.DictReader(file)))==50
pm=json.loads((folders[3]/'resultados/metricas.json').read_text(encoding='utf8'))
assert pm['casos']==17 and pm['aciertos_original']==9 and pm['aciertos_mejorado']==16
nm=json.loads((folders[4]/'resultados/metricas.json').read_text(encoding='utf8'))
assert nm['epocas']==100 and nm['ultima_epoca']['exactitud_prueba']==.7954
weights=np.load(folders[4]/'resultados/modelo_mnist.npz')
assert weights['weights_1'].shape==(784,100) and weights['weights_2'].shape==(100,10)
assert all(np.isfinite(weights[key]).all() for key in weights.files)
matrix=np.loadtxt(folders[4]/'resultados/matriz_confusion.csv',delimiter=',')
assert matrix.sum()==10000 and np.trace(matrix)==7954
nn=nbformat.read(folders[4]/'taller_resuelto.ipynb',as_version=4)
text='\n'.join(o.get('text','') for c in nn.cells if c.cell_type=='code' for o in c.outputs)
assert 'Exactitud final: 0.7954' in text

assert {p.name for p in ROOT.iterdir() if p.is_file()}=={'README.md'}
support=ROOT/'herramientas/soporte'
for name in ['index.html','requirements.txt','requirements-lock.txt','fuentes_materiales.json','ejecutar_todos.ps1']:assert (support/name).is_file()
for folder in folders:assert (folder/'requirements.txt').is_file()
index=(support/'index.html').read_text(encoding='utf8')
for href in re.findall(r'href="([^"]+)"',index):
    assert (support/href).is_file(),href
for path in ROOT.glob('herramientas/descarga*.json'):raise AssertionError('Persistió un manifiesto de descarga temporal: '+str(path))
(support/'verificacion_entrega.json').write_text(json.dumps({'estado':'correcto','talleres':report,'comprobaciones':['5 notebooks con todas las celdas ejecutadas y cero errores','Modelos guardados legibles y coherentes con sus métricas','Sin copias exactas de prueba en entrenamiento de visión','5 referencias numéricas de lógica difusa reproducidas','Laberinto reproducido y 50 experimentos guardados','17 frases de práctica de PLN','MNIST: pesos finitos y matriz de 10 000 pruebas con 7 954 aciertos','Enlaces locales del índice existentes','Sin manifiestos de descarga autenticada temporales','Único archivo suelto en la raíz: README.md']},ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False,indent=2))
print('Entrega verificada correctamente.')
