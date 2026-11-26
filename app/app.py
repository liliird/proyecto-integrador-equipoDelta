import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

st.set_page_config(page_title="Churn Leadsales", layout="wide")

# Datos escritos a mano (sacados del paquete v3).
churn_mes = pd.DataFrame({
    "mes": ["Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct"],
    "churn_pct": [7.8, 6.7, 6.9, 7.5, 7.3, 7.0, 6.4, 6.5],
})

churn_plan = pd.DataFrame({
    "plan": ["Advanced", "Basic", "Legacy", "Professional"],
    "churn_pct": [6.9, 7.7, 5.6, 8.3],
})

churn_segmento = pd.DataFrame({
    "segmento": ["B&L", "WAPI"],
    "churn_pct": [6.7, 8.2],
})

ultimas_bajas = pd.DataFrame({
    "Cuenta": ["WS-01242", "WS-00744", "WS-01351"],
    "Fecha de baja": ["2026-10-30", "2026-10-29", "2026-10-27"],
    "Plan": ["Professional", "Professional", "Basic"],
    "MRR (USD)": ["$133", "$175", "$136"],
    "Motivo": ["El plan que contrate no se adapta a mis necesidades",
               "He tenido problemas tecnicos con la plataforma",
               "Otro motivo"],
})

# --- Barra lateral: menu y filtros ---
with st.sidebar:
    st.header("Leadsales")
    pantalla = st.radio("Menu", ["Tablero", "Cuentas en riesgo", "Ayuda"])
    st.divider()
    periodo = st.date_input(
        "Periodo",
        (datetime.date(2026, 3, 1), datetime.date(2026, 10, 31)),
    )
    plan = st.selectbox("Plan", ["Todos", "Advanced", "Basic", "Legacy", "Professional"])
    segmento = st.selectbox("Segmento", ["Todos", "B&L", "WAPI"])

# --- Encabezado ---
col_titulo, col_fecha = st.columns([3, 1])
col_titulo.title("Churn de clientes")
col_fecha.caption("Corte: 31 oct 2026")
st.divider()

# --- Fila de indicadores ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cuentas activas", "2,059", "-142 vs. sep")
c2.metric("Bajas del mes", "142", "-9 vs. sep", delta_color="inverse")
c3.metric("Churn mensual", "6.5%", "+0.1 pts vs. sep", delta_color="inverse")
c4.metric("MRR (USD)", "$338,845", "-5.5% vs. sep")

# --- Aviso de cuentas en mora ---
with st.container(border=True):
    col_aviso, col_boton = st.columns([4, 1], vertical_alignment="center")
    col_aviso.write(":warning: 88 cuentas activas estan en mora este mes. Revisalas antes de que se den de baja.")
    col_boton.button("Ver cuentas", type="primary", width="stretch")

# --- Grafica de linea ---
figura_mes = px.line(churn_mes, x="mes", y="churn_pct", markers=True,
                     title="Churn mensual (%)")
st.plotly_chart(figura_mes, width="stretch")

# --- Dos graficas de barras lado a lado ---
g1, g2 = st.columns(2)

figura_plan = px.bar(churn_plan, x="plan", y="churn_pct", title="Churn por plan (%)")
g1.plotly_chart(figura_plan, width="stretch")

figura_segmento = px.bar(churn_segmento, x="segmento", y="churn_pct",
                         title="Churn por segmento (%)")
g2.plotly_chart(figura_segmento, width="stretch")

# --- Tabla de ultimas bajas (agrupada en un expander) ---
with st.expander("Ultimas bajas", expanded=True):
    st.dataframe(ultimas_bajas, width="stretch", hide_index=True)