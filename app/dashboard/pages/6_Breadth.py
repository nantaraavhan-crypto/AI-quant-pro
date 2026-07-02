import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import pandas as pd
import plotly.express as px

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.data_provider.market_universe import get_all_universe_names, get_universe
from core.market.breadth import calculate_market_breadth

st.set_page_config(page_title="Market Breadth", page_icon="🌊", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("🌊 Market Breadth Engine")

universe_name = st.sidebar.selectbox("Universe", get_all_universe_names())
limit = st.sidebar.slider("Stocks to scan", 20, 300, 100)

symbols = get_universe(universe_name)[:limit]

if st.button("Calculate Breadth", use_container_width=True):
    with st.spinner("Calculating market breadth..."):
        breadth = calculate_market_breadth(symbols)
        st.session_state.breadth = breadth

breadth = st.session_state.get("breadth")

if not breadth:
    st.info("Click Calculate Breadth.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total", breadth["Total"])
c2.metric("Gainers", breadth["Gainers"])
c3.metric("Losers", breadth["Losers"])
c4.metric("Market Mood", breadth["Market Mood"])

df = pd.DataFrame(breadth["Changes"])

fig = px.bar(
    df.sort_values("Change %", ascending=False).head(50),
    x="Symbol",
    y="Change %",
    color="Change %",
    color_continuous_scale=["#ef4444", "#f59e0b", "#22c55e"],
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,23,42,0.75)",
    font_color="white",
    height=500,
)

st.plotly_chart(fig, use_container_width=True)
st.dataframe(df, use_container_width=True)