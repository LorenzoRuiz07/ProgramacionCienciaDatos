import dash
from dash import dcc, html
import plotly.express as px
import plotly.figure_factory as ff
import pandas as pd

# Inicializar la aplicación Dash
app = dash.Dash(__name__)

# ==============================================================================
# 1. PREPARACIÓN DE LOS DATOS (Resultados reales de Lorenzo y Millaray)
# ==============================================================================

# Gráfico 1: Importancia de Variables (Negocio)
df_importancia = pd.DataFrame({
    'Variable': ['Price', 'Installs', 'Size', 'Reviews'],
    'Peso Relativo': [0.03, 0.09, 0.38, 0.50]
})
fig_barras = px.bar(
    df_importancia, x='Peso Relativo', y='Variable', orientation='h',
    title='1. Factores Clave de Éxito',
    color='Peso Relativo', color_continuous_scale='Blues'
)
fig_barras.update_layout(yaxis={'categoryorder':'total ascending'}, margin=dict(l=20, r=20, t=40, b=20))

# Gráfico 2: Matriz de Confusión (Técnico)
matriz_z = [[647, 298], [361, 459]]
valores_x = ['Predicho: No Exitosa', 'Predicho: Exitosa']
valores_y = ['Real: No Exitosa', 'Real: Exitosa']
fig_matriz = ff.create_annotated_heatmap(
    matriz_z, x=valores_x, y=valores_y, colorscale='Viridis', showscale=True
)
fig_matriz.update_layout(title_text='2. Matriz de Confusión (Random Forest)', margin=dict(l=20, r=20, t=40, b=20))

# Gráfico 3: Distribución del Mercado (Contexto)
df_mercado = pd.DataFrame({
    'Estado': ['No Exitosa (< 4.3)', 'Exitosa (>= 4.3)'],
    'Cantidad': [945, 820]
})
fig_pastel = px.pie(
    df_mercado, values='Cantidad', names='Estado', hole=0.4,
    title='3. Distribución Real del Mercado',
    color_discrete_sequence=['#e53e3e', '#3182ce'] 
)
fig_pastel.update_layout(margin=dict(l=20, r=20, t=40, b=20))

# Gráfico 4 (NUEVO Y FÁCIL): Gráfico de Barras con Métricas del Modelo
df_metricas = pd.DataFrame({
    'Métrica': ['Sensibilidad (Recall)', 'F1-Score', 'Precisión (Precision)', 'Exactitud (Accuracy)'],
    'Puntaje': [0.56, 0.60, 0.61, 0.63]
})
fig_metricas = px.bar(
    df_metricas, x='Puntaje', y='Métrica', orientation='h',
    title='4. Rendimiento General del Modelo',
    text='Puntaje', # Muestra el número exacto al lado de la barra
    color='Métrica',
    color_discrete_sequence=['#9f7aea', '#805ad5', '#6b46c1', '#553c9a']
)
# Configuramos el gráfico para que se lea fácil, de 0 a 1 (100%)
fig_metricas.update_traces(texttemplate='%{text:.2f}', textposition='outside')
fig_metricas.update_layout(xaxis=dict(range=[0, 1]), showlegend=False, margin=dict(l=20, r=20, t=40, b=20))


# ==============================================================================
# 2. DISEÑO DEL DASHBOARD (Layout)
# ==============================================================================
app.layout = html.Div(style={'fontFamily': 'Arial, sans-serif', 'backgroundColor': '#f4f6f9', 'padding': '20px', 'minHeight': '100vh'}, children=[
    
    # Encabezado
    html.Div(style={'backgroundColor': '#ffffff', 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'marginBottom': '20px', 'textAlign': 'center'}, children=[
        html.H1("Dashboard Analítico: Ecosistema Google Play Store", style={'color': '#1a365d', 'margin': '0 0 10px 0'}),
        html.H4("Modelo Predictivo Random Forest | Autores: Lorenzo Ruiz & Millaray Peñaloza", style={'color': '#4a5568', 'margin': '0'})
    ]),
    
    # Fila de 4 KPIs (Tarjetas)
    html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'gap': '15px', 'marginBottom': '20px'}, children=[
        # KPI 1
        html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'borderTop': '5px solid #3182ce'}, children=[
            html.H5("Precisión Global", style={'color': '#718096', 'margin': '0 0 10px 0'}),
            html.H2("~63.0%", style={'color': '#2b6cb0', 'margin': '0'})
        ]),
        # KPI 2
        html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'borderTop': '5px solid #48bb78'}, children=[
            html.H5("Variable Dominante", style={'color': '#718096', 'margin': '0 0 10px 0'}),
            html.H2("Reviews", style={'color': '#2f855a', 'margin': '0'})
        ]),
        # KPI 3
        html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'borderTop': '5px solid #e53e3e'}, children=[
            html.H5("Riesgos Evitados", style={'color': '#718096', 'margin': '0 0 10px 0'}),
            html.H2("298 Apps", style={'color': '#c53030', 'margin': '0'})
        ]),
        # KPI 4
        html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'borderTop': '5px solid #805ad5'}, children=[
            html.H5("Segmentos de Mercado", style={'color': '#718096', 'margin': '0 0 10px 0'}),
            html.H2("3 Clústeres", style={'color': '#6b46c1', 'margin': '0'})
        ]),
    ]),
    
    # Cuadrícula de Gráficos (2 filas x 2 columnas)
    html.Div(style={'display': 'flex', 'flexDirection': 'column', 'gap': '20px'}, children=[
        
        # Fila 1 de gráficos
        html.Div(style={'display': 'flex', 'gap': '20px'}, children=[
            html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
                dcc.Graph(figure=fig_barras)
            ]),
            html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
                dcc.Graph(figure=fig_matriz)
            ])
        ]),
        
        # Fila 2 de gráficos
        html.Div(style={'display': 'flex', 'gap': '20px'}, children=[
            html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
                dcc.Graph(figure=fig_pastel)
            ]),
            html.Div(style={'flex': '1', 'backgroundColor': '#ffffff', 'padding': '15px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}, children=[
                dcc.Graph(figure=fig_metricas)
            ])
        ])
    ])
])

# Ejecutar servidor
if __name__ == '__main__':
    app.run(debug=True, port=8050)