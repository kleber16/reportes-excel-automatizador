"""Limpieza básica y registro de lo que se hizo."""
import pandas as pd


def limpiar(df: pd.DataFrame):
    """Devuelve (df_limpio, log) donde log es una lista de acciones realizadas."""
    log = []
    df = df.copy()

    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    log.append("Nombres de columnas normalizados (minúsculas, sin espacios).")

    antes = len(df)
    df = df.drop_duplicates()
    if antes - len(df):
        log.append(f"Se eliminaron {antes - len(df)} filas duplicadas.")

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()
        convertido = pd.to_numeric(df[col].str.replace(",", ".", regex=False), errors="coerce")
        validos = df[col].notna().sum()
        if validos and convertido.notna().sum() / validos > 0.9:
            df[col] = convertido
            log.append(f"Columna '{col}' convertida a numérica.")
        elif "fecha" in col or "date" in col:
            parsed = pd.to_datetime(df[col], errors="coerce")
            if validos and parsed.notna().sum() / validos > 0.9:
                df[col] = parsed
                log.append(f"Columna '{col}' convertida a fecha.")
            else:
                df[col] = df[col].astype("object")
        else:
            df[col] = df[col].astype("object")

    nulos = int(df.isna().sum().sum())
    log.append(f"Valores nulos restantes: {nulos} (no se imputan; se reportan en estadísticas).")
    return df, log
