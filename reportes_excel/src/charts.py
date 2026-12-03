"""Gráficos con matplotlib (se guardan como PNG para insertarlos en Excel)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from .stats import columnas_numericas, columnas_categoricas

MAX_VARS = 6


def distribuciones(df, carpeta):
    rutas = []
    for col in columnas_numericas(df)[:MAX_VARS]:
        s = df[col].dropna()
        if s.empty:
            continue
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6), gridspec_kw={"width_ratios": [3, 1]})
        a1.hist(s, bins=20, color="#2E75B6", edgecolor="white")
        a1.axvline(s.mean(), color="red", ls="--", label=f"media {s.mean():.2f}")
        a1.axvline(s.median(), color="green", ls="-.", label=f"mediana {s.median():.2f}")
        a1.set_title(f"Distribución de {col}")
        a1.legend()
        a2.boxplot(s, vert=True)
        a2.set_title("Boxplot")
        fig.tight_layout()
        ruta = Path(carpeta) / f"dist_{col}.png"
        fig.savefig(ruta, dpi=110)
        plt.close(fig)
        rutas.append(ruta)
    return rutas


def mapa_correlacion(corr, carpeta):
    if corr.empty:
        return None
    n = len(corr)
    fig, ax = plt.subplots(figsize=(max(5, n * 0.9), max(4, n * 0.8)))
    im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(n)); ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(n)); ax.set_yticklabels(corr.index)
    for i in range(n):
        for j in range(n):
            ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax)
    ax.set_title("Matriz de correlación")
    fig.tight_layout()
    ruta = Path(carpeta) / "correlacion.png"
    fig.savefig(ruta, dpi=110)
    plt.close(fig)
    return ruta


def barras_categoricas(df, carpeta):
    rutas = []
    for col in columnas_categoricas(df)[:3]:
        vc = df[col].value_counts().head(10)
        fig, ax = plt.subplots(figsize=(7, 3.6))
        ax.bar(vc.index.astype(str), vc.values, color="#70AD47")
        ax.set_title(f"Frecuencia de {col}")
        plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
        fig.tight_layout()
        ruta = Path(carpeta) / f"cat_{col}.png"
        fig.savefig(ruta, dpi=110)
        plt.close(fig)
        rutas.append(ruta)
    return rutas


def serie_temporal(df, carpeta):
    fechas = [c for c in df.columns if np.issubdtype(df[c].dtype, np.datetime64)]
    nums = columnas_numericas(df)
    if not fechas or not nums:
        return None
    f, v = fechas[0], nums[0]
    s = df.dropna(subset=[f, v]).sort_values(f)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(s[f], s[v], color="#C55A11")
    ax.set_title(f"{v} a lo largo del tiempo")
    fig.autofmt_xdate()
    fig.tight_layout()
    ruta = Path(carpeta) / "serie_temporal.png"
    fig.savefig(ruta, dpi=110)
    plt.close(fig)
    return ruta
