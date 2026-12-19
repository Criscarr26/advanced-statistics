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

## Problem and features

The notebooks compare hypothesis tests and regression models on the supplied datasets. They include a chi-square test of independence, assumption checks and a two-sample t-test, logistic regression with 3, 5, and all predictors, and simple linear regression comparing worked hours with rest hours.

The logistic regression uses a stratified 70/30 train/test split with a fixed random seed and reports accuracy, precision, recall, and F1. Features are standardized within each training split to help the solver converge.

## Results

| Analysis | Result |
|---|---|
| Contract type and employee category | Associated: chi-square 718.69, 6 degrees of freedom, p = 5.6e-152 |
| `texture_worst` by diagnosis | Different: mean 23.52 (benign) and 29.32 (malignant), t = -12.23, p = 1.1e-30, Cohen's d = 1.06 |
| Finished products | Worked hours explain 79% of the variation (R² 0.789); rest hours, almost nothing (R² 0.005) |

Shapiro-Wilk rejects normality in both diagnosis groups. With 357 and 212 cases the t-test tolerates it, and a
Mann-Whitney U test, which does not assume normality, reaches the same conclusion (p = 6.5e-30).

| Logistic regression | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| 3 predictors | 0.918 | 0.917 | 0.859 | 0.887 |
| 5 predictors | 0.942 | 0.935 | 0.906 | 0.921 |
| All predictors | 0.971 | 0.984 | 0.938 | 0.960 |

The first version of the notebook did not standardize the features and the solver stopped before converging
(accuracy 0.901, 0.906 and 0.947 on the same split).

## How it works

The notebooks load the local source files, build frequency tables or train/test splits, run the selected statistical tests or regressions, and display the resulting metrics and visualizations. The final notebook uses the four categories present in the supplied payroll extract instead of assuming categories that are not in the file.

## Stack and setup

Python 3.10 or newer is recommended. Runtime packages and Jupyter are declared in `requirements.txt`; pytest is declared in `requirements-dev.txt`.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

## Structure

- `practica_final.ipynb` — chi-square, t-test, and logistic regression analyses
- `regresion_lineal.ipynb` — linear regression comparison
- `Nomina docente.xlsx`, `Cancer_Data.csv`, `datos_producción.csv` — input datasets
- `tests/test_notebooks.py` — executes notebook code cells against the bundled data

## Usage

```bash
python -m pip install -r requirements.txt
jupyter notebook practica_final.ipynb
```

Open `regresion_lineal.ipynb` separately to run the production regression analysis. Run notebooks from this repository directory so their relative data paths resolve.

## Tests

```bash
python -m pytest -q
```

The suite executes all Python code cells in both notebooks with plotting display disabled, then checks the expected row counts, contingency analysis, model scenarios, and regression comparison.

## Data, simulations, and limitations

These analyses use the bundled datasets described above; no synthetic or simulated data is used. The payroll workbook is a 4,042-row extract containing only category, contract type, and academic-degree columns. The breast-cancer data is the public Wisconsin dataset. The production CSV has 50 rows.

The logistic models are demonstrations on one fixed train/test split, not a production diagnosis system or a robust cross-validation study. The t-test checks normality and variance assumptions but does not establish causation. Results depend on these specific datasets.

## Next steps

- Add cross-validation and confidence intervals for model comparisons.
- Record data provenance and license details for every bundled dataset.
- Add focused tests for statistical assumptions and malformed source files.

## Credits

Team project: Cristian Carrera, Robert De La Cruz, Fraylin Robles and
Angel Abreu.

## License

[MIT](LICENSE)
