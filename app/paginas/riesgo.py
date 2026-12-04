import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.metrics import average_precision_score, roc_auc_score

from datos import cargar_cuentas, cargar_modelo, cargar_prueba

# Nombres claros para las variables del modelo
NOMBRES = {
    "F04_dias_activos": "Días activos en el mes",
    "F06_log2_uso_rel": "Uso comparado con su plan",
    "F09_caida": "Caída de chats de 50% o más",
    "F09_faltante": "Sin mes anterior para comparar",
    "F10_cv": "Variación de chats en 3 meses",
    "F10_faltante": "Menos de 2 meses de historia",
    "F12_meses_sin_act": "Meses seguidos sin actividad",
    "F25_mora": "En mora al cierre del mes",
    "F29_log_mrr_lista": "Precio típico de su plan",
    "C01_log_antig": "Antigüedad de la cuenta",
    "C06_meses_obs": "Meses con datos",
    "C02_Basic": "Plan Basic",
    "C02_Professional": "Plan Professional",
    "C02_Advanced": "Plan Advanced",
}

st.title("Riesgo por cuenta: ¿quién tiene más probabilidad de cancelar?")
st.badge("Estimación del modelo", color="blue")
st.caption("Probabilidad de que cada cuenta cancele en los 30 días después del 31 de octubre de 2026, "
           "calculada con su uso, pagos, antigüedad y plan.")

modelo = cargar_modelo()
cuentas = cargar_cuentas()
prueba = cargar_prueba()

# --- 1. ¿Qué tan confiable es? (probado en agosto y septiembre, meses que el modelo no vio) ---
st.subheader("¿Qué tan confiable es?")
prueba["grupo"] = pd.qcut(prueba["p30"].rank(method="first"), 10, labels=False) + 1
por_grupo = prueba.groupby("grupo", as_index=False)["y30"].mean()
por_grupo["tasa_pct"] = por_grupo["y30"] * 100
promedio = prueba["y30"].mean() * 100
top = por_grupo["tasa_pct"].iloc[-1]
marcadas = prueba[prueba["p30"] >= 0.15]

c1, c2, c3 = st.columns(3)
c1.metric("Cancelaron en el 10% con más riesgo", f"{top:.1f}%", help="Probado en agosto y septiembre", border=True)
c2.metric("Cancelaron en promedio", f"{promedio:.1f}%", border=True)
c3.metric("Veces más que el promedio", f"{top / promedio:.1f}x", border=True)

fig = px.bar(por_grupo, x="grupo", y="tasa_pct", text=por_grupo["tasa_pct"].round(1),
             title="Cuentas que cancelaron, por grupo de riesgo (1 = menos riesgo, 10 = más riesgo)",
             labels={"grupo": "Grupo de riesgo", "tasa_pct": "% que canceló en 30 días"})
fig.add_hline(y=promedio, line_dash="dash", annotation_text="Promedio")
st.plotly_chart(fig, width="stretch")
st.info("El modelo sirve para **ordenar** a quién revisar primero, no para asegurar quién se va: de las cuentas "
        "con 15% o más de probabilidad, cerca de " + str(round(marcadas["y30"].mean() * 100)) + " de cada 100 "
        "cancelaron. Por eso no recomendamos descuentos automáticos basados solo en el modelo.")

# --- 2. Qué señales mueven el riesgo ---
st.subheader("¿Qué señales suben o bajan el riesgo?")
coef = pd.DataFrame({"variable": modelo["columnas"], "peso": modelo["modelo"].coef_[0]})
coef["señal"] = coef["variable"].map(NOMBRES)
coef["efecto"] = coef["peso"].apply(lambda x: "Sube el riesgo" if x > 0 else "Baja el riesgo")
coef = coef.sort_values("peso")
fig = px.bar(coef, x="peso", y="señal", color="efecto", orientation="h",
             color_discrete_map={"Sube el riesgo": "#F2683A", "Baja el riesgo": "#4941DF"},
             labels={"peso": "Peso en el modelo", "señal": "", "efecto": ""})
st.plotly_chart(fig, width="stretch")
st.caption("Estar en mora, tener una caída fuerte de chats o estar en plan Basic van junto con más riesgo; más "
           "antigüedad, más uso y más días activos van junto con menos riesgo. Indican a quién revisar; no prueban "
           "que cambiar esa señal evite la baja.")

# --- 3. Las cuentas activas hoy ---
st.subheader("Las " + f"{len(cuentas):,}" + " cuentas activas hoy")
umbral_pct = st.slider("¿Desde qué probabilidad consideramos riesgo alto? (%)", 5, 40,
                       int(round(st.session_state["umbral"] * 100)), 1)
umbral = umbral_pct / 100
st.session_state["umbral"] = umbral
alto = cuentas[cuentas["p30"] >= umbral]
c1, c2 = st.columns(2)
c1.metric("Cuentas con riesgo alto", f"{len(alto):,}", border=True)
c2.metric("MRR mensual en riesgo de esas cuentas", f"${alto['exposicion'].sum():,.0f}",
          help="Probabilidad de cancelar x MRR, sumado", border=True)
cuentas["probabilidad_pct"] = cuentas["p30"] * 100
fig = px.histogram(cuentas, x="probabilidad_pct", nbins=50,
                   title="¿Cuántas cuentas hay en cada nivel de riesgo?",
                   labels={"probabilidad_pct": "Probabilidad de cancelar en 30 días (%)", "count": "Cuentas"})
fig.add_vline(x=umbral_pct, line_dash="dash", annotation_text="riesgo alto")
fig.update_yaxes(title="Cuentas")
st.plotly_chart(fig, width="stretch")

# --- 4. Detalle de una cuenta ---
st.subheader("Detalle de una cuenta")
ordenadas = cuentas.sort_values("exposicion", ascending=False)
cuenta = st.selectbox("Elige una cuenta (ordenadas de mayor a menor MRR en riesgo)", ordenadas["account_id"])
fila = cuentas[cuentas["account_id"] == cuenta].iloc[0]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Probabilidad de cancelar", f"{fila['p30'] * 100:.1f}%", border=True)
c2.metric("MRR", f"${fila['mrr_m0']:,.0f}", border=True)
c3.metric("MRR en riesgo", f"${fila['exposicion']:,.0f}", border=True)
c4.metric("Plan", fila["plan_m0"], border=True)
# Aporte de cada señal = peso x valor de la cuenta comparado con el promedio
z = modelo["escalador"].transform(cuentas.loc[[fila.name], modelo["columnas"]])[0]
aporte = pd.DataFrame({"variable": modelo["columnas"], "aporte": z * modelo["modelo"].coef_[0]})
aporte["señal"] = aporte["variable"].map(NOMBRES)
aporte["efecto"] = aporte["aporte"].apply(lambda x: "Le sube el riesgo" if x > 0 else "Le baja el riesgo")
# Solo las señales de comportamiento (sin el plan ni los indicadores de dato faltante)
aporte = aporte[~aporte["variable"].str.startswith("C02") & ~aporte["variable"].str.endswith("faltante")]
aporte = aporte[aporte["aporte"].abs() > 0.02].sort_values("aporte")
fig = px.bar(aporte, x="aporte", y="señal", color="efecto", orientation="h",
             color_discrete_map={"Le sube el riesgo": "#F2683A", "Le baja el riesgo": "#4941DF"},
             title="¿Por qué esta cuenta tiene este riesgo? (comparada con una cuenta promedio)",
             labels={"aporte": "Aporte al riesgo", "señal": "", "efecto": ""})
st.plotly_chart(fig, width="stretch")
datos_cuenta = pd.DataFrame({
    "Dato": ["Chats este mes", "Chats el mes anterior", "Chats hace 2 meses", "Días activos este mes",
             "En mora", "Antigüedad (días)", "Tickets de soporte en 90 días"],
    "Valor": [str(int(fila["n_chats_m0"])),
              "sin dato" if pd.isna(fila["n_chats_m1"]) else str(int(fila["n_chats_m1"])),
              "sin dato" if pd.isna(fila["n_chats_m2"]) else str(int(fila["n_chats_m2"])),
              str(int(fila["dias_activos_m0"])), "Sí" if fila["mora_m0"] else "No",
              str(int(fila["antiguedad_dias"])), str(int(fila["tickets_90d"]))],
})
st.dataframe(datos_cuenta, width="stretch", hide_index=True)

# --- 5. Detalle técnico (para el equipo de datos) ---
with st.expander("Detalle técnico del modelo (para el equipo de datos)"):
    st.write("- **Modelo:** regresión logística con regularización L2, probabilidades recalibradas (Platt).\n"
             "- **Entrenamiento:** cortes de marzo a junio de 2026; calibración con julio; prueba con agosto y septiembre.\n"
             "- **Unidad y horizonte:** cuenta (workspace), cancelación en los 30 días siguientes a cada fin de mes.\n"
             "- **No usa** el formulario de cancelación: esas cuentas ya avisaron y se atienden aparte (rescate).\n"
             "- **Resultados en prueba:** ROC-AUC " + str(round(roc_auc_score(prueba["y30"], prueba["p30"]), 3))
             + " · PR-AUC " + str(round(average_precision_score(prueba["y30"], prueba["p30"]), 3))
             + " (tasa base " + str(round(prueba["y30"].mean(), 3)) + ").\n"
             "- **Limitaciones:** solo 2 meses de prueba; el plan Advanced tiene pocas cuentas; la estabilidad del "
             "modelo debe revisarse cada mes antes de automatizar acciones.")
