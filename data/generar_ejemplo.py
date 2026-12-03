"""Crea data/ventas_ejemplo.csv con datos sintéticos."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 500
df = pd.DataFrame({
    "Fecha": pd.date_range("2025-01-01", periods=n, freq="D").strftime("%Y-%m-%d"),
    "Región": rng.choice(["Norte", "Sur", "Este", "Oeste"], n),
    "Producto": rng.choice(["A", "B", "C"], n),
    "Unidades": rng.integers(1, 50, n),
    "Precio": rng.normal(25, 6, n).round(2),
    "Descuento": rng.uniform(0, 0.3, n).round(3),
})
df["Ventas"] = (df["Unidades"] * df["Precio"] * (1 - df["Descuento"])).round(2)
df.loc[rng.choice(n, 8, replace=False), "Ventas"] *= 6      # outliers
df.loc[rng.choice(n, 25, replace=False), "Precio"] = np.nan  # nulos
df.to_csv("data/ventas_ejemplo.csv", index=False)
print("Listo: data/ventas_ejemplo.csv")
