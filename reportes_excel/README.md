# 📊 Automatizador de Análisis Estadístico y Reportes en Excel

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![openpyxl](https://img.shields.io/badge/openpyxl-3.1-green)
![matplotlib](https://img.shields.io/badge/matplotlib-3.7%2B-orange)
![Licencia](https://img.shields.io/badge/licencia-MIT-lightgrey)

Herramienta de línea de comandos que toma una tabla de datos (CSV o Excel), la **limpia**, calcula un **análisis estadístico completo**, genera **gráficos** y entrega todo en un **libro de Excel formateado y listo para presentar**, con un solo comando.

> Pensado para automatizar una tarea que normalmente se hace a mano: abrir los datos, limpiarlos, sacar estadísticas, hacer gráficos y armar un informe.

---

## 📑 Tabla de contenidos

1. [¿Para qué sirve?](#-para-qué-sirve)
2. [Características](#-características)
3. [Vista previa](#-vista-previa)
4. [Instalación](#-instalación)
5. [Uso rápido](#-uso-rápido)
6. [Parámetros](#-parámetros)
7. [Formato de los datos de entrada](#-formato-de-los-datos-de-entrada)
8. [Contenido del reporte](#-contenido-del-reporte)
9. [Cómo funciona por dentro](#-cómo-funciona-por-dentro)
10. [Estructura del proyecto](#-estructura-del-proyecto)
11. [Pruebas](#-pruebas)
12. [Limitaciones conocidas](#-limitaciones-conocidas)
13. [Posibles mejoras](#-posibles-mejoras)
14. [Autor](#-autor)
15. [Licencia](#-licencia)

---

## 🎯 ¿Para qué sirve?

En cualquier negocio, laboratorio o curso se trabaja con tablas de datos: ventas, producción, inventario, notas, mediciones. Analizarlas suele implicar los mismos pasos repetitivos:

1. Abrir el archivo y revisar que esté en orden.
2. Corregir duplicados, textos mal formateados y valores faltantes.
3. Calcular promedios, dispersión, correlaciones y valores atípicos.
4. Hacer gráficos.
5. Pasar todo a un informe presentable.

Este programa **hace esos cinco pasos automáticamente**. Sirve para:

| Caso de uso                                | Ejemplo                                                                        |
| ------------------------------------------ | ------------------------------------------------------------------------------ |
| **Reportes de negocio**              | Resumir ventas por sucursal, producto o región.                               |
| **Control de calidad y producción** | Detectar valores atípicos en mediciones o tiempos.                            |
| **Exploración rápida de datos**    | Conocer la forma de un dataset antes de un análisis más profundo.            |
| **Trabajos académicos**             | Obtener estadística descriptiva y gráficos de una práctica o laboratorio.   |
| **Servicio a clientes**              | Entregar un reporte uniforme a partir de los archivos que cada cliente envíe. |

Al no tener columnas fijas, funciona con **cualquier tabla** que tenga encabezados en la primera fila.

---

## ✨ Características

- 📥 **Lectura de CSV y Excel** (`.csv`, `.xlsx`, `.xlsm`, `.xls`), con selección de hoja.
- 🧹 **Limpieza automática** con registro de cada acción realizada:
  - normaliza nombres de columnas (minúsculas, sin espacios);
  - elimina filas duplicadas;
  - convierte a número el texto numérico (admite coma decimal, como `"1,5"`);
  - convierte a fecha las columnas cuyo nombre contiene `fecha` o `date`.
- 📐 **Estadística descriptiva**: media, mediana, moda, desviación estándar, varianza, coeficiente de variación, cuartiles, mínimo, máximo, asimetría, curtosis y porcentaje de nulos.
- 🔗 **Matriz de correlación** con escala de color en Excel.
- 🚨 **Detección de outliers** por el método del rango intercuartílico (IQR), con detalle fila por fila.
- 🗂️ **Frecuencias** de variables categóricas y **resumen por grupo**.
- 💡 **Hallazgos automáticos** redactados en lenguaje natural (por ejemplo: *"'ventas' tiene 9 outliers (1.8%)"*).
- 📈 **Gráficos** con matplotlib: histogramas con boxplot, mapa de calor de correlaciones, barras por categoría y serie temporal.
- 📗 **Excel profesional**: encabezados con estilo, filtros, paneles congelados, columnas autoajustadas y gráficos incrustados.

---

## 🖼️ Vista previa

| Mapa de correlación                  | Distribución de una variable          |
| ------------------------------------- | -------------------------------------- |
| ![Correlación](docs/correlacion.png) | ![Distribución](docs/dist_ventas.png) |

> Gráficos generados con los datos sintéticos de ejemplo incluidos en el repositorio.

---

## 🛠️ Instalación

### Requisitos

- **Python 3.10 o superior** ([descargar](https://www.python.org/downloads/)).
  En Windows, marca la casilla **"Add python.exe to PATH"** durante la instalación.

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/kleber16/reportes-excel-automatizador.git
cd reportes-excel-automatizador

# 2. (Opcional pero recomendado) crear un entorno virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3. Instalar dependencias
python -m pip install -r requirements.txt
```

---

## 🚀 Uso rápido

### 1. Probar con datos de ejemplo

```bash
python data/generar_ejemplo.py
python main.py --entrada data/ventas_ejemplo.csv --salida salida/reporte.xlsx --grupo producto
```

### 2. Abrir el reporte

```bash
# Windows
start salida\reporte.xlsx
# macOS
open salida/reporte.xlsx
# Linux
xdg-open salida/reporte.xlsx
```

> ⚠️ **Cierra el archivo en Excel antes de volver a generarlo.** Si está abierto, Windows bloquea la escritura y aparece `PermissionError`.

### 3. Usar tus propios datos

```bash
python main.py --entrada mis_datos.xlsx --salida salida/mi_reporte.xlsx --grupo sucursal --hoja "Enero"
```

---

## ⚙️ Parámetros

| Parámetro    | Obligatorio | Descripción                                                        | Valor por defecto       |
| ------------- | :---------: | ------------------------------------------------------------------- | ----------------------- |
| `--entrada` |     ✅     | Ruta del archivo `.csv` o `.xlsx` a analizar.                   | —                      |
| `--salida`  |     ❌     | Ruta del reporte Excel a generar.                                   | `salida/reporte.xlsx` |
| `--grupo`   |     ❌     | Columna categórica por la que se resumen las variables numéricas. | Sin resumen por grupo   |
| `--hoja`    |     ❌     | Hoja del Excel de entrada (nombre o índice).                       | `0` (la primera)      |

**Notas:**

- El nombre de la columna en `--grupo` se normaliza igual que en la limpieza, por lo que `Producto` y `producto` funcionan igual.
- En PowerShell, los caracteres con tilde pueden dar problemas en la consola. Si es así, usa una columna sin tilde en `--grupo`.

---

## 📥 Formato de los datos de entrada

El programa espera una **tabla plana**:

- La **primera fila** contiene los nombres de las columnas.
- Cada fila posterior es un registro.
- Sin filas de título ni celdas combinadas por encima de la tabla.

Ejemplo:

| Fecha      | Región | Producto | Unidades | Precio | Descuento | Ventas |
| ---------- | ------- | -------- | -------: | -----: | --------: | -----: |
| 2025-01-01 | Norte   | A        |       40 |  24.42 |     0.226 | 756.04 |
| 2025-01-02 | Oeste   | B        |       37 |  31.77 |     0.246 | 886.32 |

No hay columnas obligatorias: el programa detecta solos los tipos de cada una.

---

## 📗 Contenido del reporte

El archivo Excel generado contiene 8 hojas:

| Hoja                    | Contenido                                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------------------- |
| **Resumen**       | Archivo de origen, fecha de generación, filas y columnas, hallazgos automáticos y registro de limpieza. |
| **Estadisticas**  | Estadística descriptiva completa por variable numérica.                                                 |
| **Correlaciones** | Matriz de correlación de Pearson con escala de color (rojo = negativa, azul = positiva).                 |
| **Outliers**      | Límites IQR y cantidad de valores atípicos por variable, más el detalle fila por fila (hasta 1000).    |
| **Categoricas**   | Frecuencia absoluta y porcentaje de cada categoría.                                                      |
| **Por_grupo**     | Conteo, media, mediana y desviación por grupo (solo si se usa `--grupo`).                              |
| **Graficos**      | Todas las visualizaciones insertadas en una hoja.                                                         |
| **Datos_limpios** | Los datos después de la limpieza.                                                                        |

Los gráficos también se guardan como imágenes PNG en `salida/graficos/`.

> El Excel contiene **valores ya calculados**. No es un archivo con fórmulas dinámicas: si cambian los datos, hay que volver a ejecutar el programa.

---

## 🔍 Cómo funciona por dentro

El flujo es una cadena de módulos, cada uno con una única responsabilidad, coordinados por `main.py`:

```
 archivo CSV/Excel
        │
        ▼
 ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
 │  loader.py  │──▶│ cleaner.py  │──▶│  stats.py   │──▶│  charts.py  │──▶│  report.py  │
 │   cargar    │   │   limpiar   │   │   calcular  │   │  graficar   │   │ armar Excel │
 └─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘
                                                                                 │
                                                                                 ▼
                                                                         reporte.xlsx
```

1. **`loader.py`**: lee el archivo con pandas según su extensión.
2. **`cleaner.py`**: normaliza y limpia, y devuelve el DataFrame junto con un log de acciones.
3. **`stats.py`**: calcula descriptivas, correlaciones, outliers (IQR), frecuencias, resumen por grupo y los hallazgos automáticos.
4. **`charts.py`**: genera los gráficos con matplotlib (backend `Agg`, sin ventana) y los guarda como PNG.
5. **`report.py`**: construye el libro con openpyxl, aplica estilos e inserta los gráficos.

### Criterio de outliers (IQR)

Un valor se considera atípico si cae fuera de:

```
[ Q1 − 1.5 × IQR ,  Q3 + 1.5 × IQR ]      donde IQR = Q3 − Q1
```

El factor 1.5 es configurable en `stats.outliers_iqr(df, k=1.5)`.

### Hallazgos automáticos

Se generan frases cuando se cumple alguna regla:

- una variable tiene más de **5 %** de nulos;
- el valor absoluto de la asimetría supera **1**;
- se identifica la **correlación más fuerte** entre dos variables;
- una variable tiene outliers.

---

## 📁 Estructura del proyecto

```
.
├── main.py                  # Punto de entrada (CLI) y orquestación
├── requirements.txt         # Dependencias
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── loader.py            # Carga de CSV / Excel
│   ├── cleaner.py           # Limpieza y log de acciones
│   ├── stats.py             # Cálculos estadísticos
│   ├── charts.py            # Gráficos con matplotlib
│   └── report.py            # Construcción del Excel con openpyxl
├── data/
│   └── generar_ejemplo.py   # Genera datos sintéticos de ventas
├── tests/
│   └── test_stats.py        # Pruebas básicas
├── docs/                    # Imágenes para este README
└── salida/                  # Reportes y gráficos generados (ignorado por git)
```

---

## 🧪 Pruebas

```bash
python tests/test_stats.py
```

Salida esperada:

```
OK test_descriptivas
OK test_correlacion
OK test_outliers
OK test_limpiar
```

Las pruebas verifican las estadísticas descriptivas, la correlación, la detección de outliers y la limpieza de datos. También son compatibles con `pytest`.

---

## ⚠️ Limitaciones conocidas

- Requiere una tabla con encabezados en la primera fila.
- Las fechas se detectan solo si el nombre de la columna contiene `fecha` o `date`.
- Los valores nulos se **reportan pero no se imputan**.
- Los gráficos se limitan a 6 variables numéricas y 3 categóricas.
- Las columnas categóricas con más de 20 valores distintos (por ejemplo, nombres de clientes) se omiten.
- El Excel contiene valores estáticos, no fórmulas.

---

## 🗺️ Posibles mejoras

- [ ] Pruebas de hipótesis (t-test, chi-cuadrado, ANOVA) con `scipy`.
- [ ] Regresión lineal y análisis de residuos.
- [ ] Archivo de configuración (logo, colores, columnas a incluir) para personalizar el reporte por cliente.
- [ ] Interfaz gráfica con Tkinter o Streamlit.
- [ ] Nombre de salida con fecha y hora para no sobrescribir reportes.
- [ ] Opciones de imputación de nulos.
- [ ] Exportación adicional a PDF.

---

## 👤 Autor

**Kleber Bauza**
Estudiante de Ingeniería de Sistemas e Ingeniería de Producción — Universidad Metropolitana.

---

## 📄 Licencia

Distribuido bajo la licencia **MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más información.
