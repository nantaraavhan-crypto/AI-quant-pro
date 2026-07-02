import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
from app.dashboard.auth import require_login
from app.dashboard.ui.theme import apply_theme

st.set_page_config(page_title="Settings", page_icon="⚙️", layout="wide")
apply_theme()

if not require_login():
    st.stop()

st.title("⚙️ Settings")

st.subheader("App Security")
st.info("Current login uses APP_PASSWORD from .env. For production, use Firebase/Supabase authentication.")

st.subheader("Data Source")
st.warning("Current market data uses Yahoo/yfinance. For live trading, connect broker/live data API.")

st.subheader("Broker Mode")
st.code("""
BROKER_MODE=PAPER
UPSTOX_ACCESS_TOKEN=
APP_PASSWORD=admin123
""")

st.subheader("Deployment Checklist")
st.checkbox("Set strong APP_PASSWORD")
st.checkbox("Remove test tokens")
st.checkbox("Set BROKER_MODE=PAPER by default")
st.checkbox("Test scanner")
st.checkbox("Test broker page")
st.checkbox("Deploy")