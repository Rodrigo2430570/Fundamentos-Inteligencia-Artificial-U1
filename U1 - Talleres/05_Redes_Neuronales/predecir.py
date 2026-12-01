"""Clasifica una imagen externa de un dígito con el modelo guardado."""
import argparse
from pathlib import Path
import numpy as np
from taller import cargar_imagen,predecir_digito

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Clasificar un dígito externo usando la FFNN del taller.')
    parser.add_argument('imagen',type=Path)
    parser.add_argument('--fondo-negro',action='store_true',help='No invertir colores cuando el fondo ya es negro.')
    args=parser.parse_args()
    model=np.load(Path(__file__).resolve().parent/'resultados/modelo_mnist.npz')
    vector=cargar_imagen(args.imagen,invertir=not args.fondo_negro)
    pred,scores=predecir_digito(vector,model['weights_1'],model['weights_2'])
    print('Dígito:',pred)
    print('Puntuaciones (no son probabilidades):',scores)
