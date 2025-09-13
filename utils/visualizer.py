import plotly.express as px
import plotly.graph_objects as go

def plot_breakdown(breakdown):
    fig = px.bar(
        x=list(breakdown.keys()),
        y=list(breakdown.values()),
        labels={'x': 'Source', 'y': 'Emission (kg CO2)'},
        title="Carbon Footprint Breakdown"
    )
    return fig

def plot_pie_chart(breakdown):
    fig = px.pie(
        names=list(breakdown.keys()),
        values=list(breakdown.values()),
        title="Carbon Footprint Breakdown (Pie Chart)"
    )
    return fig

def plot_trend_chart(dates, values):
    fig = px.line(
        x=dates,
        y=values,
        labels={'x': 'Date', 'y': 'Emission (kg CO2)'},
        title="Carbon Footprint Trend Over Time"
    )
    return fig

def plot_comparison_chart(scenarios):
    # scenarios: dict of scenario_name -> emission_value
    fig = go.Figure(data=[
        go.Bar(name=name, x=[name], y=[value]) for name, value in scenarios.items()
    ])
    fig.update_layout(title="Emission Comparison Across Scenarios", yaxis_title="Emission (kg CO2)")
    return fig
