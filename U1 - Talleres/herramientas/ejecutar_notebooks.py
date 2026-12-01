"""Ejecuta notebooks con el intérprete del entorno del proyecto y guarda evidencias."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter
from jupyter_client.kernelspec import KernelSpecManager

ROOT=Path(__file__).resolve().parents[1]
kernel_dir=ROOT/'herramientas'/'kernel_local'
kernel_dir.mkdir(exist_ok=True)
import json
(kernel_dir/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Python Talleres IA','language':'python'}),encoding='utf8')
manager=KernelSpecManager(kernel_dirs=[str(kernel_dir.parent)])
for arg in sys.argv[1:]:
    p=ROOT/arg
    nb=nbformat.read(p,as_version=4)
    client=NotebookClient(nb,timeout=1800,kernel_name='kernel_local',resources={'metadata':{'path':str(p.parent)}})
    client.km=client.create_kernel_manager()
    client.km.kernel_spec_manager=manager
    client.execute()
    nbformat.write(nb,p)
    html,_=HTMLExporter().from_notebook_node(nb)
    (p.parent/'taller_resuelto.html').write_text(html,encoding='utf8')
    print('Ejecutado y exportado:',p.name,'en',p.parent.name,flush=True)
