import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Valor y piloto: ¿cuánto podría valer y cómo lo comprobamos?")
c1, c2, c3 = st.columns(3)
c1.metric("Churn mensual (mediana mar-sep)", "7.13%", border=True)
c2.metric("MRR que se conserva al mes", "91.3%", help="Retención bruta de ingreso (GRR) de referencia", border=True)
c3.metric("Efectividad de las acciones", "Sin medir", border=True)

# --- 1. Escenarios ---
st.subheader("Tres escenarios de valor mensual")
st.badge("Supuesto: ningún efecto está medido", color="orange")
escenarios = pd.DataFrame({
    "": ["Cuentas que el equipo atiende al mes", "Cuentas detectadas", "Porcentaje de esas cuentas que se atiende",
         "MRR en riesgo (USD)", "Porcentaje que se logra retener (supuesto)", "Costo de operación (USD)",
         "Valor neto (USD al mes)"],
    "Conservador": ["149", "291", "70%", "15,963", "5%", "6,200", "-4,182"],
    "Base": ["179", "353", "85%", "19,385", "10%", "4,977", "-86"],
    "Optimista": ["332", "394", "95%", "21,665", "20%", "5,125", "+7,055"],
})
st.dataframe(escenarios, width="stretch", hide_index=True)
st.caption("Valor neto = MRR que se conservaría menos el costo de operar. Son montos de MRR, sin margen real.")

# --- 2. Simulador ---
st.subheader("¿Desde qué efectividad deja de perder dinero?")
c1, c2, c3 = st.columns(3)
expuesto = c1.number_input("MRR en riesgo al mes (USD)", 1000, 60000, 19385, 500)
cobertura = c2.slider("Porcentaje de cuentas que se atiende", 30, 100, 85, 5) / 100
costo = c3.number_input("Costo de operación al mes (USD)", 500, 20000, 4977, 100)
meses = 3   # supuesto: una cuenta retenida se queda 3 meses más
efectividad = np.linspace(0, 0.30, 61)
valor = expuesto * cobertura * efectividad * meses - costo
equilibrio = costo / (expuesto * cobertura * meses)
st.metric("Efectividad mínima para no perder dinero", f"{equilibrio * 100:.1f}%", border=True)
fig = px.line(x=efectividad * 100, y=valor,
              labels={"x": "De cada 100 cuentas en riesgo atendidas, cuántas se retienen", "y": "Valor neto (USD al mes)"},
              title="Valor neto según la efectividad de las acciones")
fig.add_hline(y=0, line_dash="dash")
fig.add_vline(x=equilibrio * 100, line_dash="dot")
st.plotly_chart(fig, width="stretch")
st.caption("Supuesto: cada cuenta retenida se queda 3 meses más. Con los valores base, hay que retener alrededor de "
           "10 de cada 100 cuentas atendidas para no perder dinero. Por eso conviene medir antes de escalar.")

# --- 3. Piloto ---
st.subheader("Cómo comprobarlo: piloto de 90 días")
st.write("En cada tipo de cuenta comparamos las que reciben la acción contra un grupo parecido que no la recibe. "
         "Así sabremos cuántas bajas evita realmente cada acción.")
piloto = pd.DataFrame({
    "Tipo de cuenta": ["Pidió cancelar", "En mora", "Caída fuerte de uso", "Riesgo alto"],
    "Cómo se compara": ["Se activa por etapas", "10% no recibe la cobranza preventiva", "Mitad sí y mitad no",
                        "Mitad sí y mitad no"],
    "Qué se mide": ["Baja a 30 días", "Pago y baja a 30 días", "Baja y uso a 60 días", "Baja a 60 días"],
    "Hoy cancelan": ["79%", "24%", "21%", "23%"],
    "¿Se puede ver el efecto en 90 días?": ["Sí (si baja a 66% o menos)", "No, hace falta más tiempo",
                                            "Solo si el efecto es grande", "No, hace falta más tiempo"],
})
st.dataframe(piloto, width="stretch", hide_index=True)
c1, c2, c3 = st.columns(3)
c1.success("**Seguir**\n\nSi las cuentas atendidas cancelan claramente menos que las no atendidas y el costo real cuadra.")
c2.warning("**Ajustar**\n\nSi solo funciona en algunos segmentos o cuesta más de lo previsto.")
c3.error("**Detener**\n\nSi las no atendidas van igual o mejor, o si rescates a tiempo < 90% o quejas > 2%.")

# --- 4. Lo que pedimos ---
st.subheader("Lo que necesitamos de LeadSales")
st.write("1. Autorizar el piloto de 90 días con 179 cuentas al mes (130 apartadas para rescates urgentes).\n"
         "2. Definir responsables por tipo de acción (Customer Success, Cobranza, KAM y Finanzas).\n"
         "3. Compartir margen, costo de adquisición y tarifas reales para calcular el valor económico.")

