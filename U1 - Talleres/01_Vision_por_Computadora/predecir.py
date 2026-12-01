"""Ejemplo: python predecir.py ruta/a/foto.jpg"""
import argparse
from pathlib import Path
import joblib
from taller import extraer_caracteristicas

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Clasificar naranja, limón o fondo con el modelo local.')
    parser.add_argument('imagen',type=Path)
    args=parser.parse_args()
    model=joblib.load(Path(__file__).resolve().parent/'resultados/modelo_mejorado.joblib')
    probs=model.predict_proba([extraer_caracteristicas(args.imagen)])[0]
    for name,p in zip(model.classes_,probs):print(f'{name}: {p*100:.2f}%')
