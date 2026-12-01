"""Prepara los datos compartidos sin contaminar las seis escenas de prueba."""
from pathlib import Path
import hashlib
import json
from PIL import Image,ImageOps,ImageEnhance,ImageDraw
import numpy as np

BASE=Path(__file__).resolve().parent

def main():
    test_hashes={hashlib.sha256(p.read_bytes()).hexdigest():p.name for p in (BASE/'datos/pruebas').glob('*')}
    manifest=[]
    for clase in ['naranja','limon','fondo']:
        origen=BASE/'datos/entrenamiento'/clase
        destino=BASE/'datos/preparado_inicial'/clase
        mejorado=BASE/'datos/preparado_mejorado'/clase
        destino.mkdir(parents=True,exist_ok=True);mejorado.mkdir(parents=True,exist_ok=True)
        # Solo se limpian los JPG generados por este preparador, nunca los originales.
        for generated in list(destino.glob('*.jpg'))+list(mejorado.glob('*.jpg')):
            generated.unlink()
        validos=[]
        for p in sorted(origen.glob('*')):
            sha=hashlib.sha256(p.read_bytes()).hexdigest()
            if sha in test_hashes:
                manifest.append({'clase':clase,'archivo':p.name,'accion':'excluido','motivo':'Copia exacta de '+test_hashes[sha]})
                continue
            validos.append(p)
        reserva=BASE/'datos/reserva_final'/clase
        reserva.mkdir(parents=True,exist_ok=True)
        for generated in reserva.glob('*.jpg'): generated.unlink()
        for p in validos[-2:]:
            Image.open(p).convert('RGB').save(reserva/(p.stem+'.jpg'),quality=95)
            manifest.append({'clase':clase,'archivo':p.name,'accion':'reservado_para_prueba_final'})
        validos=validos[:-2]
        for p in validos:
            sha=hashlib.sha256(p.read_bytes()).hexdigest()
            Image.open(p).convert('RGB').save(destino/(p.stem+'.jpg'),quality=95)
            manifest.append({'clase':clase,'archivo':p.name,'accion':'original','sha256':sha})
        # Completar 20 ejemplos por clase: son aumentos derivados, no capturas nuevas.
        for i in range(20-len(validos)):
            p=validos[i%len(validos)]
            im=ImageOps.mirror(Image.open(p).convert('RGB'))
            im.save(destino/f'aumento_{i+1:02d}_{p.stem}.jpg',quality=95)
            manifest.append({'clase':clase,'archivo':f'aumento_{i+1:02d}_{p.stem}.jpg','origen':p.name,'accion':'aumento_espejo'})
        for i,p in enumerate(sorted(destino.glob('*.jpg'))):
            im=Image.open(p).convert('RGB')
            im.save(mejorado/p.name,quality=95)
            for factor in [.45,1.35]:
                ImageEnhance.Brightness(im).enhance(factor).save(mejorado/f'luz_{factor}_{p.name}',quality=95)
            hsv=np.asarray(im.convert('HSV'))/255.0
            # Máscara genérica de fruta saturada. No usa imágenes de prueba.
            mask=(hsv[:,:,1]>.32)&(hsv[:,:,2]>.12)
            rgb=np.asarray(im)
            for n,color in enumerate([(235,235,235),(90,120,160),(150,120,95)]):
                fondo=np.empty_like(rgb);fondo[:]=color
                mixed=np.where(mask[:,:,None],rgb,fondo) if clase!='fondo' else fondo
                Image.fromarray(mixed).save(mejorado/f'fondo_{n}_{p.name}',quality=95)
        print(clase,'originales válidos:',len(validos),'inicial:',len(list(destino.glob('*.jpg'))),'mejorado:',len(list(mejorado.glob('*.jpg'))))
    (BASE/'datos/manifiesto_preparacion.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
    files=sorted((BASE/'datos/preparado_inicial').rglob('*.jpg'))
    sheet=Image.new('RGB',(1000,6*130),'white');draw=ImageDraw.Draw(sheet)
    for i,p in enumerate(files):
        im=ImageOps.fit(Image.open(p),(100,100));x=(i%10)*100;y=(i//10)*130
        sheet.paste(im,(x,y));draw.text((x+2,y+103),p.parent.name,fill='black')
    sheet.save(BASE/'datos/contacto_entrenamiento.jpg')

if __name__=='__main__':main()
