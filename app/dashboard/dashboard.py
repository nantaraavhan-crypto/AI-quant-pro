import sys
import os
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from core.scanner.market_scanner import MarketScanner
from core.scanner.watchlists import NIFTY50
from core.scanner.report_generator import save_report
from core.execution.paper_journal import create_paper_trade, load_trades
from core.data.historical_data import get_historical_data
from core.features.feature_factory import add_features

st.set_page_config(page_title="AI Quant Terminal", page_icon="⚡", layout="wide")

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #0f172a 0%, #020617 38%, #000000 100%);
    color: #e5e7eb;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #07111f);
    border-right: 1px solid rgba(59,130,246,0.35);
}
.block-container { padding-top: 1rem; }
.terminal-card {
    background: linear-gradient(135deg, rgba(15,23,42,0.96), rgba(30,41,59,0.72));
    border: 1px solid rgba(96,165,250,0.28);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 0 30px rgba(37,99,235,0.14);
}
.glow-green { color: #22c55e; font-weight: 900; }
.glow-red { color: #ef4444; font-weight: 900; }
.big-title {
    font-size: 42px;
    font-weight: 950;
    background: linear-gradient(90deg, #38bdf8, #8b5cf6, #22c55e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.subtle { color: #94a3b8; font-size: 14px; }
.metric-value {
    font-size: 32px;
    font-weight: 900;
    color: #22c55e;
}
.metric-label {
    color: #94a3b8;
    font-size: 13px;
    font-weight: 600;
}
.status-pill {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 999px;
    background: rgba(34,197,94,0.15);
    color: #22c55e;
    border: 1px solid rgba(34,197,94,0.4);
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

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

st.markdown(f"""
<div class="terminal-card">
    <div class="big-title">AI QUANT TERMINAL</div>
    <div class="subtle">Live Indian Market Intelligence • AI Scanner • Paper Trading • Research Engine</div>
    <br>
    <span class="status-pill">● SYSTEM ONLINE</span>
    <span class="status-pill">● {datetime.now().strftime('%H:%M:%S')}</span>
</div>
""", unsafe_allow_html=True)

st.write("")

if run_scan:
    with st.spinner("Scanning market..."):
        scanner = MarketScanner(symbols)
        results = scanner.scan()
        save_report(results)

    df = pd.DataFrame(results)

    if df.empty:
        st.error("No scan results found.")
        st.stop()

    top_stock = df.iloc[0]

    m1, m2, m3, m4, m5 = st.columns(5)

    cards = [
        ("Best Opportunity", top_stock["Symbol"], "Highest AI ranked"),
        ("AI Score", int(top_stock["AI Score"]), "Out of 100"),
        ("Confidence", f"{int(top_stock['Confidence'])}%", "Signal strength"),
        ("Risk", int(top_stock["Risk"]), "Lower is better"),
        ("Stocks Scanned", len(df), "Current watchlist"),
    ]

    for col, (label, value, small) in zip([m1, m2, m3, m4, m5], cards):
        with col:
            st.markdown(f"""
            <div class="terminal-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="subtle">{small}</div>
            </div>
            """, unsafe_allow_html=True)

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
            height=260,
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

    st.subheader("📈 Live Chart")

    selected_symbol = st.selectbox("Select stock for chart", df["Symbol"].tolist())

    chart_df = get_historical_data(selected_symbol, period="6mo", interval="1d")
    chart_df = add_features(chart_df)

    chart = go.Figure()

    chart.add_trace(go.Candlestick(
        x=chart_df.index,
        open=chart_df["Open"],
        high=chart_df["High"],
        low=chart_df["Low"],
        close=chart_df["Close"],
        name="Candles"
    ))

    chart.add_trace(go.Scatter(
        x=chart_df.index,
        y=chart_df["EMA9"],
        name="EMA 9",
        line=dict(width=1.5)
    ))

    chart.add_trace(go.Scatter(
        x=chart_df.index,
        y=chart_df["EMA21"],
        name="EMA 21",
        line=dict(width=1.5)
    ))

    chart.add_trace(go.Scatter(
        x=chart_df.index,
        y=chart_df["EMA50"],
        name="EMA 50",
        line=dict(width=1.5)
    ))

    chart.update_layout(
        height=520,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,23,42,0.75)",
        font_color="white",
        xaxis_rangeslider_visible=False,
        margin=dict(l=10, r=10, t=40, b=10)
    )

    st.plotly_chart(chart, use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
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

    with c2:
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

    st.subheader("🗺️ Market Heatmap")

    heatmap_df = df.head(20).copy()
    heatmap_df["Label"] = heatmap_df["Symbol"] + "<br>Score " + heatmap_df["AI Score"].astype(str)

    heatmap = px.treemap(
        heatmap_df,
        path=["Label"],
        values="AI Score",
        color="AI Score",
        color_continuous_scale=["#7f1d1d", "#f59e0b", "#22c55e"]
    )
    heatmap.update_layout(
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )
    st.plotly_chart(heatmap, use_container_width=True)

st.subheader("📒 Paper Trading Journal")

journal_df = load_trades()

if journal_df.empty:
    st.info("No paper trades yet.")
else:
    st.dataframe(journal_df, use_container_width=True)

if not run_scan:
    st.info("Click **Scan Market Now** to launch terminal.")