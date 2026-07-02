import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import plotly.express as px

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.portfolio_analytics.analytics import get_portfolio_analytics

st.set_page_config(page_title="Analytics", page_icon="📈", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("📈 Portfolio Analytics")

analytics = get_portfolio_analytics()

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Trades", analytics["Total Trades"])
c2.metric("Open Trades", analytics["Open Trades"])
c3.metric("Win Rate", f"{analytics['Win Rate']}%")
c4.metric("Total PnL", f"₹{analytics['Total PnL']}")
c5.metric("Avg Risk", f"₹{analytics['Average Risk']}")

df = analytics["Data"]

if df.empty:
    st.info("No trades yet.")
else:
    st.dataframe(df, use_container_width=True)

    if "PnL" in df.columns and "Symbol" in df.columns:
        fig = px.bar(df, x="Symbol", y="PnL", color="PnL")
        st.plotly_chart(fig, use_container_width=True)