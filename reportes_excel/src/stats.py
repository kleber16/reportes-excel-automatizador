"""Cálculos estadísticos con pandas/numpy."""
import numpy as np
import pandas as pd


def columnas_numericas(df):
    return df.select_dtypes(include=np.number).columns.tolist()


def columnas_categoricas(df, max_cat=20):
    cols = df.select_dtypes(include=["object", "category", "string"]).columns
    return [c for c in cols if df[c].nunique() <= max_cat]


def descriptivas(df):
    num = df[columnas_numericas(df)]
    if num.empty:
        return pd.DataFrame()
    d = num.describe().T
    d["mediana"] = num.median()
    d["moda"] = num.apply(lambda s: s.mode().iloc[0] if not s.mode().empty else np.nan)
    d["varianza"] = num.var()
    d["cv_%"] = (num.std() / num.mean().abs() * 100).replace([np.inf, -np.inf], np.nan)
    d["asimetria"] = num.skew()
    d["curtosis"] = num.kurt()
    d["nulos"] = num.isna().sum()
    d["nulos_%"] = d["nulos"] / len(df) * 100
    d = d.rename(columns={"mean": "media", "std": "desv_est", "min": "minimo", "max": "maximo"})
    cols = ["count", "nulos", "nulos_%", "media", "mediana", "moda", "desv_est", "varianza",
            "cv_%", "minimo", "25%", "75%", "maximo", "asimetria", "curtosis"]
    d = d[cols].round(4)
    d.index.name = "variable"
    return d


def correlacion(df):
    cols = columnas_numericas(df)
    if len(cols) < 2:
        return pd.DataFrame()
    c = df[cols].corr().round(3)
    c.index.name = "variable"
    return c


def outliers_iqr(df, k=1.5):
    """Devuelve (resumen, detalle) usando el criterio del rango intercuartílico."""
    filas, detalle = [], []
    for col in columnas_numericas(df):
        s = df[col].dropna()
        if s.empty:
            continue
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        lim_inf, lim_sup = q1 - k * iqr, q3 + k * iqr
        mask = (df[col] < lim_inf) | (df[col] > lim_sup)
        filas.append({"variable": col, "q1": q1, "q3": q3, "iqr": iqr,
                      "limite_inferior": lim_inf, "limite_superior": lim_sup,
                      "n_outliers": int(mask.sum()), "%_outliers": round(mask.mean() * 100, 2)})
        for idx, val in df.loc[mask, col].items():
            detalle.append({"fila": idx, "variable": col, "valor": val})
    resumen = pd.DataFrame(filas).round(4)
    det = pd.DataFrame(detalle, columns=["fila", "variable", "valor"]).head(1000)
    return resumen, det


def frecuencias(df, max_cat=20):
    partes = []
    for col in columnas_categoricas(df, max_cat):
        vc = df[col].value_counts(dropna=False)
        t = pd.DataFrame({"variable": col, "categoria": vc.index.astype(str),
                          "frecuencia": vc.values,
                          "%": (vc.values / len(df) * 100).round(2)})
        partes.append(t)
    return pd.concat(partes, ignore_index=True) if partes else pd.DataFrame()


def resumen_por_grupo(df, grupo):
    if grupo not in df.columns:
        raise KeyError(f"La columna de grupo '{grupo}' no existe.")
    num = [c for c in columnas_numericas(df) if c != grupo]
    g = df.groupby(grupo)[num].agg(["count", "mean", "median", "std"]).round(4)
    g.columns = [f"{a}_{b}" for a, b in g.columns]
    return g.reset_index()


def hallazgos(df, desc, corr, out_resumen):
    """Frases automáticas para la hoja Resumen."""
    h = []
    if not desc.empty:
        for var, fila in desc.iterrows():
            if fila["nulos_%"] > 5:
                h.append(f"'{var}' tiene {fila['nulos_%']:.1f}% de valores nulos.")
            if abs(fila["asimetria"]) > 1:
                h.append(f"'{var}' es asimétrica (asimetría = {fila['asimetria']:.2f}).")
    if not corr.empty:
        c = corr.where(~np.eye(len(corr), dtype=bool)).abs().stack()
        if not c.empty:
            a, b = c.idxmax()
            h.append(f"Correlación más fuerte: '{a}' vs '{b}' (r = {corr.loc[a, b]:.2f}).")
    if not out_resumen.empty:
        for _, f in out_resumen[out_resumen["n_outliers"] > 0].iterrows():
            h.append(f"'{f['variable']}' tiene {int(f['n_outliers'])} outliers ({f['%_outliers']}%).")
    return h or ["No se detectaron hallazgos relevantes automáticamente."]
