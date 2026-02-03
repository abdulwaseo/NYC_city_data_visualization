import pandas as pd
import dash
from dash import html, dcc
import plotly.express as px
import os

# Load data
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data'))
bar_csv = os.path.join(BASE_DIR, 'bar_locations.csv')
party_csv = os.path.join(BASE_DIR, 'party_in_nyc.csv')

bars_df = pd.read_csv(bar_csv)
parties_df = pd.read_csv(party_csv, parse_dates=["Created Date"])
filtered_df = parties_df[parties_df["Location Type"].str.contains("Club/Bar/Restaurant", na=False)].copy()

# Prepare figures
bar_map = px.scatter_mapbox(
    bars_df,
    lat="Latitude",
    lon="Longitude",
    size="num_calls",
    color="num_calls",
    hover_data=["Borough", "Incident Zip"],
    mapbox_style="carto-positron",
    zoom=10,
    title="NYC Bar Noise Complaints",
    height=500
)

filtered_df["hour"] = filtered_df["Created Date"].dt.hour
hourly_trend = filtered_df.groupby("hour").size().reset_index(name="count")
time_chart = px.bar(hourly_trend, x="hour", y="count", title="Noise Complaints by Hour", height=400)

# Dash App
app = dash.Dash(__name__)
app.title = "City Data Visualization"

app.layout = html.Div(
    style={
        'fontFamily': 'Arial, sans-serif',
        'backgroundColor': '#f7f7f7',
        'padding': '30px'
    },
    children=[
        html.H1("📊 NYC Noise Complaint Dashboard", style={
            "textAlign": "center",
            "color": "#222",
            "marginBottom": "40px"
        }),

        html.Div([
            html.H2("📍 Complaint Hotspots (Map)", style={"marginBottom": "10px"}),
            dcc.Graph(figure=bar_map)
        ], style={
            'backgroundColor': '#ffffff',
            'padding': '20px',
            'borderRadius': '10px',
            'boxShadow': '0 4px 8px rgba(0,0,0,0.05)',
            'marginBottom': '30px'
        }),

        html.Div([
            html.H2("🕒 Complaint Trends by Hour", style={"marginBottom": "10px"}),
            dcc.Graph(figure=time_chart)
        ], style={
            'backgroundColor': '#ffffff',
            'padding': '20px',
            'borderRadius': '10px',
            'boxShadow': '0 4px 8px rgba(0,0,0,0.05)'
        })
    ]
)

if __name__ == "__main__":
    app.run(debug=True)
