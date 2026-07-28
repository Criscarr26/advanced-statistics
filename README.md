# Advanced statistics with Python

Final project for *Advanced Statistics* (ITLA, Artificial Intelligence degree):
hypothesis tests and regression models applied to real datasets, with pandas,
SciPy and scikit-learn. The notebooks keep their executed results.

## Contents

### [`practica_final.ipynb`](practica_final.ipynb)

1. **Chi-square test of independence** — does contract type depend on the
   employee's category? On a university teaching payroll (anonymized 2023 data,
   4,042 records). Includes observed and expected frequency matrices with a
   comparative visualization.
2. **Student's t-test** — does the variable `texture_worst` differ between benign
   and malignant diagnoses? On the *Breast Cancer Wisconsin* dataset (Kaggle), with
   prior assumption checks: normality (Shapiro-Wilk) and homogeneity of variances
   (Levene), plus data cleaning.
3. **Logistic regression** — diagnosis classification comparing models with 3, 5
   and all predictor variables, evaluated with accuracy, precision, recall and F1,
   and an analysis of the improvement across scenarios.

### [`regresion_lineal.ipynb`](regresion_lineal.ipynb)

Simple linear regression on production data: what better predicts the number of
finished products, hours worked or rest hours? Comparison by R², coefficient
interpretation and visualization of the regression line.

## Data

| File | Description |
|---|---|
| `Nomina docente.xlsx` | Extract of the 2023 teaching payroll provided in the course, reduced to the three categorical columns used by the analysis (category, contract type and academic degree) — no personal data |
| `Cancer_Data.csv` | Breast Cancer Wisconsin (public Kaggle dataset) |
| `datos_producción.csv` | Hours worked/rest and finished products |

The notebooks read the data from their own folder, so they run without changes.

## Usage

```bash
pip install pandas scipy scikit-learn matplotlib seaborn openpyxl
jupyter notebook practica_final.ipynb
```

## Credits

Team project: Cristian Carrera, Robert De La Cruz, Fraylin Robles and
Angel Abreu.

## License

[MIT](LICENSE)
