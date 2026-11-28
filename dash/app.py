from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, dash_table, dcc, html

# --- Estilos reutilizables ---
FONDO = "#F4F6F9"
TINTA = "#14285C"
GRIS = "#5F6B7A"
AZUL = "#2563EB"

ESTILO_PAGINA = {
    "fontFamily": "Segoe UI, Helvetica, Arial, sans-serif",
    "backgroundColor": FONDO,
    "display": "flex",
    "minHeight": "100vh",
}

ESTILO_BARRA = {
    "width": "260px",
    "backgroundColor": "#E9ECF1",
    "padding": "24px 20px",
}

ESTILO_CONTENIDO = {"flex": "1", "padding": "24px"}

ESTILO_FILA = {"display": "flex", "gap": "16px", "marginBottom": "16px"}

ESTILO_TARJETA = {
    "flex": "1",
    "backgroundColor": "white",
    "borderRadius": "8px",
    "padding": "16px",
    "boxShadow": "0 1px 3px rgba(0,0,0,0.08)",
}

ESTILO_ETIQUETA = {"fontWeight": "600", "fontSize": "14px", "color": GRIS,
                   "display": "block", "marginBottom": "6px", "marginTop": "16px"}

ESTILO_MENU = {"padding": "8px 12px", "borderRadius": "8px", "marginBottom": "4px"}
ESTILO_MENU_ACTIVO = {**ESTILO_MENU, "backgroundColor": "#DCE6FB", "color": AZUL,
                      "fontWeight": "600"}

# --- Datos (se leen una sola vez, al arrancar) ---
RUTA = Path(__file__).parent.parent / "datos" / "panel_mensual.csv"
datos = pd.read_csv(RUTA, parse_dates=["mes"])

# Solo meses en los que la cuenta era cliente
datos = datos[datos["estado_en_mes"].isin(["activa", "baja_este_mes"])]
# Columna de apoyo: True si la cuenta se dio de baja ese mes
datos["es_baja"] = datos["estado_en_mes"] == "baja_este_mes"

# --- Indicadores ---
cuentas = datos["account_id"].nunique()
bajas = int(datos["es_baja"].sum())
churn = datos["es_baja"].mean() * 100
mrr_perdido = datos[datos["es_baja"]]["mrr_usd"].sum()

ultimo_mes = datos[datos["mes"] == datos["mes"].max()]
en_mora = ultimo_mes[(ultimo_mes["estado_en_mes"] == "activa") & (ultimo_mes["en_morosidad"])]

# --- Figuras ---
por_mes = datos.groupby("mes", as_index=False)["es_baja"].mean()
por_mes["churn_pct"] = por_mes["es_baja"] * 100
fig_linea = px.line(por_mes, x="mes", y="churn_pct", markers=True,
                    title="Churn mensual (%)")

por_plan = datos.groupby("plan", as_index=False)["es_baja"].mean()
por_plan["churn_pct"] = por_plan["es_baja"] * 100
fig_plan = px.bar(por_plan, x="plan", y="churn_pct", title="Churn por plan (%)")

por_segmento = datos.groupby("segmento", as_index=False)["es_baja"].mean()
por_segmento["churn_pct"] = por_segmento["es_baja"] * 100
fig_segmento = px.bar(por_segmento, x="segmento", y="churn_pct",
                      title="Churn por segmento (%)")

for f in (fig_linea, fig_plan, fig_segmento):
    f.update_layout(margin=dict(l=10, r=10, t=50, b=10))

# --- Tabla de ultimas bajas ---
ultimas_bajas = datos[datos["es_baja"]].sort_values("mes", ascending=False)
ultimas_bajas = ultimas_bajas[["account_id", "mes", "plan", "segmento", "mrr_usd"]].head(10)
ultimas_bajas["mes"] = ultimas_bajas["mes"].dt.strftime("%Y-%m")


# --- Funcion que devuelve un pedazo de arbol ---
def tarjeta(titulo, valor):
    return html.Div([
        html.Div(titulo, style={"fontSize": "13px", "color": GRIS}),
        html.Div(valor, style={"fontSize": "26px", "fontWeight": "600",
                               "color": TINTA}),
    ], style=ESTILO_TARJETA)


app = Dash(__name__)

app.layout = html.Div([

    # --- Barra lateral: menu y filtros ---
    html.Div([
        html.Div("Leadsales", style={"backgroundColor": "#1F2328", "color": "white",
                                     "fontWeight": "600", "padding": "8px 16px",
                                     "borderRadius": "6px", "display": "inline-block",
                                     "marginBottom": "20px"}),
        html.Div("Tablero", style=ESTILO_MENU_ACTIVO),
        html.Div("Cuentas en riesgo", style=ESTILO_MENU),
        html.Div("Ayuda", style=ESTILO_MENU),
        html.Hr(),

        html.Label("Periodo", style=ESTILO_ETIQUETA),
        dcc.DatePickerRange(
            id="filtro-periodo",
            start_date=datos["mes"].min(),
            end_date=datos["mes"].max(),
            min_date_allowed=datos["mes"].min(),
            max_date_allowed=datos["mes"].max(),
            display_format="DD/MM/YYYY",
        ),

        html.Label("Plan", style=ESTILO_ETIQUETA),
        dcc.Dropdown(
            id="filtro-plan",
            options=sorted(datos["plan"].unique()),
            value=sorted(datos["plan"].unique()),
            multi=True,
        ),

        html.Label("Segmento", style=ESTILO_ETIQUETA),
        dcc.Dropdown(
            id="filtro-segmento",
            options=sorted(datos["segmento"].unique()),
            value=sorted(datos["segmento"].unique()),
            multi=True,
        ),
    ], style=ESTILO_BARRA),

    # --- Contenido principal ---
    html.Div([

        # --- Encabezado ---
        html.Div([
            html.H2("Churn de clientes", style={"color": TINTA, "margin": "0"}),
            html.Div("Corte: 31 oct 2026", style={"color": GRIS, "fontSize": "14px"}),
        ], style={"display": "flex", "justifyContent": "space-between",
                  "alignItems": "center", "borderBottom": "2px solid " + TINTA,
                  "paddingBottom": "12px", "marginBottom": "16px"}),

        # --- Indicadores ---
        html.Div([
            tarjeta("Cuentas", f"{cuentas:,}"),
            tarjeta("Bajas en el periodo", f"{bajas:,}"),
            tarjeta("Churn mensual promedio", f"{churn:.1f}%"),
            tarjeta("MRR perdido (USD)", f"${mrr_perdido:,.0f}"),
        ], style=ESTILO_FILA),

        # --- Aviso de cuentas en mora ---
        html.Div([
            html.Div(str(len(en_mora)) + " cuentas activas estan en mora en el ultimo mes. "
                     "Revisalas antes de que se den de baja.",
                     style={"flex": "1", "color": "#92400E"}),
            html.Button("Ver cuentas", id="boton-ver-cuentas",
                        style={"backgroundColor": AZUL, "color": "white", "border": "none",
                               "borderRadius": "8px", "padding": "10px 24px",
                               "fontWeight": "600", "cursor": "pointer"}),
        ], style={**ESTILO_TARJETA, "display": "flex", "alignItems": "center",
                  "backgroundColor": "#FEF3C7", "border": "1px solid #F5D27A",
                  "marginBottom": "16px"}),

        # --- Grafica ancha ---
        html.Div(dcc.Graph(figure=fig_linea),
                 style={**ESTILO_TARJETA, "marginBottom": "16px"}),

        # --- Dos graficas lado a lado ---
        html.Div([
            html.Div(dcc.Graph(figure=fig_plan), style=ESTILO_TARJETA),
            html.Div(dcc.Graph(figure=fig_segmento), style=ESTILO_TARJETA),
        ], style=ESTILO_FILA),

        # --- Tabla de ultimas bajas ---
        html.Div([
            html.H4("Ultimas bajas", style={"color": TINTA, "marginTop": "0"}),
            dash_table.DataTable(
                data=ultimas_bajas.to_dict("records"),
                columns=[{"name": c, "id": c} for c in ultimas_bajas.columns],
                style_header={"backgroundColor": "#EEF0F3", "fontWeight": "600"},
                style_cell={"textAlign": "left", "padding": "8px",
                            "fontFamily": "Segoe UI, Helvetica, Arial, sans-serif"},
            ),
        ], style=ESTILO_TARJETA),

    ], style=ESTILO_CONTENIDO),

], style=ESTILO_PAGINA)

if __name__ == "__main__":
    app.run(debug=True, port=8050)