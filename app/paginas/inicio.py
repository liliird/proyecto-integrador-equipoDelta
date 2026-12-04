import streamlit as st

from datos import cargar_bajas, cargar_cuentas

st.title("LeadSales puede anticipar el churn, no solo reaccionar a él")
st.write("Este tablero junta en un solo lugar lo que ya pasó con las bajas, qué cuentas tienen más riesgo de irse "
         "en los próximos 30 días y a cuáles conviene atender primero con la capacidad que tiene el equipo.")

cuentas = cargar_cuentas()
bajas = cargar_bajas()
umbral = st.session_state["umbral"]

# 1. Lo que ya pasó
st.subheader("Lo que ya pasó")
st.badge("Dato observado", color="green")
c1, c2, c3 = st.columns(3)
c1.metric("Cuentas que cancelaron (mar a oct)", f"{len(bajas):,}", border=True)
c2.metric("MRR mensual que se fue con ellas", f"${bajas['mrr_baja'].sum():,.0f}", border=True)
c3.metric("Cuentas activas hoy", f"{len(cuentas):,}", border=True)

# 2. Lo que esperamos en los próximos 30 días
st.subheader("Lo que esperamos en los próximos 30 días")
st.badge("Estimación del modelo", color="blue")
riesgo_alto = cuentas[cuentas["p30"] >= umbral]
c1, c2, c3 = st.columns(3)
c1.metric("Cuentas con riesgo alto", f"{len(riesgo_alto):,}",
          help="Cuentas con " + str(round(umbral * 100)) + "% o más de probabilidad de cancelar en 30 días", border=True)
c2.metric("Cancelaciones esperadas", f"{cuentas['p30'].sum():,.0f}",
          help="Suma de la probabilidad de cancelar de todas las cuentas activas", border=True)
c3.metric("MRR mensual en riesgo", f"${cuentas['exposicion'].sum():,.0f}",
          help="Para cada cuenta: probabilidad de cancelar x su MRR. Sirve para ordenar, no es una pérdida segura.", border=True)

# 3. Qué ya funciona y qué falta
st.subheader("Qué ya funciona y qué falta comprobar")
c1, c2, c3, c4, c5 = st.columns(5)
c1.success("**Detectar**\n\nListo: sabemos qué cuentas se están deteriorando")
c2.warning("**Explicar**\n\nParcial: tenemos señales, no causas comprobadas")
c3.success("**Priorizar**\n\nListo: ordenamos por riesgo y MRR")
c4.warning("**Actuar**\n\nParcial: hay acciones y responsables, los costos son supuestos")
c5.error("**Medir**\n\nPendiente: ninguna acción tiene efecto comprobado")
st.write("**Lo que proponemos:** un piloto de 90 días con 179 cuentas al mes, comparando cuentas atendidas contra "
         "cuentas no atendidas, para saber qué acciones sí evitan bajas antes de invertir más.")

with st.expander("¿Cómo leer este tablero?"):
    st.write("- **Dato observado:** pasó y está en los datos de LeadSales.\n"
             "- **Estimación del modelo:** lo calcula el modelo con los datos hasta el 31 de octubre; puede fallar.\n"
             "- **Supuesto:** un valor que todavía no conocemos (por ejemplo, costos o efectividad) y que hay que validar.")