from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# Carpeta raíz del repo 
RAIZ = Path(__file__).parent.parent


@st.cache_resource(show_spinner="Cargando el modelo...")
def cargar_modelo():
    # cache_resource: el modelo se carga una sola vez y se comparte entre todas las sesiones
    return joblib.load(RAIZ / "models" / "modelo_churn_v02.joblib")


@st.cache_data(show_spinner="Calculando el riesgo de cada cuenta...")
def cargar_cuentas():
    # Las 2,059 cuentas activas al 31-oct con su probabilidad de baja a 30 días
    modelo = cargar_modelo()
    cuentas = pd.read_csv(RAIZ / "data" / "processed" / "cuentas_31oct.csv")
    X = cuentas[modelo["columnas"]]
    puntaje = modelo["modelo"].decision_function(modelo["escalador"].transform(X)).reshape(-1, 1)
    cuentas["p30"] = modelo["calibrador"].predict_proba(puntaje)[:, 1]
    cuentas["exposicion"] = cuentas["p30"] * cuentas["mrr_m0"]
    return cuentas


@st.cache_data(show_spinner="Cargando datos...")
def cargar_prueba():
    # Predicciones de agosto y septiembre (para las gráficas de desempeño del modelo)
    return pd.read_csv(RAIZ / "data" / "processed" / "predicciones_prueba.csv")


@st.cache_data(show_spinner="Cargando datos...")
def cargar_bajas():
    # Bajas de marzo a octubre con su MRR asociado
    return pd.read_csv(RAIZ / "data" / "processed" / "bajas.csv", parse_dates=["fecha_inicio", "fecha_baja"])