#!/bin/bash

# 1. Filtrado de Satisfacción de Vida
# Extrae el indicador SW_LIFS, desigualdad TOT y selecciona las columnas 2 y 15.
grep "SW_LIFS" oecd_bli_2015.csv | grep "TOT" | cut -d ',' -f2,15 > oecd_bli_2015_filtrado.csv

# 2. Normalización del PIB
# Elimina comas numéricas, extrae columnas, cambia a delimitador por coma y remueve las ultimas dos filas final.
sed 's/,//g' gdp_per_capita.csv | cut -d$'\t' -f1,6 --output-delimiter=',' | head -n -2 > gdp_per_capita_filtrado.csv

# 3. Preparación y Fusión de Datasets (Join)
# Limpia las comillas dobles, ordena alfabéticamente y ejecuta el inner join con la coma como delimitador.
sed 's/"//g' oecd_bli_2015_filtrado.csv | sort > oecd_bli_2015_filtrado_ordenado.csv
sort gdp_per_capita_filtrado.csv > gdp_per_capita_filtrado_ordenado.csv
join -t ',' oecd_bli_2015_filtrado_ordenado.csv gdp_per_capita_filtrado_ordenado.csv > merged_data.csv

# 4. Segmentación para Machine Learning
# Genera los archivos X (características) e y (etiquetas).
cut -d',' -f3 merged_data.csv > X.csv
cut -d',' -f2 merged_data.csv > y.csv

echo "Proceso ETL completado."
