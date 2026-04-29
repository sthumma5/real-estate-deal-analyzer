"""
Chart components — all Plotly figures used in the app.
Each function returns a Plotly figure; rendering is done in main.py.
"""

import plotly.express as px
import plotly.graph_objects as go

from app.config import config
from app.models import AnalysisResult, PropertyInput


def deal_score_gauge(score: int) -> go.Figure:
    color = (
        "#4CAF50" if score >= 7 else
        "#FF9800" if score >= 5 else
        "#f44336"
    )
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        gauge={
            "axis": {"range": [0, 10], "tickwidth": 1, "tickcolor": "white"},
            "bar": {"color": color},
            "steps": [
                {"range": [0, 4],  "color": "#2d1b1b"},
                {"range": [4, 7],  "color": "#2d2a1b"},
                {"range": [7, 10], "color": "#1b2d1b"},
            ],
            "threshold": {
                "line": {"color": "white", "width": 2},
                "thickness": 0.75,
                "value": 7,
            },
        },
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "white"},
        height=210,
        margin=dict(t=10, b=0, l=20, r=20),
    )
    return fig


def cashflow_projection_chart(result: AnalysisResult) -> go.Figure:
    years = [f"Yr {i}" for i in range(1, config.PROJECTION_YEARS + 1)]
    colors = ["#4CAF50" if v >= 0 else "#f44336" for v in result.projected_cash_flows]

    fig = go.Figure(go.Bar(
        x=years,
        y=result.projected_cash_flows,
        marker_color=colors,
        text=[f"${v:,.0f}" for v in result.projected_cash_flows],
        textposition="outside",
        textfont=dict(color="white", size=10),
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(28,31,46,0.6)",
        font={"color": "white"},
        yaxis={"gridcolor": "#333", "tickprefix": "$"},
        xaxis={"gridcolor": "#333"},
        height=290,
        margin=dict(t=10, b=20, l=10, r=10),
    )
    return fig


def expense_breakdown_chart(result: AnalysisResult, prop: PropertyInput) -> go.Figure:
    labels = ["Taxes", "Insurance", "Maintenance", "Management", "Other", "Debt Service"]
    values = [
        prop.property_taxes,
        prop.insurance,
        prop.maintenance,
        result.effective_gross_income * prop.property_mgmt_pct,
        prop.other_expenses,
        result.monthly_payment * 12,
    ]
    fig = px.pie(
        values=values,
        names=labels,
        color_discrete_sequence=px.colors.sequential.Plasma_r,
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "white"},
        height=290,
        margin=dict(t=10, b=10, l=10, r=10),
        legend=dict(font=dict(size=11)),
    )
    return fig
