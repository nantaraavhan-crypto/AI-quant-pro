import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st

from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme
from app.dashboard.ui.cards import hero
from app.dashboard.ui.portfolio import render_portfolio
from app.dashboard.ui.journal import render_journal

st.set_page_config(page_title="AI Quant Pro", page_icon="⚡", layout="wide")
apply_theme()

if not require_login():
    st.stop()

hero()

st.warning(
    "Research/demo mode. Yahoo/yfinance data may be delayed. "
    "Do not treat outputs as guaranteed trading advice."
)

st.title("⚡ AI Quant Pro Command Center")

c1, c2, c3 = st.columns(3)
c1.info("Go to **Scanner** for AI opportunities.")
c2.info("Go to **Portfolio** for paper positions.")
c3.info("Go to **Broker** for order preview/manual-confirm execution.")

render_portfolio()
render_journal()