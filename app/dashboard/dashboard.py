import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from core.scanner.market_scanner import MarketScanner
from core.scanner.watchlists import NIFTY50
from core.scanner.report_generator import save_report
from core.execution.paper_journal import create_paper_trade, load_trades

st.set_page_config(page_title="AI Quant Terminal", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #101b3f 0%, #020617 35%, #000000 100%);
    color: white;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #08111f);
    border-right: 1px solid rgba(59,130,246,0.25);
}
.block-container { padding-top: 1.5rem; }
.metric-card {
    background: linear-gradient(135deg, rgba(15,23,42,0.95), rgba(30,41,59,0.8));
    padding: 22px;
    border-radius: 18px;
    border: 1px solid rgba(59,130,246,0.35);
    box-shadow: 0 0 25px rgba(37,99,235,0.18);
}
.metric-title { color: #94a3b8; font-size: 14px; font-weight: 600; }
.metric-value { color: #22c55e; font-size: 34px; font-weight: 800; }
.metric-small { color: #cbd5e1; font-size: 13px; }
.hero {
    padding: 24px;
    border-radius: 22px;
    background: linear-gradient(135deg, rgba(59,130,246,0.18), rgba(168,85,247,0.16));
    border: 1px solid rgba(96,165,250,0.35);
    box-shadow: 0 0 35px rgba(59,130,246,0.20);
}
.title {
    font-size: 38px;
    font-weight: 900;
    background: linear-gradient(90deg, #38bdf8, #a78bfa, #22c55e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.sub { color: #94a3b8; font-size: 15px; }
.badge {
    display: inline-block;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(34,197,94,0.15);
    color: #22c55e;
    border: 1px solid rgba(34,197,94,0.35);
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## ⚡ AI QUANT")
st.sidebar.markdown("### TERMINAL V2")
st.sidebar.markdown("---")

capital = st.sidebar.number_input("Capital", value=100000)
top_n = st.sidebar.slider("Top Opportunities", 5, 20, 10)

symbols_text = st.sidebar.text_area("Watchlist", "\n".join(NIFTY50), height=260)
run_scan = st.sidebar.button("🚀 Scan Market Now", use_container_width=True)
symbols = [s.strip() for s in symbols_text.split("\n") if s.strip()]

st.markdown("""
<div class="hero">
    <div class="title">AI QUANT TERMINAL</div>
    <div class="sub">Next-generation AI-powered Indian stock research platform</div>
    <br>
    <span class="badge">● Market Scanner Online</span>
</div>
""", unsafe_allow_html=True)

st.write("")

if run_scan:
    with st.spinner("Scanning market and calculating AI scores..."):
        scanner = MarketScanner(symbols)
        results = scanner.scan()
        save_report(results)

    df = pd.DataFrame(results)

    if df.empty:
        st.error("No scan results found.")
        st.stop()

    top_stock = df.iloc[0]

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">AI Confidence</div>
            <div class="metric-value">{int(top_stock['Confidence'])}%</div>
            <div class="metric-small">Top signal strength</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Best Opportunity</div>
            <div class="metric-value">{top_stock['Symbol']}</div>
            <div class="metric-small">Highest ranked stock</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">AI Score</div>
            <div class="metric-value">{int(top_stock['AI Score'])}</div>
            <div class="metric-small">Out of 100</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Risk Level</div>
            <div class="metric-value">{int(top_stock['Risk'])}</div>
            <div class="metric-small">Lower is better</div>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Stocks Scanned</div>
            <div class="metric-value">{len(df)}</div>
            <div class="metric-small">{datetime.now().strftime('%H:%M:%S')}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("🔥 Top AI Opportunities")
        display_df = df.head(top_n)[[
            "Symbol", "Price", "AI Score", "Confidence",
            "Expected Return %", "Risk", "Trend", "Regime", "Reasons"
        ]]
        st.dataframe(display_df, use_container_width=True, height=420)

    with right:
        st.subheader(f"🧠 {top_stock['Symbol']} Analysis")

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=top_stock["AI Score"],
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
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white",
            height=280
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

        st.markdown("### Top Reasons")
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
            st.success(f"Paper trade created for {trade['Symbol']} at ₹{trade['Entry Price']}")

    st.subheader("📊 AI Score Ranking")

    fig = px.bar(
        df.head(top_n),
        x="Symbol",
        y="AI Score",
        color="AI Score",
        text="AI Score",
        color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"],
        title="Top Stock AI Scores"
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.6)",
        font_color="white",
        height=420
    )
    st.plotly_chart(fig, use_container_width=True)

    colA, colB = st.columns(2)

    with colA:
        st.subheader("⚡ Expected Return")
        fig2 = px.bar(
            df.head(top_n),
            x="Symbol",
            y="Expected Return %",
            color="Expected Return %",
            text="Expected Return %",
            color_continuous_scale="Viridis"
        )
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.6)",
            font_color="white"
        )
        st.plotly_chart(fig2, use_container_width=True)

    with colB:
        st.subheader("🛡️ Risk Ranking")
        fig3 = px.bar(
            df.head(top_n),
            x="Symbol",
            y="Risk",
            color="Risk",
            text="Risk",
            color_continuous_scale=["#22c55e", "#f59e0b", "#ef4444"]
        )
        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.6)",
            font_color="white"
        )
        st.plotly_chart(fig3, use_container_width=True)

st.subheader("📒 Paper Trading Journal")

journal_df = load_trades()

if journal_df.empty:
    st.info("No paper trades yet.")
else:
    st.dataframe(journal_df, use_container_width=True)

if not run_scan:
    st.info("Click **Scan Market Now** from the sidebar to launch the AI market scanner.")