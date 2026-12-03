"""Construcción del libro de Excel con openpyxl."""
from datetime import datetime
import pandas as pd
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

AZUL = PatternFill("solid", fgColor="1F4E78")
GRIS = PatternFill("solid", fgColor="F2F2F2")
_lado = Side(style="thin", color="BFBFBF")
BORDE = Border(left=_lado, right=_lado, top=_lado, bottom=_lado)


def _limpio(v):
    if v is None or (not isinstance(v, (list, tuple)) and pd.isna(v)):
        return None
    if isinstance(v, pd.Timestamp):
        return v.to_pydatetime()
    return v.item() if hasattr(v, "item") else v


def escribir_df(ws, df, fila=1, col=1, con_indice=False):
    """Escribe un DataFrame con encabezado con estilo. Devuelve la última fila usada."""
    if con_indice:
        df = df.reset_index()
    for j, nombre in enumerate(df.columns):
        c = ws.cell(row=fila, column=col + j, value=str(nombre))
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = AZUL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDE
    for i, fila_vals in enumerate(df.itertuples(index=False), start=1):
        for j, v in enumerate(fila_vals):
            c = ws.cell(row=fila + i, column=col + j, value=_limpio(v))
            c.border = BORDE
            if i % 2 == 0:
                c.fill = GRIS
    return fila + len(df)


def autoajustar(ws, max_ancho=45):
    for col in ws.columns:
        ancho = max((len(str(c.value)) for c in col if c.value is not None), default=8)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(ancho + 3, max_ancho)


def _hoja_df(wb, nombre, df, con_indice=False, congelar=True):
    ws = wb.create_sheet(nombre)
    if df is None or df.empty:
        ws["A1"] = "Sin datos para esta sección."
        return ws
    escribir_df(ws, df, con_indice=con_indice)
    if congelar:
        ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    autoajustar(ws)
    return ws


def construir_reporte(ruta_salida, nombre_origen, df, log, desc, corr, out_res, out_det,
                      frec, grupo_df, hallazgos, imagenes):
    wb = Workbook()
    ws = wb.active
    ws.title = "Resumen"
    ws["A1"] = "Reporte de análisis estadístico automático"
    ws["A1"].font = Font(size=16, bold=True, color="1F4E78")
    datos = [("Archivo de origen", nombre_origen),
             ("Fecha de generación", datetime.now().strftime("%Y-%m-%d %H:%M")),
             ("Filas", len(df)), ("Columnas", df.shape[1])]
    for i, (k, v) in enumerate(datos, start=3):
        ws.cell(row=i, column=1, value=k).font = Font(bold=True)
        ws.cell(row=i, column=2, value=v)
    r = 8
    ws.cell(row=r, column=1, value="Hallazgos automáticos").font = Font(bold=True, size=12)
    for h in hallazgos:
        r += 1
        ws.cell(row=r, column=1, value="• " + h)
    r += 2
    ws.cell(row=r, column=1, value="Limpieza realizada").font = Font(bold=True, size=12)
    for l in log:
        r += 1
        ws.cell(row=r, column=1, value="• " + l)
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 30

    _hoja_df(wb, "Estadisticas", desc, con_indice=True)
    wc = _hoja_df(wb, "Correlaciones", corr, con_indice=True, congelar=False)
    if not corr.empty:
        rango = f"B2:{get_column_letter(corr.shape[1] + 1)}{corr.shape[0] + 1}"
        wc.conditional_formatting.add(rango, ColorScaleRule(
            start_type="num", start_value=-1, start_color="F8696B",
            mid_type="num", mid_value=0, mid_color="FFFFFF",
            end_type="num", end_value=1, end_color="5A8AC6"))
    wo = _hoja_df(wb, "Outliers", out_res)
    if not out_res.empty and not out_det.empty:
        wo.auto_filter.ref = None
        wo.cell(row=out_res.shape[0] + 4, column=1, value="Detalle (máx. 1000 filas)").font = Font(bold=True)
        escribir_df(wo, out_det, fila=out_res.shape[0] + 5)
    _hoja_df(wb, "Categoricas", frec)
    if grupo_df is not None:
        _hoja_df(wb, "Por_grupo", grupo_df)

    wg = wb.create_sheet("Graficos")
    fila = 1
    for img in imagenes:
        if img is None:
            continue
        im = XLImage(str(img))
        wg.add_image(im, f"A{fila}")
        fila += int(im.height / 20) + 3

    _hoja_df(wb, "Datos_limpios", df)
    wb.save(ruta_salida)
    return ruta_salida
