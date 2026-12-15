# CAT 798 AC | Mantenimiento Predictivo y Confiabilidad Operacional

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Isolation%20Forest-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Industry](https://img.shields.io/badge/Industry-Mining-yellow)
![Status](https://img.shields.io/badge/Status-Functional%20Prototype-brightgreen)
![License](https://img.shields.io/badge/License-MIT-blue)

## Accesos directos al proyecto

[![Streamlit](https://img.shields.io/badge/Streamlit-Abrir_Dashboard-red?style=for-the-badge)](https://cat-798ac-mantenimiento-predictivo.streamlit.app/)

[![GitDiagram](https://img.shields.io/badge/GitDiagram-Ver_Arquitectura-purple?style=for-the-badge)](https://gitdiagram.com/borisramosmays-bbrm/CAT-798AC-Mantenimiento-Predictivo)

[![Gitingest](https://img.shields.io/badge/Gitingest-Analizar_Codigo-orange?style=for-the-badge)](https://gitingest.com/borisramosmays-bbrm/CAT-798AC-Mantenimiento-Predictivo)


## 1. Descripción del proyecto

Proyecto de ingeniería aplicado al mantenimiento predictivo,
monitoreo de condición y confiabilidad operacional de equipos
mineros CAT 798 AC mediante análisis de datos, estadística
y Machine Learning.

El sistema permite analizar variables operacionales simuladas,
identificar comportamientos anómalos y visualizar información
orientada al apoyo de decisiones de mantenimiento.

El proyecto integra conocimientos de ingeniería mecánica,
ingeniería industrial, mantenimiento predictivo, ciencia de
datos y confiabilidad operacional.

## 2. Aplicación web

Dashboard interactivo desplegado en Streamlit Community Cloud.

### Acceso a la aplicación

[ABRIR DASHBOARD CAT 798 AC](https://cat-798ac-mantenimiento-predictivo.streamlit.app/)

La aplicación permite consultar indicadores, analizar tendencias,
evaluar condiciones simuladas y generar alertas estadísticas
mediante un modelo de aprendizaje automático.

## 3. Objetivo general

Desarrollar un prototipo de monitoreo de condición y detección
de anomalías mediante herramientas de análisis de datos y
aprendizaje automático aplicadas al mantenimiento de equipos
mineros de alto tonelaje.

## 4. Objetivos específicos

- Generar datos operacionales simulados.
- Validar la calidad de los datos.
- Aplicar estadística descriptiva.
- Desarrollar análisis exploratorio de datos (EDA).
- Analizar tendencias operacionales.
- Identificar relaciones entre variables.
- Entrenar un modelo Isolation Forest.
- Evaluar el desempeño del modelo.
- Desarrollar un Dashboard interactivo.
- Generar alertas estadísticas de mantenimiento.
- Implementar una aplicación web en la nube.
- Integrar conceptos de mantenimiento basado en condición.

## 5. Variables operacionales

| Variable | Unidad | Aplicación |
|---|---|---|
| Presión hidráulica | bar | Monitoreo hidráulico |
| Temperatura hidráulica | °C | Monitoreo térmico |
| Vibración RMS | mm/s | Monitoreo vibracional |
| Horas simuladas | h | Seguimiento operacional |
| Fecha y hora | Timestamp | Análisis temporal |
| Anomalía simulada | 0 / 1 | Evaluación del modelo |

El conjunto de datos contiene 1.000 registros sintéticos.

Las tres variables utilizadas como entradas del modelo son:

- Presión hidráulica.
- Temperatura hidráulica.
- Vibración RMS.

## 6. Arquitectura del sistema

```mermaid
flowchart TD
    A[Datos operacionales simulados] --> B[Validacion de calidad]
    B --> C[Estadistica descriptiva]
    C --> D[Analisis exploratorio EDA]
    D --> E[Isolation Forest]
    E --> F[Evaluacion del modelo]
    F --> G[Deteccion de anomalias]
    G --> H[Dashboard Streamlit]
    H --> I[Apoyo a decisiones de mantenimiento]
```

### Flujo de información

Datos operacionales → Validación → Análisis estadístico →
Machine Learning → Detección de anomalías → Visualización →
Apoyo a decisiones de mantenimiento.

## 7. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje de programación |
| Pandas | Procesamiento de datos |
| NumPy | Cálculos numéricos |
| Matplotlib | Visualización de datos |
| Seaborn | Visualización estadística |
| SciPy | Herramientas científicas |
| Scikit-learn | Machine Learning |
| Joblib | Persistencia del modelo |
| Plotly | Gráficos interactivos |
| Streamlit | Aplicación web |
| Git | Control de versiones |
| GitHub | Repositorio de código |
| GitHub Codespaces | Entorno de desarrollo |
| Streamlit Community Cloud | Despliegue en la nube |
| Mermaid | Diagramas de arquitectura |

## 8. Estadística descriptiva

| Variable | Promedio | Desviación estándar | Mínimo | Máximo |
|---|---:|---:|---:|---:|
| Presión hidráulica (bar) | 250.34 | 10.41 | 218.45 | 286.46 |
| Temperatura hidráulica (°C) | 65.74 | 5.41 | 49.25 | 90.67 |
| Vibración RMS (mm/s) | 2.64 | 0.76 | 1.24 | 6.76 |

Estos resultados representan exclusivamente el comportamiento
estadístico del conjunto de datos simulados.

No corresponden a parámetros operacionales oficiales
del fabricante Caterpillar.

## 9. Análisis exploratorio de datos (EDA)

El análisis exploratorio considera:

- Tendencias temporales.
- Medias móviles.
- Histogramas.
- Diagramas de caja.
- Matriz de correlación.
- Diagramas de dispersión.
- Identificación de valores atípicos.

### 9.1 Temperatura hidráulica y vibración RMS

![Temperatura y vibracion](reports/graficos/temperatura_vs_vibracion.png)

### 9.2 Matriz de correlación

![Matriz de correlacion](reports/graficos/matriz_correlacion.png)

### Resultados de correlación

| Variables | Correlación aproximada |
|---|---:|
| Presión y temperatura | 0.01 |
| Presión y vibración | -0.02 |
| Temperatura y vibración | 0.54 |

La temperatura hidráulica y la vibración RMS presentan
una asociación lineal positiva moderada en los datos simulados.

La correlación no demuestra causalidad ni confirma
la existencia de una falla mecánica.

### 9.3 Tendencia de presión hidráulica

![Tendencia de presion](reports/graficos/tendencia_presion_hidraulica_bar.png)

### 9.4 Tendencia de temperatura hidráulica

![Tendencia de temperatura](reports/graficos/tendencia_temperatura_hidraulica_c.png)

### 9.5 Tendencia de vibración RMS

![Tendencia de vibracion](reports/graficos/tendencia_vibracion_rms_mm_s.png)

### 9.6 Media móvil de vibración RMS

![Media movil de vibracion](reports/graficos/media_movil_vibracion_rms_mm_s.png)

## 10. Machine Learning — Isolation Forest

Isolation Forest es un algoritmo de aprendizaje automático
no supervisado utilizado para identificar observaciones
atípicas mediante árboles de aislamiento.

El algoritmo permite detectar combinaciones de variables
que presentan comportamientos diferentes respecto
al patrón estadístico aprendido durante el entrenamiento.

### Configuración del modelo

| Parámetro | Valor |
|---|---:|
| Algoritmo | Isolation Forest |
| Número de árboles | 200 |
| Variables de entrada | 3 |
| Contaminación configurada | 5% |
| Registros de entrenamiento | 800 |
| Registros de evaluación | 200 |
| Proporción de entrenamiento | 80% |
| Proporción de evaluación | 20% |

La contaminación configurada corresponde a un parámetro
estadístico del algoritmo.

No representa contaminación física del aceite hidráulico
ni garantiza que el 5% de las observaciones futuras
sea clasificado como anomalía.

### Modelo almacenado

```text
models/isolation_forest.joblib
```

El modelo entrenado se almacena mediante Joblib para
su posterior utilización en el Dashboard interactivo.

## 11. Evaluación del modelo

### Indicadores de desempeño

| Indicador | Resultado |
|---|---:|
| Accuracy | 98.50% |
| Precision | 80.00% |
| Recall | 66.67% |
| F1-Score | 72.73% |
| Verdaderos negativos | 193 |
| Falsos positivos | 1 |
| Falsos negativos | 2 |
| Verdaderos positivos | 4 |
| Registros evaluados | 200 |
| Anomalías simuladas en evaluación | 6 |
| Alertas generadas | 5 |

### 11.1 Matriz de confusión

![Matriz de confusion](reports/graficos/matriz_confusion.png)

### 11.2 Anomalías detectadas

![Anomalias detectadas](reports/graficos/anomalias_detectadas.png)

### 11.3 Interpretación de resultados

El modelo identificó correctamente cuatro de las seis
anomalías simuladas presentes en el conjunto de evaluación.

Se generaron cinco alertas estadísticas:

- Cuatro verdaderos positivos.
- Un falso positivo.

Adicionalmente, dos anomalías simuladas no fueron detectadas.

Aunque el Accuracy alcanzó un 98.50%, el Recall de
66.67% evidencia oportunidades de mejora en la detección
de condiciones anómalas.

Un clasificador que identificara todas las observaciones
como normales obtendría un Accuracy del 97%, pero no
detectaría ninguna anomalía simulada.

Debido al desequilibrio de clases, el Accuracy no debe
interpretarse como único indicador de desempeño.

En mantenimiento predictivo resulta especialmente importante
evaluar los falsos negativos, debido a las consecuencias
potenciales de no detectar una condición anómala.

Los resultados corresponden a una evaluación experimental
sobre datos sintéticos, con solo seis anomalías positivas.

## 12. Dashboard interactivo

La aplicación web cuenta con nueve módulos.

| Módulo | Funcionalidad |
|---|---|
| 01. Resumen ejecutivo | Indicadores generales del proyecto |
| 02. Monitoreo de condición | Visualización de variables operacionales |
| 03. Análisis de tendencias | Tendencias y medias móviles |
| 04. Análisis estadístico | Estadística, histogramas y diagramas de caja |
| 05. Machine Learning | Visualización del modelo y anomalías |
| 06. Evaluación del modelo | Métricas y matriz de confusión |
| 07. Simulador operacional | Evaluación de nuevas mediciones sintéticas |
| 08. Alertas de mantenimiento | Consulta y exportación de alertas |
| 09. Información del proyecto | Objetivo, autor y metodología |

### Acceso al Dashboard

[Acceder a la aplicación web](https://cat-798ac-mantenimiento-predictivo.streamlit.app/)

## 13. Validación del simulador operacional

Se realizaron pruebas funcionales utilizando diferentes
combinaciones de variables operacionales simuladas.

| Presión (bar) | Temperatura (°C) | Vibración (mm/s) | Score | Resultado |
|---:|---:|---:|---:|---|
| 250 | 65 | 2.50 | -0.2218 | Normal |
| 250 | 85 | 2.50 | -0.0149 | Normal |
| 250 | 85 | 6.00 | 0.0474 | Anomalía |

### Interpretación del Score

En la convención utilizada por este Dashboard:

| Score | Interpretación |
|---|---|
| Negativo | Clasificación estadística normal |
| Cercano a cero | Proximidad al límite de clasificación |
| Positivo | Clasificación estadística anómala |

La puntuación de anomalía no representa una probabilidad
de falla ni una medición directa de severidad mecánica.

Las pruebas funcionales permitieron comprobar la ejecución
del modelo entrenado en Streamlit Community Cloud.

## 14. Estructura del repositorio

```text
CAT-798AC-Mantenimiento-Predictivo/
|
|-- .streamlit/
|   |-- config.toml
|
|-- dashboards/
|   |-- app.py
|
|-- data/
|   |-- datos_operacionales.csv
|   |-- README.md
|
|-- models/
|   |-- isolation_forest.joblib
|
|-- reports/
|   |-- graficos/
|   |-- anomalias_detectadas.csv
|   |-- estadistica_descriptiva.csv
|   |-- matriz_correlacion.csv
|   |-- metricas_modelo.csv
|   |-- reporte_calidad.csv
|
|-- src/
|   |-- generar_datos.py
|   |-- validar_datos.py
|   |-- analisis_exploratorio.py
|   |-- detectar_anomalias.py
|
|-- .gitignore
|-- LICENSE
|-- README.md
|-- requirements.txt
```

## 15. Instalación y ejecución

### 15.1 Clonar el repositorio

```bash
git clone https://github.com/borisramosmays-bbrm/CAT-798AC-Mantenimiento-Predictivo.git
```

### 15.2 Ingresar al directorio

```bash
cd CAT-798AC-Mantenimiento-Predictivo
```

### 15.3 Instalar dependencias

Se recomienda utilizar Python 3.14, correspondiente
al entorno utilizado durante el desarrollo.

```bash
python -m pip install -r requirements.txt
```

### 15.4 Generar datos simulados

```bash
python src/generar_datos.py
```

### 15.5 Validar la calidad de los datos

```bash
python src/validar_datos.py
```

### 15.6 Ejecutar análisis exploratorio

```bash
python src/analisis_exploratorio.py
```

### 15.7 Entrenar y evaluar el modelo

```bash
python src/detectar_anomalias.py
```

### 15.8 Ejecutar Dashboard

```bash
python -m streamlit run dashboards/app.py
```

### 15.9 Acceder a la aplicación local

```text
http://localhost:8501
```

Utilizar únicamente archivos Joblib de origen confiable.
La carga de modelos serializados de fuentes desconocidas
puede representar un riesgo de seguridad.

## 16. Aplicación al mantenimiento y confiabilidad

El proyecto integra conceptos relacionados con:

- Condition-Based Maintenance (CBM).
- Predictive Maintenance (PdM).
- Monitoreo de condición.
- Análisis de tendencias.
- Detección de anomalías.
- Confiabilidad operacional.
- Ingeniería de mantenimiento.
- Análisis de datos industriales.
- Machine Learning aplicado a minería.
- Apoyo a decisiones de mantenimiento.
- Identificación de desviaciones operacionales.

### Aplicación conceptual en terreno

```mermaid
flowchart LR
    A[Medicion] --> B[Analisis de datos]
    B --> C[Desviacion estadistica]
    C --> D[Alerta]
    D --> E[Inspeccion tecnica]
    E --> F[Diagnostico]
    F --> G[Decision de mantenimiento]
```

Una alerta estadística constituye una señal para investigar
una posible desviación operacional.

La confirmación de una falla requiere antecedentes técnicos,
inspecciones, mediciones y procedimientos del fabricante.

## 17. Limitaciones

- Los datos utilizados son completamente simulados.
- Los parámetros no representan especificaciones oficiales
  de Caterpillar.
- Una anomalía estadística no confirma una falla mecánica.
- El modelo presenta falsos positivos y falsos negativos.
- No existe validación industrial con equipos reales.
- La evaluación contiene una cantidad reducida de anomalías.
- No se estima la vida útil remanente (RUL).
- No se pronostica el momento futuro de una falla.
- No existe integración directa con sensores reales.
- No existe conexión directa con VIMS ni Cat ET.
- El modelo no identifica automáticamente la causa raíz.
- El sistema no reemplaza procedimientos de diagnóstico,
  inspecciones técnicas ni documentación del fabricante.

## 18. Mejoras futuras

### Datos operacionales

- Integración autorizada de datos VIMS.
- Incorporación de información de Cat ET.
- Integración con análisis de aceite.
- Incorporación de análisis espectral de vibraciones.
- Incorporación de variables de carga y condiciones de operación.
- Integración de historiales de mantenimiento.

### Machine Learning

- Evaluación de algoritmos alternativos.
- Optimización del Recall.
- Reducción de falsos negativos.
- Calibración del umbral de detección.
- Validación temporal con datos históricos reales.
- Evaluación con conjuntos de datos independientes.
- Estimación de vida útil remanente (RUL), cuando existan
  datos de degradación adecuados.

### Confiabilidad operacional

- Monitoreo de múltiples equipos CAEX.
- Integración de indicadores de confiabilidad.
- Análisis de modos y efectos de falla (FMEA).
- Integración con metodologías de causa raíz (RCA).
- Desarrollo de indicadores de condición de componentes.

## 19. Autor

### Boris Ramos

**Ingeniero Civil Industrial y Técnico Predictivo Mecánico.**

Áreas de desarrollo profesional:

- Ingeniería de mantenimiento.
- Mantenimiento predictivo.
- Confiabilidad operacional.
- Diagnóstico de fallas.
- Equipos mineros CAEX.
- Sistemas hidráulicos.
- Monitoreo de condición.
- Análisis de datos.
- Estadística aplicada.
- Machine Learning aplicado a minería.

### Proyecto profesional

Integración de conocimientos de mantenimiento mecánico,
ingeniería industrial y análisis de datos para desarrollar
soluciones tecnológicas orientadas a la confiabilidad
de equipos mineros.

## 20. Licencia y alcance

Consultar el archivo [LICENSE](LICENSE) del repositorio.

Proyecto independiente de carácter educativo y demostrativo.

No constituye una herramienta oficial de Caterpillar
ni un sistema de diagnóstico industrial certificado.

El proyecto no posee afiliación oficial con Caterpillar.

Todos los datos, parámetros operacionales y condiciones
de anomalía utilizados son simulados.

---

**CAT 798 AC | Mantenimiento Predictivo y Confiabilidad Operacional**

**Desarrollado por Boris Ramos — 2026**

**Ingeniería de mantenimiento | Data Science | Machine Learning | Minería**
