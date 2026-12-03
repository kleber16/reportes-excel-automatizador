"""Punto de entrada: python main.py --entrada data/ventas.csv --salida salida/reporte.xlsx"""
import argparse
from pathlib import Path

from src import charts, stats
from src.cleaner import limpiar
from src.loader import cargar_datos
from src.report import construir_reporte


def generar_reporte(entrada, salida, grupo=None, hoja=0):
    df_raw = cargar_datos(entrada, hoja)
    df, log = limpiar(df_raw)

    desc = stats.descriptivas(df)
    corr = stats.correlacion(df)
    out_res, out_det = stats.outliers_iqr(df)
    frec = stats.frecuencias(df)
    grupo_df = stats.resumen_por_grupo(df, grupo.strip().lower().replace(" ", "_")) if grupo else None
    hall = stats.hallazgos(df, desc, corr, out_res)

    salida = Path(salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    carpeta_img = salida.parent / "graficos"
    carpeta_img.mkdir(exist_ok=True)

    imagenes = [charts.mapa_correlacion(corr, carpeta_img), charts.serie_temporal(df, carpeta_img)]
    imagenes += charts.distribuciones(df, carpeta_img) + charts.barras_categoricas(df, carpeta_img)

    return construir_reporte(salida, Path(entrada).name, df, log, desc, corr, out_res,
                             out_det, frec, grupo_df, hall, imagenes)


def main():
    p = argparse.ArgumentParser(description="Genera un reporte estadístico en Excel.")
    p.add_argument("--entrada", required=True, help="Archivo .csv o .xlsx")
    p.add_argument("--salida", default="salida/reporte.xlsx")
    p.add_argument("--grupo", help="Columna categórica para resumir por grupo")
    p.add_argument("--hoja", default=0, help="Hoja de Excel de entrada (nombre o índice)")
    a = p.parse_args()
    ruta = generar_reporte(a.entrada, a.salida, a.grupo, a.hoja)
    print(f"Reporte generado: {ruta}")


if __name__ == "__main__":
    main()
