import numpy as np
import plotly.express as px
import streamlit as st

from datos import cargar_cuentas

st.title("A quién atender este mes y con qué acción")
st.write("Cada cuenta activa recibe **una sola** recomendación. Si una cuenta tiene varias señales, gana la más "
         "urgente: pidió cancelar → está en mora → señales que no cuadran → caída fuerte de uso → riesgo alto → sin señal.")

cuentas = cargar_cuentas().copy()

# --- Controles ---
with st.container(border=True):
    c1, c2, c3 = st.columns(3)
    cupos = c1.slider("Cuentas que el equipo puede atender al mes", 50, 400, st.session_state["cupos"], 1,
                      help="Capacidad mediana observada del equipo: 179 cuentas al mes")
    reserva = c2.slider("De esas, apartadas para rescates urgentes", 0, cupos, min(130, cupos), 5,
                        help="Las cuentas que piden cancelar llegan durante el mes y hay que atenderlas en 48 horas")
    umbral_pct = c3.slider("Riesgo alto desde (%)", 5, 40, int(round(st.session_state["umbral"] * 100)), 1)
st.session_state["cupos"] = cupos
st.session_state["umbral"] = umbral_pct / 100

# --- 1. Señales de cada cuenta ---
pidio_cancelar = cuentas["form_valido_30d"] == 1
mora = cuentas["mora_m0"] == True
caida = cuentas["caida_chats_50"] == 1
riesgo = cuentas["p30"] >= umbral_pct / 100
sin_mrr = cuentas["mrr_m0"] <= 0
# Tendencia de uso: chats del mes contra el promedio de los 2 meses anteriores
previo = (cuentas["n_chats_m1"] + cuentas["n_chats_m2"]) / 2
cambio = np.where((cuentas["n_meses_obs"] == 3) & (previo > 0), cuentas["n_chats_m0"] / previo - 1, np.nan)
inactiva = (cuentas["n_meses_obs"] == 3) & (cuentas["n_chats_m0"] == 0) & (cuentas["n_chats_m1"] == 0) & (cuentas["n_chats_m2"] == 0)
poca_historia = ~inactiva & ((cuentas["n_meses_obs"] < 3) | np.isnan(cambio))
mejorando = ~inactiva & ~poca_historia & ~caida & (cambio >= 0.30)
dudosa = poca_historia | mejorando | (cuentas["plan_m0"] == "Advanced")

# --- 2. Una recomendación por cuenta (el orden de la lista es el orden de urgencia) ---
resto = ~pidio_cancelar & ~mora
no_cuadra = resto & (((caida | riesgo) & sin_mrr) | (riesgo & ~caida & dudosa))
condiciones = [pidio_cancelar, mora, no_cuadra, resto & caida, resto & riesgo]
motivos = ["Pidió cancelar", "En mora", "Señales que no cuadran", "Caída fuerte de uso", "Riesgo alto"]
cuentas["motivo"] = np.select(condiciones, motivos, default="Sin señal")

acciones = {
    "Pidió cancelar": ("Rescate en 48 horas", "Customer Success", 33),
    "En mora": ("Cobranza preventiva automática", "Cobranza", 1.15),
    "Señales que no cuadran": ("Revisar datos antes de actuar", "Responsable del área", 15),
    "Caída fuerte de uso": ("Acompañamiento de uso", "Customer Success", 18),
    "Riesgo alto": ("Conversación de retención", "KAM", 15),
    "Sin señal": ("Sin contacto, revisar el próximo mes", "Automático", 0),
}
cuentas["accion"] = cuentas["motivo"].map(lambda m: acciones[m][0])
cuentas["responsable"] = cuentas["motivo"].map(lambda m: acciones[m][1])
cuentas["costo"] = cuentas["motivo"].map(lambda m: acciones[m][2])
# Mora que ya venía del mes anterior: pasa a Finanzas
persistente = (cuentas["motivo"] == "En mora") & (cuentas["mora_m1"] == True)
cuentas.loc[persistente, "accion"] = "Escalar a Finanzas (mora de 2 meses)"
cuentas.loc[persistente, "responsable"] = "Finanzas"

# --- 3. Capacidad del equipo ---
cuentas["estado"] = np.where(cuentas["motivo"] == "Sin señal", "Sin acción", "Automática")
cuentas.loc[cuentas["motivo"] == "Pidió cancelar", "estado"] = "Atención del equipo"
en_curso = (cuentas["motivo"] == "Caída fuerte de uso") & (cuentas["toques_kam_30d"] > 0)
cuentas.loc[en_curso, "estado"] = "Ya la está atendiendo un KAM"
# Piloto: la mitad de "caída de uso" y "riesgo alto" no se contacta, para comparar y medir si la acción funciona
piloto = cuentas[cuentas["motivo"].isin(["Caída fuerte de uso", "Riesgo alto"]) & ~en_curso]
piloto = piloto.sort_values("exposicion", ascending=False)
comparacion = piloto.groupby("motivo").nth(slice(1, None, 2)).index
cuentas.loc[comparacion, "estado"] = "Grupo de comparación"
# Cupos libres: primero caída de uso, luego riesgo alto, luego revisiones; dentro de cada una, más MRR en riesgo primero
cola = cuentas[(cuentas["motivo"].isin(["Caída fuerte de uso", "Riesgo alto"]) & (cuentas["estado"] == "Automática"))
               | (cuentas["motivo"] == "Señales que no cuadran")].copy()
cola["orden"] = cola["motivo"].map({"Caída fuerte de uso": 1, "Riesgo alto": 2, "Señales que no cuadran": 3})
cola = cola.sort_values(["orden", "exposicion"], ascending=[True, False])
libres = cupos - reserva
cuentas.loc[cola.index[:libres], "estado"] = "Atención del equipo"
cuentas.loc[cola.index[libres:], "estado"] = "Sin cupo: mensaje automático"
cuentas.loc[cuentas["estado"] == "Grupo de comparación", "costo"] = 0
cuentas.loc[cuentas["estado"] == "Ya la está atendiendo un KAM", "costo"] = 0

# --- 4. Indicadores ---
st.subheader("Este mes")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cuentas con alguna acción", f"{(cuentas['motivo'] != 'Sin señal').sum():,}", border=True)
c2.metric("Las atiende el equipo", f"{(cuentas['estado'] == 'Atención del equipo').sum():,}", border=True)
c3.metric("Sin cupo (mensaje automático)", f"{(cuentas['estado'] == 'Sin cupo: mensaje automático').sum():,}", border=True)
c4.metric("Costo estimado del mes", f"${cuentas['costo'].sum():,.0f}", help="Costos por acción supuestos; falta validarlos", border=True)
st.badge("Los costos son un supuesto", color="orange")
st.caption("Cada acción tiene un costo estimado (horas x tarifa) que falta confirmar con Finanzas. Todavía no sabemos "
           "cuántas bajas evita cada acción: eso es lo que medirá el piloto.")

# --- 5. Cuentas por motivo ---
COLOR_ESTADO = {"Atención del equipo": "#4941DF", "Automática": "#C9C6FF", "Grupo de comparación": "#9AA3B5",
                "Ya la está atendiendo un KAM": "#287550", "Sin cupo: mensaje automático": "#F2683A", "Sin acción": "#E3E6EC"}
COLOR_MOTIVO = {"Pidió cancelar": "#B23F17", "En mora": "#F2683A", "Señales que no cuadran": "#9AA3B5",
                "Caída fuerte de uso": "#F5A524", "Riesgo alto": "#4941DF", "Sin señal": "#D5D9E0"}
resumen = cuentas.groupby(["motivo", "estado"], as_index=False).size()
fig = px.bar(resumen, x="size", y="motivo", color="estado", orientation="h", log_x=True,
             title="Cuentas por motivo y qué pasa con ellas",
             category_orders={"motivo": motivos + ["Sin señal"]}, color_discrete_map=COLOR_ESTADO,
             labels={"size": "Cuentas (escala logarítmica)", "motivo": "", "estado": ""})
fig.update_xaxes(dtick=1)
st.plotly_chart(fig, width="stretch")
st.caption("Los tickets de soporte, por sí solos, no generan contacto: más tickets no se asocian con más bajas.")

# --- 6. Riesgo contra MRR ---
con_mrr = cuentas[cuentas["mrr_m0"] > 0].copy()
con_mrr["probabilidad_pct"] = con_mrr["p30"] * 100
fig = px.scatter(con_mrr, x="probabilidad_pct", y="mrr_m0", color="motivo", log_y=True, hover_data=["account_id"],
                 title="Probabilidad de cancelar contra MRR: arriba a la derecha está lo más urgente",
                 color_discrete_map=COLOR_MOTIVO,
                 labels={"probabilidad_pct": "Probabilidad de cancelar en 30 días (%)", "mrr_m0": "MRR (USD)", "motivo": ""})
fig.update_yaxes(dtick=1)
fig.add_vline(x=umbral_pct, line_dash="dash")
st.plotly_chart(fig, width="stretch")

# --- 7. Lista de trabajo ---
st.subheader("Lista de trabajo")
mostrar = cuentas[cuentas["estado"].isin(["Atención del equipo", "Sin cupo: mensaje automático"])]
mostrar = mostrar.sort_values("exposicion", ascending=False)
tabla = mostrar[["account_id", "motivo", "accion", "responsable", "estado", "p30", "mrr_m0", "exposicion", "plan_m0"]].copy()
tabla["p30"] = (tabla["p30"] * 100).round(1)
tabla["exposicion"] = tabla["exposicion"].round(0)
tabla.columns = ["Cuenta", "Motivo", "Acción", "Responsable", "Estado", "Probabilidad de cancelar (%)",
                 "MRR (USD)", "MRR en riesgo (USD)", "Plan"]
st.dataframe(tabla, width="stretch", hide_index=True)
st.download_button("Descargar lista (CSV)", tabla.to_csv(index=False), "lista_de_trabajo.csv")

