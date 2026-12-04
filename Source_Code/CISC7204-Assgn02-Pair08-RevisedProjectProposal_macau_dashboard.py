import pandas as pd
import dash

from dash import html
from dash import dcc

from dash.dependencies import Input, Output

import plotly.express as px

# ============================================
# Load data
# ============================================

# Load Macau tourism dataset
df = pd.read_excel(r"data.xlsx")

df.columns = [
    'Period', 'Hotel_Count', 'Occupancy_Rate', 'Accum_Occupancy',
    'Visitor_Arrivals', 'Mainland_Visitors', 'HongKong_Visitors',
    'Taiwan_Visitors', 'Overnight_Visitors', 'Stay_Mainland',
    'Stay_HK', 'Stay_Taiwan'
]

df['Date'] = pd.to_datetime(
    df['Period'].str.replace('年', '-').str.replace('月', ''),
    format='%Y-%m'
)
df['Year'] = df['Date'].dt.year

# ============================================
# Dash
# ============================================

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1(
        "Macau Tourism Recovery Dashboard",
        style={'textAlign': 'center', 'color': '#2c3e50'}
    ),

    html.H4(
        "Research Question: What is the relationship between visitor arrivals and hotel occupancy rates in Macau before, during and after COVID-19?",
        style={'textAlign': 'center', 'color': 'gray'}
    ),

    dcc.Dropdown(
        id='year-dropdown',
        options=[{'label': y, 'value': y} for y in sorted(df['Year'].unique())],
        value=max(df['Year']),
        clearable=False
    ),

    html.Br(),

    html.Div([
        html.Div(
            id='visitor-card',
            style={'width': '48%', 'display': 'inline-block',
                   'textAlign': 'center', 'border': '1px solid lightgray', 'padding': '10px'}
        ),
        html.Div(
            id='occupancy-card',
            style={'width': '48%', 'display': 'inline-block',
                   'textAlign': 'center', 'border': '1px solid lightgray', 'padding': '10px'}
        )
    ]),

    html.Br(),

    html.Div([
        html.Div([dcc.Graph(id='visitor-trend')],
                 style={'width': '49%', 'display': 'inline-block'}),
        html.Div([dcc.Graph(id='occupancy-trend')],
                 style={'width': '49%', 'display': 'inline-block'})
    ]),

    html.Div([
        html.Div([dcc.Graph(id='correlation')],
                 style={'width': '49%', 'display': 'inline-block'}),
        html.Div([dcc.Graph(id='source-pie')],
                 style={'width': '49%', 'display': 'inline-block'})
    ])
])

# ============================================
# Callback
# ============================================

@app.callback(
    [
        Output('visitor-card', 'children'),
        Output('occupancy-card', 'children'),
        Output('visitor-trend', 'figure'),
        Output('occupancy-trend', 'figure'),
        Output('correlation', 'figure'),
        Output('source-pie', 'figure')
    ],
    Input('year-dropdown', 'value')
)
def update_dashboard(selected_year):

    filtered = df[df['Year'] <= selected_year]
    current = df[df['Year'] == selected_year].iloc[-1]

    visitor_card = html.Div([
        html.H4("Visitor Arrivals"),
        html.H2(f"{int(current['Visitor_Arrivals']):,}")
    ])

    occupancy_card = html.Div([
        html.H4("Hotel Occupancy Rate"),
        html.H2(f"{current['Occupancy_Rate']:.1f}%")
    ])

    fig1 = px.line(
        filtered, x='Date', y='Visitor_Arrivals',
        title='Tourism Recovery Trend'
    )
    fig1.update_layout(height=400)

    fig2 = px.line(
        filtered, x='Date', y='Occupancy_Rate',
        title='Hotel Occupancy Trend'
    )
    fig2.update_layout(height=400)

    fig3 = px.scatter(
        filtered, x='Visitor_Arrivals', y='Occupancy_Rate',
        trendline='ols', color='Occupancy_Rate',
        color_continuous_scale='Viridis',
        title='Correlation Analysis'
    )
    fig3.update_layout(height=400)

    source_df = pd.DataFrame({
        'Source': ['Mainland China', 'Hong Kong', 'Taiwan'],
        'Visitors': [
            current['Mainland_Visitors'],
            current['HongKong_Visitors'],
            current['Taiwan_Visitors']
        ]
    })

    fig4 = px.pie(
        source_df, values='Visitors', names='Source',
        hole=0.4, title='Visitor Source Structure'
    )
    fig4.update_layout(
        height=400,
        legend=dict(orientation='h', y=-0.15)
    )

    return visitor_card, occupancy_card, fig1, fig2, fig3, fig4


if __name__ == '__main__':
    app.run()
