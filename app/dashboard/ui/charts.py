import plotly.graph_objects as go
import streamlit as st

from core.data.historical_data import get_historical_data


def render_pro_chart(selected_symbol: str):
    st.subheader("📈 Pro Live Chart")

    chart_df = get_historical_data(selected_symbol, period="6mo", interval="1d")

    if chart_df.empty:
        st.warning(f"No chart data found for {selected_symbol}")
        return

    chart_df = chart_df.tail(90)

    chart_df["EMA9"] = chart_df["Close"].ewm(span=9, adjust=False).mean()
    chart_df["EMA21"] = chart_df["Close"].ewm(span=21, adjust=False).mean()
    chart_df["EMA50"] = chart_df["Close"].ewm(span=50, adjust=False).mean()

    chart = go.Figure()

    chart.add_trace(go.Candlestick(
        x=chart_df.index,
        open=chart_df["Open"],
        high=chart_df["High"],
        low=chart_df["Low"],
        close=chart_df["Close"],
        increasing_line_color="#00ff88",
        decreasing_line_color="#ff4d4d",
        increasing_fillcolor="#00ff88",
        decreasing_fillcolor="#ff4d4d",
        name="Price"
    ))

    for ema, width in [("EMA9", 3), ("EMA21", 3), ("EMA50", 3)]:
        chart.add_trace(go.Scatter(
            x=chart_df.index,
            y=chart_df[ema],
            name=ema,
            line=dict(width=width)
        ))

    chart.update_layout(
        height=800,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(3,7,18,0.95)",
        font_color="white",
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
        bargap=0.05,
        margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )

    chart.update_xaxes(showgrid=True, gridcolor="rgba(148,163,184,0.12)")
    chart.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.12)")

    st.plotly_chart(chart, use_container_width=True)