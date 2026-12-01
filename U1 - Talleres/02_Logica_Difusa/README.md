# Taller 2. Lógica difusa

Se completaron los ejercicios 1 y 2, los cuatro casos del reto y la regla extra de `Taller-Difuso.md`. Se usaron las mismas funciones de pertenencia y reglas Mamdani del material.

## Archivos para revisar

- `taller_resuelto.html` y `taller_resuelto.ipynb`: desarrollo secuencial ejecutado.
- `taller.py`: versión ejecutable que genera todos los resultados.
- `resultados/tabla_propinas.csv`, `metricas.json`, `propina.png`, `funciones_pertenencia.png` y `superficie.png`.
- `material_original/`: guía y PDF de referencia. El video está en la carpeta de Drive enlazada al final.

## Desarrollo paso a paso

1. Operaciones: OR = max(0.8,0.4) = 0.8; AND = min(0.8,0.4) = 0.4; NOT = 1 - 0.8 = 0.2.
2. Entradas comida y servicio de 0 a 10, cada una con etiquetas mala, regular y buena mediante automf.
3. Salida propina de 0 a 25 con triángulos baja [0,0,13], media [0,13,25] y alta [13,25,25].
4. Reglas: servicio malo O comida mala → baja; servicio regular → media; servicio bueno O comida buena → alta.
5. Fuzzificación de comida 6.5 y servicio 9.8; evaluación, agregación y defuzzificación por centroide.
6. Resultado principal: **19.85 %**, coincidente con la guía.
7. Visualización del conjunto agregado y de la superficie de respuesta.

## Práctica y reto resueltos

| Comida | Servicio | Propina | Con regla extra |
|---|---|---|---|
| 2 | 3 | 10.84 % | 10.84 % |
| 5 | 5 | 12.67 % | 12.67 % |
| 9 | 9 | 16.81 % | 16.81 % |
| 2 | 9 | 13.06 % | 13.06 % |

La regla adicional es: comida regular Y servicio regular → propina media. En estos casos no cambia el resultado. Es redundante con la regla de servicio regular: min(pertenencia de comida regular, pertenencia de servicio regular) nunca supera la activación de servicio regular, y ambas tienen el mismo consecuente.

**Respuesta a la pregunta de la guía:** con comida mala y servicio excelente se activan simultáneamente las salidas baja y alta. El centroide del agregado produce un valor intermedio, 13.06 %, en vez de elegir un extremo.

## Conclusión

La lógica difusa combina grados de pertenencia y reglas lingüísticas para producir una salida numérica gradual. El porcentaje obtenido es una recomendación de propina; el grado de pertenencia no representa la probabilidad de que un evento ocurra. Se comprobaron las cinco referencias numéricas con una tolerancia de 0.01 puntos porcentuales.

## Ejecución desde la raíz

```powershell
.\.venv\Scripts\python.exe .\02_Logica_Difusa\taller.py
```

Fuente: https://drive.google.com/drive/folders/1zkCx00lqL4V8JGYRk_3F5uM6BKaFbdKQ

El video presenta el sistema de propinas al final y remite a la guía paso a paso; se realizó también el reto opcional.


## Dependencias del taller

El entorno compartido `.venv` de la carpeta principal ya está preparado. Este taller también contiene un `requirements.txt` para instalar sus dependencias en otro entorno. Desde la carpeta de este taller:

```powershell
python -m pip install -r requirements.txt
```

El archivo HTML permite consultar el cuaderno ejecutado sin instalar Python ni Jupyter.
