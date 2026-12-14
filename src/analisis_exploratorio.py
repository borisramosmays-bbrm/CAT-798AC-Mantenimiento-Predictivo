# ==============================================
# PROYECTO: Mantenimiento Predictivo CAT 798 AC
# AUTOR: Boris Ramos
# MODULO: Analisis exploratorio de datos (EDA)
# ==============================================

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==============================================
# 1. CONFIGURACION DE RUTAS
# ==============================================

RAIZ = Path(__file__).resolve().parents[1]

ARCHIVO = RAIZ / "data" / "datos_operacionales.csv"

GRAFICOS = RAIZ / "reports" / "graficos"

GRAFICOS.mkdir(parents=True, exist_ok=True)

# ==============================================
# 2. CARGAR DATOS
# ==============================================

df = pd.read_csv(ARCHIVO)

df["fecha_hora"] = pd.to_datetime(df["fecha_hora"])

df = df.sort_values("fecha_hora")

variables = {
    "presion_hidraulica_bar": "Presion hidraulica (bar)",
    "temperatura_hidraulica_c": "Temperatura hidraulica (C)",
    "vibracion_rms_mm_s": "Vibracion RMS (mm/s)"
}

anomalias = df[df["anomalia_simulada"] == 1]

sns.set_theme(style="whitegrid")

# ==============================================
# 3. GRAFICOS DE TENDENCIAS
# ==============================================

for columna, nombre in variables.items():

    plt.figure(figsize=(14, 6))

    plt.plot(
        df["horas_simuladas"],
        df[columna],
        label="Medicion simulada",
        linewidth=0.8,
        alpha=0.7
    )

    plt.scatter(
        anomalias["horas_simuladas"],
        anomalias[columna],
        color="red",
        s=18,
        label="Anomalia simulada"
    )

    plt.title(f"CAT 798 AC - {nombre}")

    plt.xlabel("Horas simuladas")
    plt.ylabel(nombre)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        GRAFICOS / f"tendencia_{columna}.png",
        dpi=150
    )

    plt.close()

# ==============================================
# 4. HISTOGRAMAS
# ==============================================

for columna, nombre in variables.items():

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=df,
        x=columna,
        bins=40,
        kde=True
    )

    plt.title(f"Distribucion - {nombre}")
    plt.xlabel(nombre)
    plt.ylabel("Frecuencia")

    plt.tight_layout()

    plt.savefig(
        GRAFICOS / f"histograma_{columna}.png",
        dpi=150
    )

    plt.close()

# ==============================================
# 5. DIAGRAMAS DE CAJA
# ==============================================

for columna, nombre in variables.items():

    plt.figure(figsize=(9, 6))

    sns.boxplot(
        data=df,
        x="anomalia_simulada",
        y=columna
    )

    plt.title(f"Boxplot - {nombre}")
    plt.xlabel("Etiqueta simulada: 0 normal / 1 anomalia")
    plt.ylabel(nombre)

    plt.tight_layout()

    plt.savefig(
        GRAFICOS / f"boxplot_{columna}.png",
        dpi=150
    )

    plt.close()

# ==============================================
# 6. MATRIZ DE CORRELACION
# ==============================================

correlacion = df[list(variables)].corr()

plt.figure(figsize=(9, 7))

sns.heatmap(
    correlacion,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    center=0
)

plt.title("CAT 798 AC - Matriz de correlacion")

plt.tight_layout()

plt.savefig(
    GRAFICOS / "matriz_correlacion.png",
    dpi=150
)

plt.close()

correlacion.to_csv(
    RAIZ / "reports" / "matriz_correlacion.csv"
)

# ==============================================
# 7. TEMPERATURA VS VIBRACION
# ==============================================

plt.figure(figsize=(10, 7))

sns.scatterplot(
    data=df,
    x="temperatura_hidraulica_c",
    y="vibracion_rms_mm_s",
    hue="anomalia_simulada",
    palette={0: "blue", 1: "red"},
    alpha=0.7
)

plt.title("Temperatura vs Vibracion RMS")
plt.xlabel("Temperatura hidraulica (C)")
plt.ylabel("Vibracion RMS (mm/s)")

plt.tight_layout()

plt.savefig(
    GRAFICOS / "temperatura_vs_vibracion.png",
    dpi=150
)

plt.close()

# ==============================================
# 8. MEDIA MOVIL DE 24 REGISTROS HORARIOS
# ==============================================

for columna, nombre in variables.items():

    media_movil = df[columna].rolling(
        window=24
    ).mean()

    plt.figure(figsize=(14, 6))

    plt.plot(
        df["horas_simuladas"],
        df[columna],
        alpha=0.35,
        label="Dato original"
    )

    plt.plot(
        df["horas_simuladas"],
        media_movil,
        linewidth=2,
        label="Media movil de 24 registros"
    )

    plt.title(f"Media movil - {nombre}")
    plt.xlabel("Horas simuladas")
    plt.ylabel(nombre)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        GRAFICOS / f"media_movil_{columna}.png",
        dpi=150
    )

    plt.close()

# ==============================================
# 9. RESULTADOS FINALES
# ==============================================

print("=" * 60)
print("ANALISIS EXPLORATORIO CAT 798 AC")
print("=" * 60)

print(f"Registros analizados: {len(df)}")

print(f"Anomalias simuladas: {len(anomalias)}")

print(f"Porcentaje: {len(anomalias) / len(df) * 100:.2f}%")

print("\nMATRIZ DE CORRELACION:")

print(correlacion.round(3))

print("\nGraficos generados correctamente.")

print(f"Carpeta de salida: {GRAFICOS}")

print("ESTADO FINAL: ANALISIS COMPLETADO")
