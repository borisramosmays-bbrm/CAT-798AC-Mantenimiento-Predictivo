# ==============================================
# PROYECTO: Mantenimiento Predictivo CAT 798 AC
# AUTOR: Boris Ramos
# MODULO: Validacion de calidad de datos
# ==============================================

import pandas as pd
import numpy as np
from pathlib import Path

# Rutas del proyecto
RAIZ = Path(__file__).resolve().parents[1]
ARCHIVO = RAIZ / "data" / "datos_operacionales.csv"
REPORTES = RAIZ / "reports"

REPORTES.mkdir(parents=True, exist_ok=True)

# Cargar datos
df = pd.read_csv(ARCHIVO)

print("=" * 60)
print("VALIDACION DE CALIDAD DE DATOS - CAT 798 AC")
print("=" * 60)

# Columnas esperadas
columnas = [
    "fecha_hora",
    "equipo",
    "horas_simuladas",
    "presion_hidraulica_bar",
    "temperatura_hidraulica_c",
    "vibracion_rms_mm_s",
    "anomalia_simulada"
]

if list(df.columns) != columnas:
    raise ValueError("Estructura del CSV incorrecta.")

# Validar fechas
fechas = pd.to_datetime(
    df["fecha_hora"], errors="coerce"
)

# Variables numericas
variables = [
    "horas_simuladas",
    "presion_hidraulica_bar",
    "temperatura_hidraulica_c",
    "vibracion_rms_mm_s"
]

numericos = df[variables].apply(
    pd.to_numeric, errors="coerce"
)

etiquetas = pd.to_numeric(
    df["anomalia_simulada"], errors="coerce"
)

# Controles de calidad
controles = {
    "Cantidad de registros": len(df) == 1000,
    "Cantidad de columnas": len(df.columns) == 7,
    "Valores nulos": df.isna().sum().sum() == 0,
    "Registros duplicados": df.duplicated().sum() == 0,
    "Fechas validas": fechas.notna().all(),
    "Continuidad temporal": (
        fechas.diff().iloc[1:] == pd.Timedelta(hours=1)
    ).all(),
    "Valores numericos validos": (
        np.isfinite(numericos).all().all()
    ),
    "Sin valores negativos": (
        numericos.ge(0).all().all()
    ),
    "Etiquetas validas": etiquetas.isin([0, 1]).all(),
    "Secuencia de horas": (
        numericos["horas_simuladas"] == range(len(df))
    ).all()
}

# Generar reporte
reporte = pd.DataFrame([
    {
        "control": nombre,
        "resultado": "APROBADO" if estado else "RECHAZADO"
    }
    for nombre, estado in controles.items()
])

print(reporte.to_string(index=False))

# Porcentaje de controles aprobados
calidad = 100 * sum(controles.values()) / len(controles)

print("\nCALIDAD DE DATOS:")
print(f"Controles aprobados: {calidad:.2f}%")

# Anomalias simuladas
anomalias = etiquetas.eq(1).sum()
porcentaje = anomalias / len(df) * 100 if len(df) else 0

print("\nANOMALIAS SIMULADAS:")
print(f"Cantidad: {anomalias}")
print(f"Porcentaje: {porcentaje:.2f}%")

# Estadistica descriptiva
print("\nESTADISTICA DESCRIPTIVA:")
estadisticas = numericos.describe().round(2)
print(estadisticas)

# Guardar reportes
reporte.to_csv(
    REPORTES / "reporte_calidad.csv",
    index=False
)

estadisticas.to_csv(
    REPORTES / "estadistica_descriptiva.csv"
)

print("\nReportes generados correctamente.")

if all(controles.values()):
    print("ESTADO FINAL: DATOS APROBADOS")
else:
    print("ESTADO FINAL: REQUIERE REVISION")