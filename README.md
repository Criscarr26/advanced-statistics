# Estadística avanzada con Python

Práctica final de *Estadística Avanzada* (ITLA, carrera de Inteligencia Artificial):
pruebas de hipótesis y modelos de regresión aplicados a datasets reales, con
pandas, SciPy y scikit-learn. Los notebooks conservan sus resultados ejecutados.

## Contenido

### [`practica_final.ipynb`](practica_final.ipynb)

1. **Chi-cuadrado de independencia** — ¿el tipo de contrato depende de la categoría
   del empleado? Sobre una nómina docente universitaria (datos anonimizados de 2023,
   4,042 registros). Incluye matrices de frecuencias observadas y esperadas con
   visualización comparativa.
2. **Prueba t de Student** — ¿la variable `texture_worst` difiere entre diagnósticos
   benignos y malignos? Sobre el dataset *Breast Cancer Wisconsin* (Kaggle), con
   validación previa de supuestos: normalidad (Shapiro-Wilk) y homogeneidad de
   varianzas (Levene), además de limpieza de datos.
3. **Regresión logística** — clasificación de diagnósticos comparando modelos con
   3, 5 y todas las variables predictoras, evaluados con accuracy, precision,
   recall y F1, y análisis de la mejora entre escenarios.

### [`regresion_lineal.ipynb`](regresion_lineal.ipynb)

Regresión lineal simple sobre datos de producción: ¿qué predice mejor la cantidad
de productos terminados, las horas trabajadas o las horas de descanso? Comparación
por R², interpretación de coeficientes y visualización de la recta de regresión.

## Datos

| Archivo | Descripción |
|---|---|
| `Nomina docente.xlsx` | Extracto de la nómina docente 2023 provista en el curso, reducido a las tres columnas categóricas que usa el análisis (categoría, tipo de contrato y grado académico) — sin datos personales |
| `Cancer_Data.csv` | Breast Cancer Wisconsin (dataset público de Kaggle) |
| `datos_producción.csv` | Horas trabajadas/descanso y productos terminados |

Los notebooks leen los datos desde su misma carpeta, así que corren sin cambios.

## Uso

```bash
pip install pandas scipy scikit-learn matplotlib seaborn openpyxl
jupyter notebook practica_final.ipynb
```

## Créditos

Proyecto en equipo: Cristian Carrera, Robert De La Cruz, Fraylin Robles y
Angel Abreu.

## Licencia

[MIT](LICENSE)
