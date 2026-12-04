from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from datos import cargar_bajas

RUTA = Path(__file__).parent.parent.parent / "datos" / "panel_mensual.csv"


@st.cache_data(show_spinner="Cargando datos...")
def cargar(ruta):
    datos = pd.read_csv(ruta, parse_dates=["mes"])
    # Solo meses en los que la cuenta era cliente pagador
    datos = datos[datos["estado_en_mes"].isin(["activa", "baja_este_mes"]) & (datos["meses_desde_inicio"] >= 0)]
    # Quitamos 3 cuentas con fecha de baja anterior a su inicio (dato inconsistente)
    datos = datos[~datos["account_id"].isin(["WS-00112", "WS-03115", "WS-03234"])]
    # Columna de apoyo: True si la cuenta se dio de baja ese mes
    datos["es_baja"] = datos["estado_en_mes"] == "baja_este_mes"
    return datos


datos = cargar(RUTA)
bajas = cargar_bajas()

# --- Barra lateral: filtros ---
with st.sidebar:
    st.subheader("Filtros")
    inicio, fin = st.date_input(
        "Periodo",
        value=(datos["mes"].min(), datos["mes"].max()),
        min_value=datos["mes"].min(),
        max_value=datos["mes"].max(),
    )
    planes = st.multiselect("Plan", options=sorted(datos["plan"].unique()), default=sorted(datos["plan"].unique()))
    segmentos = st.multiselect("Segmento", options=sorted(datos["segmento"].unique()),
                               default=sorted(datos["segmento"].unique()))

# --- Un solo filtrado para el panel y para las bajas ---
filtrados = datos[
    datos["plan"].isin(planes)
    & datos["segmento"].isin(segmentos)
    & datos["mes"].between(pd.to_datetime(inicio), pd.to_datetime(fin))
]
bajas_f = bajas[
    bajas["plan"].isin(planes)
    & bajas["segmento"].isin(segmentos)
    & bajas["fecha_baja"].between(pd.to_datetime(inicio), pd.to_datetime(fin) + pd.offsets.MonthEnd(0))
]

if filtrados.empty:
    st.warning("No hay datos con esos filtros. Amplía la selección.")
    st.stop()

# --- Encabezado ---
st.title("Historial de bajas: ¿dónde y cuándo se pierden cuentas?")
st.badge("Dato observado", color="green")
st.caption("Marzo a octubre de 2026. Las comparaciones muestran qué va junto con las bajas, no prueban la causa.")

# --- Indicadores ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cuentas", f"{filtrados['account_id'].nunique():,}", border=True)
c2.metric("Cuentas que cancelaron", f"{len(bajas_f):,}", border=True)
c3.metric("Churn mensual promedio", f"{filtrados['es_baja'].mean() * 100:.1f}%", border=True)
c4.metric("MRR mensual que se fue", f"${bajas_f['mrr_baja'].sum():,.0f}",
          help="MRR del último mes activo de cada cuenta que canceló", border=True)

# --- Aviso de cuentas en mora (último mes del filtro) ---
ultimo_mes = filtrados[filtrados["mes"] == filtrados["mes"].max()]
en_mora = ultimo_mes[(ultimo_mes["estado_en_mes"] == "activa") & (ultimo_mes["en_morosidad"])]
with st.container(border=True):
    st.write(":warning: **" + str(len(en_mora)) + " cuentas activas están en mora** en el último mes. "
             "Las cuentas en mora cancelan más que el resto, por eso el tablero les asigna cobranza preventiva.")

# --- Bajas y MRR por mes ---
g1, g2 = st.columns(2)
por_mes = bajas_f.groupby("mes_baja", as_index=False).agg(bajas=("account_id", "size"), mrr=("mrr_baja", "sum"))
fig = px.bar(por_mes, x="mes_baja", y="bajas", text="bajas", title="Cuentas que cancelaron por mes",
             labels={"mes_baja": "Mes", "bajas": "Cuentas"})
g1.plotly_chart(fig, width="stretch")
fig = px.bar(por_mes, x="mes_baja", y="mrr", title="MRR mensual que se fue, por mes (USD)",
             labels={"mes_baja": "Mes", "mrr": "USD"})
g2.plotly_chart(fig, width="stretch")
st.caption("Este MRR no es margen ni valor de vida del cliente: para calcularlos faltan el margen real y el costo de adquisición.")

# --- Churn mensual ---
por_mes_churn = filtrados.groupby("mes", as_index=False)["es_baja"].mean()
por_mes_churn["churn_pct"] = por_mes_churn["es_baja"] * 100
fig = px.line(por_mes_churn, x="mes", y="churn_pct", markers=True, title="Churn mensual (%)",
              labels={"mes": "Mes", "churn_pct": "% de cuentas que cancelaron"})
st.plotly_chart(fig, width="stretch")

# --- Churn por plan y por segmento ---
g1, g2 = st.columns(2)
por_plan = filtrados.groupby("plan", as_index=False)["es_baja"].mean()
por_plan["churn_pct"] = por_plan["es_baja"] * 100
g1.plotly_chart(px.bar(por_plan, x="plan", y="churn_pct", title="Churn por plan (%)",
                       labels={"plan": "Plan", "churn_pct": "% mensual"}), width="stretch")
por_segmento = filtrados.groupby("segmento", as_index=False)["es_baja"].mean()
por_segmento["churn_pct"] = por_segmento["es_baja"] * 100
g2.plotly_chart(px.bar(por_segmento, x="segmento", y="churn_pct", title="Churn por segmento (%)",
                       labels={"segmento": "Segmento", "churn_pct": "% mensual"}), width="stretch")

# --- Mora y tickets: ¿van junto con la baja? ---
g1, g2 = st.columns(2)
mora = filtrados.groupby("en_morosidad", as_index=False)["es_baja"].mean()
mora["churn_pct"] = mora["es_baja"] * 100
mora["grupo"] = mora["en_morosidad"].map({True: "En mora", False: "Sin mora"})
g1.plotly_chart(px.bar(mora, x="grupo", y="churn_pct", title="Churn con y sin mora (%)",
                       labels={"grupo": "", "churn_pct": "% mensual"}), width="stretch")
filtrados_t = filtrados.copy()
filtrados_t["tickets"] = pd.cut(filtrados_t["n_tickets_soporte"], [-1, 0, 2, 100], labels=["Ninguno", "1 o 2", "3 o más"])
tick = filtrados_t.groupby("tickets", as_index=False, observed=True)["es_baja"].mean()
tick["churn_pct"] = tick["es_baja"] * 100
g2.plotly_chart(px.bar(tick, x="tickets", y="churn_pct", title="Churn según tickets de soporte en el mes (%)",
                       labels={"tickets": "Tickets", "churn_pct": "% mensual"}), width="stretch")
st.caption("Más tickets no significa más bajas: una cuenta que escribe a soporte suele estar usando la plataforma. "
           "Por eso los tickets, por sí solos, no generan alertas en este tablero.")

# --- Tabla de últimas bajas ---
with st.expander("Últimas cuentas que cancelaron", expanded=False):
    ultimas = bajas_f.sort_values("fecha_baja", ascending=False).head(20)
    ultimas = ultimas[["account_id", "fecha_baja", "plan", "segmento", "mrr_baja"]]
    ultimas.columns = ["Cuenta", "Fecha de baja", "Plan", "Segmento", "MRR (USD)"]
    st.dataframe(ultimas, width="stretch", hide_index=True)