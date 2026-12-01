from pathlib import Path
import json
import textwrap
import nbformat

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'03_Algoritmos_Evolutivos'
original=nbformat.read(BASE/'material_original/taller_algoritmos_evolutivos_laberinto.ipynb',as_version=4)
header='''from pathlib import Path
import json
import csv
import matplotlib
matplotlib.use('Agg')
BASE=Path(__file__).resolve().parent
OUT=BASE/'resultados'
OUT.mkdir(exist_ok=True)
_numero_figura=0
def guardar_figura():
    global _numero_figura
    import matplotlib.pyplot as plt
    _numero_figura+=1
    plt.gcf().savefig(OUT/f'figura_{_numero_figura:02d}.png',dpi=170,bbox_inches='tight')
    plt.close()
'''
tail='''
# Práctica adicional: comparar exploración y tamaño de población con 10 semillas.
resultado_base={**result, 'simulacion':best_result,'distancia_minima_bfs':START_DISTANCE}
(OUT/'resultado_base.json').write_text(json.dumps(resultado_base,ensure_ascii=False,indent=2),encoding='utf8')
assert START_DISTANCE <= CHROMOSOME_LENGTH
assert all(maze[r][c]==0 for r,c in best_result['path'])
assert all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(best_result['path'],best_result['path'][1:]))
with (OUT/'historial_fitness.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f);writer.writerow(['generacion','mejor_fitness','fitness_promedio'])
    writer.writerows(zip(range(result['generations_used']),result['best_fitness_history'],result['mean_fitness_history']))
experimentos=[]
for tam,tasa in [(60,0.0),(60,0.01),(60,0.05),(60,0.20),(120,0.05)]:
    POPULATION_SIZE=tam;MUTATION_RATE=tasa
    for seed in range(10):
        random.seed(seed)
        trial=evolve(verbose=False)
        sim=simulate_individual(trial['best_individual'])
        experimentos.append({'poblacion':tam,'mutacion':tasa,'semilla':seed,'alcanzo_meta':sim['reached_goal'],'generaciones':trial['generations_used'],'pasos':sim['steps_used'],'fitness':trial['best_fitness']})
with (OUT/'experimentos.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=experimentos[0]);writer.writeheader();writer.writerows(experimentos)
resumen=[]
for tam,tasa in [(60,0.0),(60,0.01),(60,0.05),(60,0.20),(120,0.05)]:
    group=[r for r in experimentos if r['poblacion']==tam and r['mutacion']==tasa]
    exitos=[r for r in group if r['alcanzo_meta']]
    resumen.append({'poblacion':tam,'mutacion':tasa,'exitos':len(exitos),'repeticiones':10,'generaciones_medias_exitos':sum(r['generaciones'] for r in exitos)/len(exitos) if exitos else None})
(OUT/'comparacion.json').write_text(json.dumps(resumen,ensure_ascii=False,indent=2),encoding='utf8')
plt.figure(figsize=(8,4))
plt.bar([f"N={r['poblacion']}\\np={r['mutacion']}" for r in resumen],[r['exitos'] for r in resumen])
plt.ylim(0,10);plt.ylabel('Éxitos de 10 semillas');plt.title('Sensibilidad a los parámetros');guardar_figura()
print('Comparación de parámetros:',resumen)
'''
code=header+'\n\n'.join(c.source.replace('plt.show()','guardar_figura()') for c in original.cells if c.cell_type=='code')+'\n'+tail
(BASE/'taller.py').write_text(code,encoding='utf8')
nb=nbformat.v4.new_notebook()
notebook_header=header.replace("BASE=Path(__file__).resolve().parent","BASE=Path.cwd()")
notebook_header=notebook_header.replace('    plt.close()','    from IPython.display import display, Image\n    display(Image(filename=str(OUT/f"figura_{_numero_figura:02d}.png")))\n    plt.close()')
nb.cells=[nbformat.v4.new_markdown_cell('# Taller realizado: algoritmos evolutivos\nSe reproduce el notebook compartido. Al final se añade una práctica con 50 ejecuciones independientes y comprobaciones del recorrido.'),nbformat.v4.new_code_cell(notebook_header)]
for c in original.cells:
    c=dict(c)
    if c['cell_type']=='code':
        nb.cells.append(nbformat.v4.new_code_cell(c['source'].replace('plt.show()','guardar_figura()')))
    else:nb.cells.append(nbformat.v4.new_markdown_cell(c['source']))
nb.cells += [nbformat.v4.new_markdown_cell('## 16. Práctica adicional y validación\nSe cambia un parámetro cada vez. BFS proporciona una distancia para evaluar; los cromosomas se generan por evolución. El éxito de una semilla no garantiza el de todas.'),nbformat.v4.new_code_cell(tail)]
nb.metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'}}
nbformat.write(nb,BASE/'taller_resuelto.ipynb')

if __name__=='__main__':print('Script y notebook generados')
