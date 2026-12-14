# ==========================================================
# PROYECTO: Mantenimiento Predictivo CAT 798 AC
# AUTOR: Boris Ramos
# MODULO: Dashboard interactivo
# ==========================================================

from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib

# ==========================================================
# 1. CONFIGURACION DE LA PAGINA
# ==========================================================

st.set_page_config(
    page_title="CAT 798 AC | Mantenimiento Predictivo",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# 2. DISEÑO INDUSTRIAL
# ==========================================================

st.markdown("""
<style>

.stApp {
    background-color: #111827;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #1F2937;
}

[data-testid="stMetric"] {
    background-color: #1F2937;
    border: 1px solid #374151;
    border-left: 4px solid #FFCD11;
    padding: 15px;
    border-radius: 8px;
}

h1, h2, h3 {
    color: #FFCD11 !important;
}

.stButton > button {
    background-color: #FFCD11;
    color: #111827;
    font-weight: bold;
    border-radius: 6px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# 3. CONFIGURACION DE RUTAS
# ==========================================================

RAIZ = Path(__file__).resolve().parents[1]

DATA = RAIZ / "data"
REPORTES = RAIZ / "reports"
GRAFICOS = REPORTES / "graficos"
MODELOS = RAIZ / "models"

VARIABLES = [
    "presion_hidraulica_bar",
    "temperatura_hidraulica_c",
    "vibracion_rms_mm_s"
]

NOMBRES = {
    "presion_hidraulica_bar": "Presion hidraulica (bar)",
    "temperatura_hidraulica_c": "Temperatura hidraulica (°C)",
    "vibracion_rms_mm_s": "Vibracion RMS (mm/s)"
}

# ==========================================================
# 4. CARGAR DATOS Y MODELO
# ==========================================================

@st.cache_data
def cargar_datos():

    datos = pd.read_csv(
        DATA / "datos_operacionales.csv"
    )

    datos["fecha_hora"] = pd.to_datetime(
        datos["fecha_hora"]
    )

    datos = datos.sort_values(
        "fecha_hora"
    ).reset_index(drop=True)

    return datos


@st.cache_data
def cargar_resultados():

    resultados = pd.read_csv(
        REPORTES / "anomalias_detectadas.csv"
    )

    resultados["fecha_hora"] = pd.to_datetime(
        resultados["fecha_hora"]
    )

    return resultados


@st.cache_data
def cargar_metricas():

    return pd.read_csv(
        REPORTES / "metricas_modelo.csv"
    )


@st.cache_resource
def cargar_modelo():

    return joblib.load(
        MODELOS / "isolation_forest.joblib"
    )


try:

    df = cargar_datos()
    resultados = cargar_resultados()
    metricas = cargar_metricas()
    modelo = cargar_modelo()

except Exception as error:

    st.error(f"Error al cargar el proyecto: {error}")
    st.stop()


m = dict(
    zip(
        metricas["Indicador"],
        metricas["Valor"]
    )
)

# ==========================================================
# 5. MENU LATERAL
# ==========================================================

st.sidebar.title("CAT 798 AC")

st.sidebar.caption(
    "Mantenimiento Predictivo y Confiabilidad"
)

menu = st.sidebar.radio(
    "Seleccione un modulo",
    [
        "01. Resumen ejecutivo",
        "02. Monitoreo de condicion",
        "03. Analisis de tendencias",
        "04. Analisis estadistico",
        "05. Machine Learning",
        "06. Evaluacion del modelo",
        "07. Simulador operacional",
        "08. Alertas de mantenimiento",
        "09. Informacion del proyecto"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Proyecto educativo basado en datos simulados."
)

st.sidebar.write("Autor: Boris Ramos")

# ==========================================================
# 6. ENCABEZADO PRINCIPAL
# ==========================================================

st.title("CAT 798 AC")

st.subheader(
    "Sistema de Monitoreo de Condicion "
    "y Mantenimiento Predictivo"
)

st.caption(
    "Ingenieria de mantenimiento | "
    "Confiabilidad operacional | Machine Learning"
)

st.warning(
    "Prototipo educativo. Los datos, parametros y alertas "
    "son simulados y no representan especificaciones "
    "oficiales de Caterpillar."
)

st.divider()

# ==========================================================
# 7. MODULO 01 - RESUMEN EJECUTIVO
# ==========================================================

if menu == "01. Resumen ejecutivo":

    st.header("Resumen ejecutivo")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Registros simulados",
        f"{len(df):,}"
    )

    c2.metric(
        "Presion promedio",
        f"{df['presion_hidraulica_bar'].mean():.2f} bar"
    )

    c3.metric(
        "Temperatura promedio",
        f"{df['temperatura_hidraulica_c'].mean():.2f} °C"
    )

    c4.metric(
        "Vibracion promedio",
        f"{df['vibracion_rms_mm_s'].mean():.2f} mm/s"
    )

    st.divider()

    st.subheader("Desempeño de Machine Learning")

    a, b, c, d = st.columns(4)

    a.metric("Accuracy", f"{m['Accuracy']:.2%}")
    b.metric("Precision", f"{m['Precision']:.2%}")
    c.metric("Recall", f"{m['Recall']:.2%}")
    d.metric("F1-Score", f"{m['F1-Score']:.2%}")

    st.caption(
        f"Metricas calculadas sobre "
        f"{len(resultados)} registros de evaluacion."
    )

    st.divider()

    st.subheader("Distribucion de las predicciones")

    conteo = (
        resultados["estado_modelo"]
        .value_counts()
        .rename_axis("Estado")
        .reset_index(name="Registros")
    )

    fig = px.pie(
        conteo,
        names="Estado",
        values="Registros",
        hole=0.55,
        color="Estado",
        color_discrete_map={
            "NORMAL": "#22C55E",
            "ANOMALIA": "#EF4444"
        },
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# 8. MODULO 02 - MONITOREO DE CONDICION
# ==========================================================

elif menu == "02. Monitoreo de condicion":

    st.header("Monitoreo de condicion")

    ultimo = df.iloc[-1]

    st.caption(
        f"Ultima medicion simulada: "
        f"{ultimo['fecha_hora']}"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Presion hidraulica",
        f"{ultimo['presion_hidraulica_bar']:.2f} bar"
    )

    c2.metric(
        "Temperatura hidraulica",
        f"{ultimo['temperatura_hidraulica_c']:.2f} °C"
    )

    c3.metric(
        "Vibracion RMS",
        f"{ultimo['vibracion_rms_mm_s']:.2f} mm/s"
    )

    for variable in VARIABLES:

        fig = px.line(
            df,
            x="fecha_hora",
            y=variable,
            title=NOMBRES[variable],
            template="plotly_dark"
        )

        fig.update_traces(
            line_color="#FFCD11"
        )

        fig.update_yaxes(
            title=NOMBRES[variable]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ==========================================================
# 9. MODULO 03 - ANALISIS DE TENDENCIAS
# ==========================================================

elif menu == "03. Analisis de tendencias":

    st.header("Analisis de tendencias")

    variable = st.selectbox(
        "Variable operacional",
        VARIABLES,
        format_func=lambda x: NOMBRES[x]
    )

    ventana = st.slider(
        "Ventana de media movil (registros)",
        min_value=5,
        max_value=100,
        value=24
    )

    datos = df.copy()

    datos["media_movil"] = (
        datos[variable]
        .rolling(window=ventana)
        .mean()
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=datos["fecha_hora"],
            y=datos[variable],
            name="Medicion simulada",
            line=dict(color="#64748B")
        )
    )

    fig.add_trace(
        go.Scatter(
            x=datos["fecha_hora"],
            y=datos["media_movil"],
            name="Media movil",
            line=dict(
                color="#FFCD11",
                width=3
            )
        )
    )

    fig.update_layout(
        title=NOMBRES[variable],
        template="plotly_dark",
        xaxis_title="Fecha y hora",
        yaxis_title=NOMBRES[variable]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "La media movil suaviza las fluctuaciones "
        "y facilita la observacion de tendencias."
    )

# ==========================================================
# 10. MODULO 04 - ANALISIS ESTADISTICO
# ==========================================================

elif menu == "04. Analisis estadistico":

    st.header("Analisis estadistico")

    st.subheader("Estadistica descriptiva")

    st.dataframe(
        df[VARIABLES].describe().round(2),
        use_container_width=True
    )

    variable = st.selectbox(
        "Variable de estudio",
        VARIABLES,
        format_func=lambda x: NOMBRES[x]
    )

    c1, c2 = st.columns(2)

    with c1:

        fig = px.histogram(
            df,
            x=variable,
            nbins=40,
            title="Distribucion estadistica",
            template="plotly_dark",
            color_discrete_sequence=["#FFCD11"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with c2:

        fig = px.box(
            df,
            y=variable,
            title="Diagrama de caja",
            template="plotly_dark",
            color_discrete_sequence=["#FFCD11"]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Matriz de correlacion")

    correlacion = df[VARIABLES].corr()

    fig = px.imshow(
        correlacion,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "La correlacion estadistica no demuestra causalidad."
    )

# ==========================================================
# 11. MODULO 05 - MACHINE LEARNING
# ==========================================================

elif menu == "05. Machine Learning":

    st.header("Deteccion automatica de anomalias")

    st.subheader("Algoritmo Isolation Forest")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Arboles",
        len(modelo.estimators_)
    )

    c2.metric(
        "Variables",
        modelo.n_features_in_
    )

    c3.metric(
        "Contaminacion configurada",
        f"{modelo.contamination:.0%}"
    )

    c4.metric(
        "Alertas generadas",
        int(resultados["anomalia_detectada"].sum())
    )

    fig = px.scatter(
        resultados,
        x="temperatura_hidraulica_c",
        y="vibracion_rms_mm_s",
        color="estado_modelo",
        hover_data=[
            "fecha_hora",
            "presion_hidraulica_bar",
            "score_anomalia"
        ],
        title="Clasificacion automatica",
        template="plotly_dark",
        color_discrete_map={
            "NORMAL": "#38BDF8",
            "ANOMALIA": "#EF4444"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Puntuacion de anomalia")

    fig = px.line(
        resultados,
        x="fecha_hora",
        y="score_anomalia",
        template="plotly_dark"
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="#EF4444",
        annotation_text="Umbral del modelo"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# 12. MODULO 06 - EVALUACION DEL MODELO
# ==========================================================

elif menu == "06. Evaluacion del modelo":

    st.header("Evaluacion del modelo")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Accuracy", f"{m['Accuracy']:.2%}")
    c2.metric("Precision", f"{m['Precision']:.2%}")
    c3.metric("Recall", f"{m['Recall']:.2%}")
    c4.metric("F1-Score", f"{m['F1-Score']:.2%}")

    tn = int(m["Verdaderos negativos"])
    fp = int(m["Falsos positivos"])
    fn = int(m["Falsos negativos"])
    tp = int(m["Verdaderos positivos"])

    a, b, c, d = st.columns(4)

    a.metric("Verdaderos negativos", tn)
    b.metric("Falsos positivos", fp)
    c.metric("Falsos negativos", fn)
    d.metric("Verdaderos positivos", tp)

    st.subheader("Matriz de confusion")

    matriz = [
        [tn, fp],
        [fn, tp]
    ]

    fig = px.imshow(
        matriz,
        x=["Normal", "Anomalia"],
        y=["Normal", "Anomalia"],
        text_auto=True,
        color_continuous_scale="Blues",
        template="plotly_dark"
    )

    fig.update_layout(
        xaxis_title="Prediccion del modelo",
        yaxis_title="Etiqueta simulada"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.warning(
        f"El modelo omitio {fn} de "
        f"{fn + tp} anomalias simuladas. "
        "Los falsos negativos representan "
        "una oportunidad de mejora."
    )

    st.dataframe(
        metricas,
        use_container_width=True
    )

# ==========================================================
# 13. MODULO 07 - SIMULADOR OPERACIONAL
# ==========================================================

elif menu == "07. Simulador operacional":

    st.header("Simulador operacional")

    st.write(
        "Ingrese nuevas mediciones sinteticas "
        "para consultar el modelo entrenado."
    )

    with st.form("simulador"):

        presion = st.number_input(
            "Presion hidraulica (bar)",
            min_value=0.0,
            value=250.0
        )

        temperatura = st.number_input(
            "Temperatura hidraulica (°C)",
            value=65.0
        )

        vibracion = st.number_input(
            "Vibracion RMS (mm/s)",
            min_value=0.0,
            value=2.5
        )

        evaluar = st.form_submit_button(
            "Evaluar condicion"
        )

    if evaluar:

        entrada = pd.DataFrame(
            [[presion, temperatura, vibracion]],
            columns=VARIABLES
        )

        prediccion = modelo.predict(entrada)[0]

        score = -modelo.decision_function(
            entrada
        )[0]

        st.metric(
            "Puntuacion de anomalia",
            f"{score:.4f}"
        )

        if prediccion == -1:

            st.error(
                "ANOMALIA ESTADISTICA DETECTADA"
            )

            st.warning(
                "Condicion simulada que requiere "
                "revision de las variables."
            )

        else:

            st.success(
                "CLASIFICADO COMO NORMAL POR EL MODELO"
            )

        fuera_rango = [
            NOMBRES[v]
            for v in VARIABLES
            if not (
                df[v].min()
                <= entrada[v].iloc[0]
                <= df[v].max()
            )
        ]

        if fuera_rango:

            st.warning(
                "Valores fuera del rango observado "
                "en los datos simulados: "
                + ", ".join(fuera_rango)
            )

        st.caption(
            "La clasificacion no constituye un "
            "diagnostico mecanico ni una autorizacion "
            "de operacion del equipo."
        )

# ==========================================================
# 14. MODULO 08 - ALERTAS DE MANTENIMIENTO
# ==========================================================

elif menu == "08. Alertas de mantenimiento":

    st.header("Alertas de mantenimiento")

    alertas = resultados[
        resultados["anomalia_detectada"] == 1
    ].copy()

    alertas = alertas.sort_values(
        "score_anomalia",
        ascending=False
    )

    st.metric(
        "Registros para revision",
        len(alertas)
    )

    st.dataframe(
        alertas,
        use_container_width=True
    )

    st.download_button(
        label="Descargar alertas CSV",
        data=alertas.to_csv(index=False),
        file_name="alertas_mantenimiento.csv",
        mime="text/csv"
    )

    st.subheader("Anomalias simuladas no detectadas")

    omitidas = resultados[
        (resultados["anomalia_simulada"] == 1)
        &
        (resultados["anomalia_detectada"] == 0)
    ]

    st.metric(
        "Falsos negativos",
        len(omitidas)
    )

    st.dataframe(
        omitidas,
        use_container_width=True
    )

    st.info(
        "Las alertas son resultados estadisticos "
        "experimentales y no ordenes de mantenimiento."
    )

# ==========================================================
# 15. MODULO 09 - INFORMACION DEL PROYECTO
# ==========================================================

elif menu == "09. Informacion del proyecto":

    st.header("Informacion del proyecto")

    st.markdown("""
    ### Autor

    **Boris Ramos**

    Ingeniero Civil Industrial y Tecnico Predictivo
    Mecanico.

    ### Objetivo

    Desarrollar herramientas de analisis de datos,
    monitoreo de condicion y deteccion de anomalias
    aplicadas al mantenimiento de equipos mineros.

    ### Metodologia

    1. Generacion de datos simulados.
    2. Validacion de calidad.
    3. Estadistica descriptiva.
    4. Analisis exploratorio.
    5. Entrenamiento Isolation Forest.
    6. Evaluacion del modelo.
    7. Visualizacion interactiva.

    ### Tecnologias

    - Python
    - Pandas
    - Matplotlib
    - Seaborn
    - Scikit-learn
    - Joblib
    - Streamlit
    - Plotly
    - GitHub

    ### Limitaciones

    Proyecto educativo independiente.

    Los datos son sinteticos y no representan
    especificaciones oficiales de Caterpillar.

    La deteccion de anomalias no equivale a
    prediccion anticipada de fallas.

    Se requiere validacion independiente y
    operacional antes de cualquier uso real.

    ### Licencia

    MIT License.
    """)

# ==========================================================
# 16. PIE DE PAGINA
# ==========================================================

st.divider()

st.caption(
    "CAT 798 AC | Mantenimiento Predictivo y "
    "Confiabilidad Operacional | Boris Ramos"
)