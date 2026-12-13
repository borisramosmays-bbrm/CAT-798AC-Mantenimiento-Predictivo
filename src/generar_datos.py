# ==============================================
# PROYECTO: Mantenimiento Predictivo CAT 798 AC
# AUTOR: Boris Ramos
# MODULO: Generacion de datos operacionales
# ==============================================

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Configuracion de la simulacion
random.seed(42)

NUM_REGISTROS = 1000
EQUIPO = "CAEX-SIM-001"
FECHA_INICIAL = datetime(2026, 1, 1)

# Directorio de almacenamiento
RAIZ = Path(__file__).resolve().parents[1]
CARPETA_DATOS = RAIZ / "data"
CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

ARCHIVO = CARPETA_DATOS / "datos_operacionales.csv"


def generar_datos():

    datos = []

    for i in range(NUM_REGISTROS):

        fecha = FECHA_INICIAL + timedelta(hours=i)

        presion = random.gauss(250, 10)
        temperatura = random.gauss(65, 4)
        vibracion = random.gauss(2.5, 0.4)

        # Introducir anomalias artificiales
        anomalia = random.random() < 0.05

        if anomalia:
            temperatura += random.uniform(10, 20)
            vibracion += random.uniform(2, 4)

        registro = {
            "fecha_hora": fecha.isoformat(),
            "equipo": EQUIPO,
            "horas_simuladas": i,
            "presion_hidraulica_bar": round(presion, 2),
            "temperatura_hidraulica_c": round(temperatura, 2),
            "vibracion_rms_mm_s": round(vibracion, 2),
            "anomalia_simulada": int(anomalia)
        }

        datos.append(registro)

    return datos


def guardar_datos(datos):

    with open(
        ARCHIVO,
        "w",
        newline="",
        encoding="utf-8"
    ) as archivo:

        escritor = csv.DictWriter(
            archivo,
            fieldnames=datos[0].keys()
        )

        escritor.writeheader()
        escritor.writerows(datos)

    print("Datos generados correctamente.")
    print(f"Registros: {len(datos)}")
    print(f"Archivo: {ARCHIVO}")


if __name__ == "__main__":

    datos = generar_datos()
    guardar_datos(datos)
