import json
from pathlib import Path

import matplotlib
import pytest


ROOT = Path(__file__).resolve().parents[1]
matplotlib.use("Agg")


def execute_notebook(name):
    notebook = json.loads((ROOT / name).read_text(encoding="utf-8"))
    namespace = {"display": lambda *_args, **_kwargs: None}
    import matplotlib.pyplot as plt

    plt.show = lambda *_args, **_kwargs: None
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        compile(source, f"{name}:cell {index}", "exec")
        exec(source, namespace)
    return namespace


@pytest.mark.parametrize("name", ["practica_final.ipynb", "regresion_lineal.ipynb"])
def test_notebook_executes_all_code_cells_from_repository_data(name, monkeypatch):
    monkeypatch.chdir(ROOT)
    namespace = execute_notebook(name)
    assert namespace


def test_final_notebook_computes_chi_square_and_three_logistic_scenarios(monkeypatch):
    monkeypatch.chdir(ROOT)
    namespace = execute_notebook("practica_final.ipynb")
    assert namespace["observed_frequencies"].to_numpy().sum() == 4042
    assert 0 <= namespace["p"] <= 1
    # Both the t-test and the test without the normality assumption must support the same conclusion.
    assert namespace["p_value"] < 0.05 and namespace["rank_test"].pvalue < 0.05
    assert namespace["effect_size"] > 0
    assert len(namespace["results"]) == 3
    assert all(set(result) == {"Accuracy", "Precision", "Recall", "F1"} for result in namespace["results"])


def test_linear_notebook_supports_its_documented_comparison(monkeypatch):
    monkeypatch.chdir(ROOT)
    namespace = execute_notebook("regresion_lineal.ipynb")
    assert len(namespace["df"]) == 50
    assert namespace["r2_trabajadas"] > namespace["r2_descanso"]
