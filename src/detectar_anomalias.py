# ==============================================
# PROYECTO: Mantenimiento Predictivo CAT 798 AC
# AUTOR: Boris Ramos
# MODULO: Deteccion de anomalias - Isolation Forest
# ==============================================

from pathlib import Path

import pandas as pd
import joblib
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.ensemble import IsolationForest

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# ==============================================
# 1. CONFIGURACION DE RUTAS
# ==============================================

RAIZ = Path(__file__).resolve().parents[1]

ARCHIVO = RAIZ / "data" / "datos_operacionales.csv"

REPORTES = RAIZ / "reports"

GRAFICOS = REPORTES / "graficos"

MODELOS = RAIZ / "models"

REPORTES.mkdir(parents=True, exist_ok=True)
GRAFICOS.mkdir(parents=True, exist_ok=True)
MODELOS.mkdir(parents=True, exist_ok=True)

# ==============================================
# 2. CARGAR DATOS OPERACIONALES
# ==============================================

df = pd.read_csv(ARCHIVO)

df["fecha_hora"] = pd.to_datetime(df["fecha_hora"])

df = df.sort_values("fecha_hora").reset_index(drop=True)

VARIABLES = [
    "presion_hidraulica_bar",
    "temperatura_hidraulica_c",
    "vibracion_rms_mm_s"
]

X = df[VARIABLES]

y = df["anomalia_simulada"]

# ==============================================
# 3. SEPARACION CRONOLOGICA 80/20
# ==============================================

corte = int(len(df) * 0.80)

X_train = X.iloc[:corte].copy()

X_test = X.iloc[corte:].copy()

y_test = y.iloc[corte:].copy()

print("=" * 60)
print("MACHINE LEARNING - CAT 798 AC")
print("=" * 60)

print(f"Registros totales: {len(df)}")
print(f"Entrenamiento: {len(X_train)}")
print(f"Evaluacion: {len(X_test)}")

# ==============================================
# 4. CONFIGURAR ISOLATION FOREST
# ==============================================

modelo = IsolationForest(
    n_estimators=200,
    contamination=0.05,
    random_state=42,
    n_jobs=-1
)

# ==============================================
# 5. ENTRENAR EL MODELO
# ==============================================

modelo.fit(X_train)

print("\nModelo entrenado correctamente.")

# ==============================================
# 6. DETECTAR ANOMALIAS EN EVALUACION
# ==============================================

predicciones = modelo.predict(X_test)

# Isolation Forest:
#  1 = Normal
# -1 = Anomalia

# Convertir a nuestras etiquetas:
# 0 = Normal
# 1 = Anomalia

y_pred = (predicciones == -1).astype(int)

# ==============================================
# 7. EVALUAR EL MODELO
# ==============================================

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test,
    y_pred,
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    zero_division=0
)

matriz = confusion_matrix(
    y_test,
    y_pred,
    labels=[0, 1]
)

tn, fp, fn, tp = matriz.ravel()

# ==============================================
# 8. MOSTRAR RESULTADOS
# ==============================================

print("\nRESULTADOS DEL MODELO")

print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-Score:  {f1:.4f}")

print("\nMATRIZ DE CONFUSION")

print(matriz)

print(f"Verdaderos negativos: {tn}")
print(f"Falsos positivos:     {fp}")
print(f"Falsos negativos:     {fn}")
print(f"Verdaderos positivos: {tp}")

print("\nREPORTE DE CLASIFICACION")

print(
    classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        target_names=["Normal", "Anomalia"],
        zero_division=0
    )
)

# ==============================================
# 9. GUARDAR METRICAS
# ==============================================

metricas = pd.DataFrame({
    "Indicador": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1-Score",
        "Verdaderos negativos",
        "Falsos positivos",
        "Falsos negativos",
        "Verdaderos positivos",
        "Registros entrenamiento",
        "Registros evaluacion"
    ],

    "Valor": [
        accuracy,
        precision,
        recall,
        f1,
        tn,
        fp,
        fn,
        tp,
        len(X_train),
        len(X_test)
    ]
})

metricas.to_csv(
    REPORTES / "metricas_modelo.csv",
    index=False
)

# ==============================================
# 10. GUARDAR RESULTADOS DE DETECCION
# ==============================================

resultados = df.iloc[corte:].copy()

resultados["anomalia_detectada"] = y_pred

resultados["score_anomalia"] = (
    -modelo.decision_function(X_test)
)

resultados["estado_modelo"] = (
    resultados["anomalia_detectada"].map({
        0: "NORMAL",
        1: "ANOMALIA"
    })
)

resultados.to_csv(
    REPORTES / "anomalias_detectadas.csv",
    index=False
)

# ==============================================
# 11. GRAFICO MATRIZ DE CONFUSION
# ==============================================

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 6))

sns.heatmap(
    matriz,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Normal", "Anomalia"],
    yticklabels=["Normal", "Anomalia"]
)

plt.title("CAT 798 AC - Matriz de confusion")

plt.xlabel("Prediccion del modelo")
plt.ylabel("Etiqueta simulada")

plt.tight_layout()

plt.savefig(
    GRAFICOS / "matriz_confusion.png",
    dpi=150
)

plt.close()

# ==============================================
# 12. GRAFICO DE ANOMALIAS DETECTADAS
# ==============================================

plt.figure(figsize=(11, 7))

sns.scatterplot(
    data=resultados,
    x="temperatura_hidraulica_c",
    y="vibracion_rms_mm_s",
    hue="estado_modelo",
    palette={
        "NORMAL": "blue",
        "ANOMALIA": "red"
    },
    s=45,
    alpha=0.8
)

plt.title(
    "CAT 798 AC - Deteccion mediante Isolation Forest"
)

plt.xlabel("Temperatura hidraulica (C)")
plt.ylabel("Vibracion RMS (mm/s)")

plt.tight_layout()

plt.savefig(
    GRAFICOS / "anomalias_detectadas.png",
    dpi=150
)

plt.close()

# ==============================================
# 13. GUARDAR MODELO ENTRENADO
# ==============================================

joblib.dump(
    modelo,
    MODELOS / "isolation_forest.joblib"
)

# ==============================================
# 14. RESULTADO FINAL
# ==============================================

print("\n" + "=" * 60)

print("ARCHIVOS GENERADOS CORRECTAMENTE")

print("Modelo: isolation_forest.joblib")
print("Reporte: metricas_modelo.csv")
print("Reporte: anomalias_detectadas.csv")
print("Grafico: matriz_confusion.png")
print("Grafico: anomalias_detectadas.png")

print("\nESTADO FINAL: MODELO ENTRENADO Y EVALUADO")

print("=" * 60)