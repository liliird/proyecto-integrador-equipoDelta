import streamlit as st

from datos import cargar_bajas, cargar_cuentas

st.title("LeadSales puede anticipar el churn, no solo reaccionar a él")
st.write("El sCRMCIF ya detecta y prioriza el riesgo en las cuentas activas. Lo que falta demostrar es qué "
         "acciones retienen: por eso proponemos un piloto controlado de 90 días con 179 cupos al mes.")
st.info("Riesgo de baja en los 30 días posteriores al corte del 31-oct-2026. Unidad: cuenta (workspace).")

cuentas = cargar_cuentas()
bajas = cargar_bajas()
umbral = st.session_state["umbral"]

# 1. Lo que ya pasó (hechos)
st.subheader("Lo que ya pasó (dato observado)")
c1, c2, c3 = st.columns(3)
c1.metric("Bajas de marzo a octubre", f"{len(bajas):,}")
c2.metric("MRR asociado a las bajas", f"${bajas['mrr_baja'].sum():,.0f}")
c3.metric("Cuentas activas al corte", f"{len(cuentas):,}")

# 2. Lo que proyecta el modelo (estimaciones)
st.subheader("Próximos 30 días (estimación del modelo)")
riesgo_alto = cuentas[cuentas["p30"] >= umbral]
c1, c2, c3 = st.columns(3)
c1.metric("Cuentas con riesgo alto", f"{len(riesgo_alto):,}", help="p30 mayor o igual al umbral (" + str(umbral) + ")")
c2.metric("Bajas esperadas", f"{cuentas['p30'].sum():,.0f}", help="Suma de las probabilidades")
c3.metric("Exposición p x MRR", f"${cuentas['exposicion'].sum():,.0f}", help="MRR mensual que esperamos perder")

# 3. Estado de la cadena
st.subheader("Estado de la cadena")
c1, c2, c3, c4, c5 = st.columns(5)
c1.success("**Detectar**\n\nCompleto")
c2.warning("**Explicar**\n\nProvisional")
c3.success("**Priorizar**\n\nCompleto")
c4.warning("**Intervenir**\n\nProvisional")
c5.error("**Medir**\n\nBrecha")
st.caption("Medir es la brecha: ninguna acción tiene efecto comprobado todavía. El piloto la cierra.")