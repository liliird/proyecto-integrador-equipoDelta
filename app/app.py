from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Retención LeadSales", layout="wide")

# Valores que comparten todas las páginas (se conservan al cambiar de página)
if "umbral" not in st.session_state:
    st.session_state["umbral"] = 0.15
if "cupos" not in st.session_state:
    st.session_state["cupos"] = 179

# Menú: cada página es un archivo dentro de app/paginas/
# Se muestran las páginas que ya existen 
CARPETA = Path(__file__).parent
paginas = [
    ("paginas/inicio.py", "Resumen"),
    ("paginas/tablero.py", "Historial de bajas"),
    ("paginas/riesgo.py", "Riesgo por cuenta"),
    ("paginas/priorizacion.py", "A quién atender"),
    ("paginas/valor.py", "Valor y piloto"),
]

menu = []
for archivo, titulo in paginas:
    if (CARPETA / archivo).exists():
        menu.append(st.Page(archivo, title=titulo))

with st.sidebar:
    st.header("Retención de cuentas")
    st.caption("Datos al 31 de octubre de 2026. Las predicciones son para los 30 días siguientes, por cuenta (workspace).")
    
st.navigation(menu).run()