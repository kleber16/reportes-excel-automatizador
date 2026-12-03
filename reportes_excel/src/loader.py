"""Carga de datos desde CSV o Excel."""
from pathlib import Path
import pandas as pd


def cargar_datos(ruta, hoja=0) -> pd.DataFrame:
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")
    ext = ruta.suffix.lower()
    if ext == ".csv":
        try:
            return pd.read_csv(ruta)
        except UnicodeDecodeError:
            return pd.read_csv(ruta, encoding="latin-1")
    if ext in (".xlsx", ".xlsm", ".xls"):
        return pd.read_excel(ruta, sheet_name=hoja)
    raise ValueError(f"Formato no soportado: {ext} (usa .csv o .xlsx)")
