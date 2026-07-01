import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from core.scanner.market_scanner import MarketScanner
from core.scanner.watchlists import NIFTY50
from core.scanner.report_generator import save_report
from core.execution.paper_journal import create_paper_trade

from app.dashboard.ui.theme import apply_theme
from app.dashboard.ui.cards import hero, metric_card
from app.dashboard.ui.charts import render_pro_chart
from app.dashboard.ui.journal import render_journal
from app.dashboard.ui.heatmap import render_heatmap
from app.dashboard.ui.portfolio import render_portfolio


st.set_page_config(page_title="AI Quant Terminal", page_icon="⚡", layout="wide")
apply_theme()

st.sidebar.markdown("## ⚡ AI QUANT")
st.sidebar.markdown("### TERMINAL V3")
st.sidebar.markdown("---")

capital = st.sidebar.number_input("Capital", value=100000)
top_n = st.sidebar.slider("Top Opportunities", 5, 20, 10)
auto_refresh = st.sidebar.toggle("Auto Refresh", value=False)
refresh_seconds = st.sidebar.slider("Refresh seconds", 30, 300, 60)

symbols_text = st.sidebar.text_area("Watchlist", "\n".join(NIFTY50), height=260)
symbols = [s.strip() for s in symbols_text.split("\n") if s.strip()]

run_scan = st.sidebar.button("🚀 Scan Market Now", use_container_width=True)

if auto_refresh:
    st_autorefresh(interval=refresh_seconds * 1000, key="market_refresh")
    run_scan = True

hero()

st.warning(
    "Data source: Yahoo Finance via yfinance. This can be delayed/stale. "
    "Do not use this for real-money live trading yet."
)
if "latest_results" not in st.session_state:
    st.session_state.latest_results = None

if run_scan:
    with st.spinner("Scanning market..."):
        scanner = MarketScanner(symbols)
        results = scanner.scan()
        save_report(results)
        st.session_state.latest_results = results

results = st.session_state.latest_results

if results:
    df = pd.DataFrame(results)

    if df.empty:
        st.error("No scan results found.")
        st.stop()

    top_stock = df.iloc[0]

    st.write("")

    c1, c2, c3, c4, c5 = st.columns(5)

    metric_card(c1, "Best Opportunity", top_stock["Symbol"], "Highest AI ranked")
    metric_card(c2, "AI Score", int(top_stock["AI Score"]), "Out of 100")
    metric_card(c3, "Confidence", f"{int(top_stock['Confidence'])}%", "Signal strength")
    metric_card(c4, "Risk", int(top_stock["Risk"]), "Lower is better")
    metric_card(c5, "Stocks Scanned", len(df), "Current watchlist")

    st.write("")

    left, right = st.columns([1.55, 1])

    with left:
        st.subheader("🔥 Top AI Opportunities")
        display_cols = [
            "Symbol", "Price", "AI Score", "Confidence",
            "Expected Return %", "Risk", "Trend", "Regime", "Reasons"
        ]
        st.dataframe(df.head(top_n)[display_cols], use_container_width=True, height=410)

    with right:
        st.subheader(f"🧠 {top_stock['Symbol']} Deep Signal")

        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=float(top_stock["AI Score"]),
            title={"text": "AI Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#22c55e"},
                "steps": [
                    {"range": [0, 40], "color": "#7f1d1d"},
                    {"range": [40, 70], "color": "#854d0e"},
                    {"range": [70, 100], "color": "#064e3b"},
                ],
            }
        ))

        gauge.update_layout(
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            margin=dict(l=10, r=10, t=40, b=10)
        )

        st.plotly_chart(gauge, use_container_width=True)

        st.markdown("#### Why this stock?")
        for reason in str(top_stock["Reasons"]).split(","):
            if reason.strip():
                st.markdown(f"✅ {reason.strip()}")

        if st.button("🟢 Create Paper Trade", use_container_width=True):
            trade = create_paper_trade(
                symbol=top_stock["Symbol"],
                price=float(top_stock["Price"]),
                ai_score=float(top_stock["AI Score"]),
                confidence=float(top_stock["Confidence"]),
                risk=float(top_stock["Risk"]),
                expected_return=float(top_stock["Expected Return %"]),
                reasons=str(top_stock["Reasons"]),
                capital=capital
            )
            st.success(f"Paper trade created: {trade['Symbol']} @ ₹{trade['Entry Price']}")

    selected_symbol = st.selectbox("Select stock for chart", df["Symbol"].tolist())
    render_pro_chart(selected_symbol)

    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("⚡ AI Score Ranking")
        fig = px.bar(
            df.head(top_n),
            x="Symbol",
            y="AI Score",
            color="AI Score",
            text="AI Score",
            color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"]
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.75)",
            font_color="white"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.subheader("🛡️ Risk Ranking")
        fig2 = px.bar(
            df.head(top_n),
            x="Symbol",
            y="Risk",
            color="Risk",
            text="Risk",
            color_continuous_scale=["#22c55e", "#f59e0b", "#ef4444"]
        )
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.75)",
            font_color="white"
        )
        st.plotly_chart(fig2, use_container_width=True)

    render_heatmap(df)

else:
    st.info("Click **Scan Market Now** to launch terminal.")
render_portfolio()

render_journal()