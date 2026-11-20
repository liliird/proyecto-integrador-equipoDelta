import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

st.set_page_config(page_title="Mi trabajo y recuperacion", layout="wide")

# Datos inventados a mano.
minutos_semana = pd.DataFrame({
    "semana": ["Sem 1", "Sem 2", "Sem 3", "Sem 4", "Sem 5", "Sem 6", "Sem 7", "Sem 8"],
    "minutos": [36, 29, 31, 23, 19, 21, 15, 13],
})

logrado_herramienta = pd.DataFrame({
    "herramienta": ["Arco", "Bandera", "Ondular", "Torcer"],
    "porcentaje": [75, 62, 58, 70],
})

videos_herramienta = pd.DataFrame({
    "herramienta": ["Arco", "Bandera", "Ondular", "Torcer"],
    "videos": [12, 18, 25, 9],
})

sesiones = pd.DataFrame({
    "Archivo": ["logo_cafeteria.ai", "cartel_feria.ai", "invitacion_boda.ai",
                "etiqueta_mermelada.ai", "menu_restaurante.ai"],
    "Inicio": ["14/11 09:10", "13/11 16:40", "13/11 11:00", "12/11 18:15", "11/11 10:05"],
    "Fin": ["14/11 10:25", "13/11 17:05", "13/11 12:30", "12/11 18:40", "11/11 11:50"],
    "Tipo de cierre": ["Normal", "Inesperado", "Normal", "Inesperado", "Normal"],
    "Ultimo autoguardado": ["10:20", "16:52", "12:28", "18:22", "11:45"],
})

# --- Barra lateral: menu y filtros ---
with st.sidebar:
    st.header("Illustrator")
    pantalla = st.radio("Menu", ["Inicio", "Recuperacion", "Vista previa", "Ayuda"])
    st.divider()
    fechas = st.date_input(
        "Rango de fechas",
        (datetime.date(2026, 11, 1), datetime.date(2026, 11, 15)),
    )
    archivo = st.selectbox(
        "Proyecto / Archivo",
        ["Todos", "logo_cafeteria.ai", "cartel_feria.ai", "invitacion_boda.ai",
         "etiqueta_mermelada.ai", "menu_restaurante.ai"],
    )
    herramienta = st.selectbox(
        "Herramienta de deformacion",
        ["Todas", "Arco", "Bandera", "Ondular", "Torcer"],
    )

# --- Encabezado ---
col_titulo, col_fecha = st.columns([3, 1])
col_titulo.title("Mi trabajo y recuperacion")
col_fecha.caption("01 nov - 15 nov 2026")
st.divider()

# --- Fila de indicadores ---
c1, c2, c3 = st.columns(3)
c1.metric("Minutos perdidos por cierre inesperado (prom.)", "12 min",
          "-3 min vs. periodo anterior", delta_color="inverse")
c2.metric("% deformaciones logradas a la primera", "68%", "+5 pts vs. periodo anterior")
c3.metric("% dudas resueltas sin salir del programa", "74%", "+8 pts vs. periodo anterior")

# --- Aviso de cierre inesperado ---
with st.container(border=True):
    col_aviso, col_boton = st.columns([4, 1], vertical_alignment="center")
    col_aviso.write("Cierre inesperado el 13/11 a las 17:05. Hay una version de recuperacion.")
    col_boton.button("Recuperar", type="primary", width="stretch")

# --- Grafica de linea ---
figura_linea = px.line(minutos_semana, x="semana", y="minutos", markers=True,
                       title="Minutos perdidos por semana")
st.plotly_chart(figura_linea, width="stretch")

# --- Dos graficas de barras lado a lado ---
g1, g2 = st.columns(2)

figura_logrado = px.bar(logrado_herramienta, x="herramienta", y="porcentaje",
                        title="% logrado a la primera por herramienta")
g1.plotly_chart(figura_logrado, width="stretch")

figura_videos = px.bar(videos_herramienta, x="herramienta", y="videos",
                       title="Videos de ayuda vistos por herramienta")
g2.plotly_chart(figura_videos, width="stretch")

# --- Tabla de ultimas sesiones (agrupada en un expander) ---
with st.expander("Ultimas sesiones", expanded=True):
    st.dataframe(sesiones, width="stretch", hide_index=True)