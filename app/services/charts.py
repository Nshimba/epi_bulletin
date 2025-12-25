import plotly.graph_objects as go

def chart_top_indicators(summary_rows: list[dict], title: str) -> str:
    labels = [r["indicator"] for r in summary_rows[:10]]
    vals   = [r["week_total"] for r in summary_rows[:10]]
    fig = go.Figure(data=[go.Bar(x=labels, y=vals)])
    fig.update_layout(title=title, yaxis_title="Week total", margin=dict(l=20,r=20,t=40,b=60), height=320)
    return fig.to_html(include_plotlyjs=False, full_html=False)

def chart_measles(measles_payload: dict) -> str:
    provinces = measles_payload.get("provinces", [])
    series = measles_payload.get("series", {})
    fig = go.Figure()
    for k, v in series.items():
        fig.add_trace(go.Bar(name=f"IgM {k}", x=provinces, y=v))
    fig.update_layout(barmode="stack", title="Measles Lab IgM Results by Province (coded)",
                      yaxis_title="Samples", margin=dict(l=20,r=20,t=40,b=60), height=320)
    return fig.to_html(include_plotlyjs=False, full_html=False)

def chart_maternal(maternal_payload: dict) -> str:
    provinces = maternal_payload.get("provinces", [])
    weekly = maternal_payload.get("weekly", [])
    fig = go.Figure(data=[go.Bar(x=provinces, y=weekly)])
    fig.update_layout(title="Weekly Maternal Deaths by Province",
                      yaxis_title="Deaths (weekly)", margin=dict(l=20,r=20,t=40,b=60), height=320)
    return fig.to_html(include_plotlyjs=False, full_html=False)
