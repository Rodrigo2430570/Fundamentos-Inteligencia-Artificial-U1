from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'herramientas/revision_visual'
OUT.mkdir(exist_ok=True)
files=sorted(ROOT.glob('0*/resultados/*.png'))
for start in range(0,len(files),6):
    sheet=Image.new('RGB',(1400,3*470),'#e5e9ef');draw=ImageDraw.Draw(sheet)
    for i,p in enumerate(files[start:start+6]):
        im=Image.open(p).convert('RGB');im.thumbnail((680,425))
        x=(i%2)*700+(700-im.width)//2;y=(i//2)*470+30
        sheet.paste(im,(x,y));draw.text(((i%2)*700+12,(i//2)*470+8),p.parent.parent.name+' / '+p.name,fill='black')
    sheet.save(OUT/f'resultados_{start//6+1}.jpg',quality=95)
for i,p in enumerate(sorted(ROOT.glob('0*/material_original/*.pdf'))):
    document=pymupdf.open(p)
    page=document[-1]
    page.get_pixmap(matrix=pymupdf.Matrix(1.3,1.3)).save(str(OUT/f'fuente_pdf_{i+1}.png'))
print('Láminas de revisión:',OUT)
