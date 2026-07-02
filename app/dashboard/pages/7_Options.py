import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from core.options.options_engine import calculate_option_chain_summary, mock_options_table

st.set_page_config(page_title="Options", page_icon="📊", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("📊 Options & Futures Engine")

symbol = st.selectbox("Index / Symbol", ["NIFTY", "BANKNIFTY", "FINNIFTY"])

summary = calculate_option_chain_summary(symbol)

c1, c2, c3, c4 = st.columns(4)
c1.metric("PCR", summary["PCR"])
c2.metric("Max Pain", summary["Max Pain"])
c3.metric("Highest Call OI", summary["Highest Call OI"])
c4.metric("Highest Put OI", summary["Highest Put OI"])

st.warning(summary["Status"])
st.dataframe(mock_options_table(), use_container_width=True)