from pathlib import Path

import streamlit as st

st.set_page_config(page_title="sCRMCIF LeadSales", layout="wide")

# Valores que comparten todas las páginas (se conservan al cambiar de página)
if "umbral" not in st.session_state:
    st.session_state["umbral"] = 0.15
if "cupos" not in st.session_state:
    st.session_state["cupos"] = 179

# Menú: cada página es un archivo dentro de app/paginas/
# Se muestran las páginas que ya existen 
CARPETA = Path(__file__).parent
paginas = [
    ("paginas/inicio.py", "Resumen ejecutivo"),
    ("paginas/tablero.py", "Customer 360"),
    ("paginas/riesgo.py", "Churn Engine"),
    ("paginas/priorizacion.py", "Decision Engine"),
    ("paginas/valor.py", "Valor y medición"),
]
menu = []
for archivo, titulo in paginas:
    if (CARPETA / archivo).exists():
        menu.append(st.Page(archivo, title=titulo))

with st.sidebar:
    st.header("sCRMCIF · LeadSales")
    st.caption("Corte: 31 oct 2026 · Horizonte: 30 días · Unidad: cuenta")

st.navigation(menu).run()