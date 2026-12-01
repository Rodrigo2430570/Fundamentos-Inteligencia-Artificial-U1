# Taller 3. Algoritmos evolutivos

Se reprodujeron las 15 secciones del notebook original y el resultado del video. Se añadió una práctica de sensibilidad con 50 ejecuciones independientes.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: notebook ejecutado, con la práctica adicional.
- `taller.py`: versión ejecutable del notebook y de los experimentos.
- `resultados/resultado_base.json`, `historial_fitness.csv`, `experimentos.csv` y `comparacion.json`.
- Figuras 01-04: laberinto, mejor recorrido, evolución del fitness y comparación de parámetros.
- `material_original/`: notebook fuente y PDF de referencia. El video está en la carpeta de Drive enlazada al final.

## Pasos realizados

1. Se fijó la semilla 42 y se definió el laberinto 10 × 10, inicio (1,1), meta (8,8).
2. Se representó cada individuo con 20 genes U, D, L o R.
3. Se simuló cada cromosoma, contabilizando intentos contra paredes.
4. BFS calculó una tabla de distancias hasta la meta; la distancia inicial mínima es 14.
5. El fitness premia progreso, penaliza intentos inválidos y agrega un bono de 1 000 por llegar.
6. Se creó una población de 60 individuos y se aplicó torneo de tamaño 3.
7. Se implementaron cruce de un punto y mutación de 0.05 por gen.
8. Se conservaron cuatro élites y se fijó un máximo de 80 generaciones, deteniendo al encontrar la meta.
9. Se ejecutó la evolución y se graficaron la solución y el fitness.

## Resultado de la reproducción

- Llegó a la meta: **True**.
- Generaciones utilizadas: **13**, contando desde la generación 0 a la 12.
- Intentos de movimiento: **20**.
- Movimientos inválidos: **4**.
- Transiciones válidas: **16**; incluyen retrocesos.
- Fitness: **996 = 1 000 - 4**.
- Cromosoma: `DDUDRDDRUURRUDDRRDRR`.

Se comprobó que todas las posiciones recorridas son transitables y que cada transición válida une celdas adyacentes.

## Práctica adicional: exploración y población

Se usaron las mismas semillas 0-9 para cada configuración; el resto de los parámetros permaneció fijo.

| Población | Mutación | Éxitos | Generaciones medias entre éxitos |
|---|---|---|---|
| 60 | 0.0 | 3/10 | 6.00 |
| 60 | 0.01 | 7/10 | 8.29 |
| 60 | 0.05 | 10/10 | 11.70 |
| 60 | 0.2 | 10/10 | 18.70 |
| 120 | 0.05 | 10/10 | 9.40 |

Sin mutación solo 3 de 10 semillas llegaron a la meta. Con 0.05 llegaron las 10 y requirieron en promedio 11.7 generaciones. Elevar la mutación a 0.20 mantuvo 10 éxitos pero aumentó ese promedio a 18.7. La población 120 con tasa 0.05 redujo el promedio a 9.4 generaciones, a cambio de evaluar más individuos por generación. Estos promedios excluyen fallos y no equivalen a comparar tiempo total de cómputo.

## Conclusión

La selección, el cruce, la mutación y el elitismo produjeron una solución válida; no se obtuvo necesariamente la ruta óptima. BFS aporta una señal de distancia para el fitness y ya contiene información suficiente para resolver el laberinto de manera directa. Aquí se conserva ese diseño por fidelidad didáctica: el cromosoma se genera mediante evolución, no copiando una ruta BFS. Para resolver un laberinto conocido, BFS o A* son alternativas más directas.

## Ejecución desde la raíz

```powershell
.\.venv\Scripts\python.exe .\03_Algoritmos_Evolutivos\taller.py
```

Fuente: https://drive.google.com/drive/folders/1u_J97uD7UQFUqiCnntxm2dCc1CxhjnT0


## Dependencias del taller

El entorno compartido `.venv` de la carpeta principal ya está preparado. Este taller también contiene un `requirements.txt` para instalar sus dependencias en otro entorno. Desde la carpeta de este taller:

```powershell
python -m pip install -r requirements.txt
```

El archivo HTML permite consultar el cuaderno ejecutado sin instalar Python ni Jupyter.
