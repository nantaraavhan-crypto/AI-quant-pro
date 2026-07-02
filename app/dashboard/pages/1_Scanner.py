import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import pandas as pd
import plotly.express as px

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from app.dashboard.ui.charts import render_pro_chart
from app.dashboard.ui.heatmap import render_heatmap
from app.dashboard.ui.trade_cards import render_trade_cards

from core.scanner.market_scanner import MarketScanner
from core.scanner.watchlists import ALL_WATCHLISTS
from core.scanner.report_generator import save_report

st.set_page_config(page_title="Scanner", page_icon="🔥", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("🔥 AI Market Scanner")

capital = st.sidebar.number_input("Capital", value=100000)
top_n = st.sidebar.slider("Top Opportunities", 5, 20, 10)
asset_group = st.sidebar.selectbox("Market Universe", list(ALL_WATCHLISTS.keys()))

symbols_text = st.sidebar.text_area(
    "Watchlist",
    "\n".join(ALL_WATCHLISTS[asset_group]),
    height=300
)

symbols = [s.strip() for s in symbols_text.split("\n") if s.strip()]

if st.sidebar.button("🚀 Scan Market", use_container_width=True):
    with st.spinner("Scanning..."):
        scanner = MarketScanner(symbols, capital=capital, risk_percent=1.0)
        results = scanner.scan()
        save_report(results)
        st.session_state.scan_results = results

results = st.session_state.get("scan_results")

if not results:
    st.info("Run scanner from sidebar.")
    st.stop()

df = pd.DataFrame(results)

st.subheader("🏆 Top Trade Cards")
render_trade_cards(df, top_n=5)

st.subheader("📋 Scanner Table")

display_cols = [
    "Symbol", "Action", "Master Score", "Trade Quality",
    "Price", "Entry Low", "Entry High", "Stop Loss",
    "Target 1", "Target 2", "Risk/Reward",
    "Suggested Quantity", "Capital Required", "Max Risk ₹",
    "ML Probability %", "Technical Score", "Fundamental Score",
    "Volume Score", "News Score", "Trend", "Regime", "Reasons"
]

available_cols = [c for c in display_cols if c in df.columns]
st.dataframe(df.head(top_n)[available_cols], use_container_width=True, height=450)

selected_symbol = st.selectbox("Chart Asset", df["Symbol"].tolist())
render_pro_chart(selected_symbol)

c1, c2 = st.columns(2)

with c1:
    st.subheader("📊 Master Score")
    fig = px.bar(df.head(top_n), x="Symbol", y="Master Score", color="Master Score")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("🧠 ML Probability")
    fig2 = px.bar(df.head(top_n), x="Symbol", y="ML Probability %", color="ML Probability %")
    st.plotly_chart(fig2, use_container_width=True)

render_heatmap(df)