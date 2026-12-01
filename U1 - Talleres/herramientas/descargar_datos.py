from pathlib import Path
from urllib.request import urlretrieve
import hashlib
import json

ROOT=Path(__file__).resolve().parents[1]
dest=ROOT/'05_Redes_Neuronales'/'datos'
dest.mkdir(exist_ok=True)
names=['train-images-idx3-ubyte.gz','t10k-images-idx3-ubyte.gz','train-labels-idx1-ubyte.gz','t10k-labels-idx1-ubyte.gz']
rows=[]
for name in names:
    path=dest/name
    url='https://ossci-datasets.s3.amazonaws.com/mnist/'+name
    if not path.exists():
        urlretrieve(url,path)
    rows.append({'archivo':name,'url':url,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size})
    print(name, path.stat().st_size, flush=True)
(dest/'fuentes_mnist.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
