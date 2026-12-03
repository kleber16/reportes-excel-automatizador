import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pandas as pd
from src import stats
from src.cleaner import limpiar


def _df():
    return pd.DataFrame({"x": [1, 2, 3, 4, 100], "y": [2, 4, 6, 8, 10], "g": list("aabbb")})


def test_descriptivas():
    d = stats.descriptivas(_df())
    assert d.loc["x", "mediana"] == 3
    assert d.loc["y", "media"] == 6


def test_correlacion():
    c = stats.correlacion(_df().assign(z=lambda d: d.y * 2))
    assert c.loc["y", "z"] == 1.0


def test_outliers():
    res, det = stats.outliers_iqr(_df())
    assert res.set_index("variable").loc["x", "n_outliers"] == 1
    assert det.iloc[0]["valor"] == 100


def test_limpiar():
    df, log = limpiar(pd.DataFrame({" Nombre Col ": ["1,5", "2,5", "3", "3"], "b": ["a", "b", "c", "c"]}))
    assert "nombre_col" in df.columns
    assert df["nombre_col"].dtype.kind in "fi"
    assert len(df) == 3


if __name__ == "__main__":
    for nombre, f in list(globals().items()):
        if nombre.startswith("test_"):
            f(); print("OK", nombre)
