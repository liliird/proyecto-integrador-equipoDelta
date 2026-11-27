from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Churn Leadsales", layout="wide")

RUTA = Path(__file__).parent.parent / "datos" / "panel_mensual.csv"


@st.cache_data
def cargar(ruta):
    datos = pd.read_csv(ruta, parse_dates=["mes"])
    # Solo meses en los que la cuenta era cliente 
    datos = datos[datos["estado_en_mes"].isin(["activa", "baja_este_mes"])]
    # Columna de apoyo: True si la cuenta se dio de baja ese mes
    datos["es_baja"] = datos["estado_en_mes"] == "baja_este_mes"
    return datos


datos = cargar(RUTA)

# --- Barra lateral: menu y filtros ---
with st.sidebar:
    st.header("Leadsales")
    pantalla = st.radio("Menu", ["Tablero", "Cuentas en riesgo", "Ayuda"])
    st.divider()
    inicio, fin = st.date_input(
        "Periodo",
        value=(datos["mes"].min(), datos["mes"].max()),
        min_value=datos["mes"].min(),
        max_value=datos["mes"].max(),
    )
    planes = st.multiselect(
        "Plan",
        options=sorted(datos["plan"].unique()),
        default=sorted(datos["plan"].unique()),
    )
    segmentos = st.multiselect(
        "Segmento",
        options=sorted(datos["segmento"].unique()),
        default=sorted(datos["segmento"].unique()),
    )

# --- Un solo filtrado ---
filtrados = datos[
    datos["plan"].isin(planes)
    & datos["segmento"].isin(segmentos)
    & datos["mes"].between(pd.to_datetime(inicio), pd.to_datetime(fin))
]

if filtrados.empty:
    st.warning("No hay datos con esos filtros. Amplia la selección.")
    st.stop()

# --- Encabezado ---
col_titulo, col_fecha = st.columns([3, 1])
col_titulo.title("Churn de clientes")
col_fecha.caption("Corte: 31 oct 2026")
st.divider()

# --- Fila de indicadores (calculados de filtrados) ---
cuentas = filtrados["account_id"].nunique()
bajas = int(filtrados["es_baja"].sum())
churn = filtrados["es_baja"].mean() * 100
mrr_perdido = filtrados[filtrados["es_baja"]]["mrr_usd"].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Cuentas", f"{cuentas:,}")
c2.metric("Bajas en el periodo", f"{bajas:,}")
c3.metric("Churn mensual promedio", f"{churn:.1f}%")
c4.metric("MRR perdido (USD)", f"${mrr_perdido:,.0f}")

# --- Aviso de cuentas en mora (último mes del filtro) ---
ultimo_mes = filtrados[filtrados["mes"] == filtrados["mes"].max()]
en_mora = ultimo_mes[(ultimo_mes["estado_en_mes"] == "activa") & (ultimo_mes["en_morosidad"])]

with st.container(border=True):
    col_aviso, col_boton = st.columns([4, 1], vertical_alignment="center")
    col_aviso.write(":warning: " + str(len(en_mora)) + " cuentas activas estan en mora en el último mes. Revísalas antes de que se den de baja.")
    col_boton.button("Ver cuentas", type="primary", width="stretch")

# --- Gráfica de linea (de filtrados) ---
por_mes = filtrados.groupby("mes", as_index=False)["es_baja"].mean()
por_mes["churn_pct"] = por_mes["es_baja"] * 100
figura_mes = px.line(por_mes, x="mes", y="churn_pct", markers=True,
                     title="Churn mensual (%)")
st.plotly_chart(figura_mes, width="stretch")

# --- Dos gráficas de barras lado a lado (de filtrados) ---
g1, g2 = st.columns(2)

por_plan = filtrados.groupby("plan", as_index=False)["es_baja"].mean()
por_plan["churn_pct"] = por_plan["es_baja"] * 100
figura_plan = px.bar(por_plan, x="plan", y="churn_pct", title="Churn por plan (%)")
g1.plotly_chart(figura_plan, width="stretch")

por_segmento = filtrados.groupby("segmento", as_index=False)["es_baja"].mean()
por_segmento["churn_pct"] = por_segmento["es_baja"] * 100
figura_segmento = px.bar(por_segmento, x="segmento", y="churn_pct",
                         title="Churn por segmento (%)")
g2.plotly_chart(figura_segmento, width="stretch")

# --- Tabla de ultimas bajas (de filtrados) ---
ultimas_bajas = filtrados[filtrados["es_baja"]].sort_values("mes", ascending=False)
ultimas_bajas = ultimas_bajas[["account_id", "mes", "plan", "segmento", "mrr_usd"]].head(10)

with st.expander("Ultimas bajas", expanded=True):
    st.dataframe(ultimas_bajas, width="stretch", hide_index=True)