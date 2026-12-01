import sys
import IPython
import notebook
import numpy as np
import matplotlib
import scipy
import sklearn

def validar_entorno():
    print("Prueba de Funcionamiento del Entorno")
    print(f"Versión de Python: {sys.version.split()[0]}")
    print("-" * 40)
    print("Versiones de librerías instaladas:")
    print(f"IPython:        {IPython.__version__}")
    print(f"Jupyter N.:     {notebook.__version__}")
    print(f"NumPy:          {np.__version__}")
    print(f"Matplotlib:     {matplotlib.__version__}")
    print(f"SciPy:          {scipy.__version__}")
    print(f"Scikit-Learn:   {sklearn.__version__}")
    print("-" * 40)
    print("Todas las librerías se han importado correctamente.")

if __name__ == "__main__":
    validar_entorno()